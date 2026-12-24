/*
 * Copyright 2024 gr-packet-protocols
 *
 * This file is part of gr-packet-protocols
 */

#ifdef HAVE_CONFIG_H
#include "config.h"
#endif

#include "modulation_negotiation_impl.h"
#include <gnuradio/io_signature.h>
#include <gnuradio/message.h>
#include <pmt/pmt.h>
#include <gnuradio/packet_protocols/common.h>
#include <algorithm>
#include <chrono>
#include <cstring>

namespace gr {
namespace packet_protocols {

modulation_negotiation::sptr modulation_negotiation::make(
    const std::string& station_id, const std::vector<modulation_mode_t>& supported_modes,
    int negotiation_timeout_ms) {
  return gnuradio::make_block_sptr<modulation_negotiation_impl>(
      station_id, supported_modes, negotiation_timeout_ms);
}

modulation_negotiation_impl::modulation_negotiation_impl(
    const std::string& station_id, const std::vector<modulation_mode_t>& supported_modes,
    int negotiation_timeout_ms)
    : gr::sync_block("modulation_negotiation",
                     gr::io_signature::make(1, 1, sizeof(char)),
                     gr::io_signature::make(1, 1, sizeof(char))),
      d_station_id(station_id),
      d_supported_modes(supported_modes),
      d_negotiation_timeout_ms(negotiation_timeout_ms),
      d_negotiating(false),
      d_negotiated_mode(modulation_mode_t::MODE_4FSK),
      d_pending_mode(modulation_mode_t::MODE_4FSK),
      d_send_kiss_frame_callback(nullptr),
      d_auto_negotiation_enabled(false),
      d_rate_control(nullptr),
      d_last_monitored_mode(modulation_mode_t::MODE_4FSK) {
  // Default to first supported mode
  if (!d_supported_modes.empty()) {
    d_negotiated_mode = d_supported_modes[0];
    d_pending_mode = d_supported_modes[0];
  }
  
  // Register message port for receiving negotiation frames
  message_port_register_in(pmt::mp("negotiation_in"));
  set_msg_handler(pmt::mp("negotiation_in"),
                  [this](pmt::pmt_t msg) {
                    if (pmt::is_pair(msg)) {
                      pmt::pmt_t command_pmt = pmt::car(msg);
                      pmt::pmt_t data_pmt = pmt::cdr(msg);
                      if (pmt::is_integer(command_pmt) && pmt::is_u8vector(data_pmt)) {
                        uint8_t cmd = static_cast<uint8_t>(pmt::to_long(command_pmt));
                        size_t len;
                        const uint8_t* data = pmt::u8vector_elements(data_pmt, len);
                        handle_negotiation_frame(cmd, data, len);
                      }
                    }
                  });
}

modulation_negotiation_impl::~modulation_negotiation_impl() {}

int modulation_negotiation_impl::work(int noutput_items,
                                       gr_vector_const_void_star& input_items,
                                       gr_vector_void_star& output_items) {
  const char* in = (const char*)input_items[0];
  char* out = (char*)output_items[0];

  // Pass through data
  memcpy(out, in, noutput_items * sizeof(char));

  // Check for negotiation timeout and automatic negotiation
  std::lock_guard<std::recursive_mutex> lock(d_mutex);
  check_negotiation_timeout();
  
  // Check for automatic negotiation triggers
  if (d_auto_negotiation_enabled && d_rate_control && !d_negotiating) {
    check_mode_change();
  }

  return noutput_items;
}

void modulation_negotiation_impl::check_negotiation_timeout()
{
  if (!d_negotiating)
    return;
  auto now = std::chrono::steady_clock::now();
  auto elapsed = std::chrono::duration_cast<std::chrono::milliseconds>(
                   now.time_since_epoch())
                   .count() -
               d_negotiation_start_time;
  if (elapsed > static_cast<long long>(d_negotiation_timeout_ms)) {
    abort_negotiation();
    d_missed_control_frames += 1;
    if (d_missed_control_frames >= d_fallback_limit)
      fallback_to_2fsk();
  }
}

void modulation_negotiation_impl::initiate_negotiation(
    const std::string& remote_station_id, modulation_mode_t proposed_mode) {
  std::lock_guard<std::recursive_mutex> lock(d_mutex);
  check_negotiation_timeout();

  // Check if proposed mode is supported
  bool mode_supported =
      std::find(d_supported_modes.begin(), d_supported_modes.end(), proposed_mode) !=
      d_supported_modes.end();

  if (!mode_supported) {
    // Use default mode if proposed is not supported
    proposed_mode = d_negotiated_mode;
  }

  d_remote_station_id = remote_station_id;
  d_pending_mode = proposed_mode;
  d_negotiating = true;
  d_awaiting_resp = true;
  d_awaiting_ack = false;
  d_awaiting_confirm = false;
  d_negotiation_start_time =
      std::chrono::duration_cast<std::chrono::milliseconds>(
          std::chrono::steady_clock::now().time_since_epoch())
          .count();

  // Encode and send negotiation request frame in the mode both ends still use.
  std::vector<uint8_t> frame_data = encode_negotiation_request(
      d_station_id, proposed_mode, d_supported_modes);
  send_kiss_frame(KISS_CMD_NEG_REQ, frame_data);
}

modulation_mode_t modulation_negotiation_impl::get_negotiated_mode() const {
  std::lock_guard<std::recursive_mutex> lock(d_mutex);
  return d_negotiated_mode;
}

bool modulation_negotiation_impl::is_negotiating() const {
  std::lock_guard<std::recursive_mutex> lock(d_mutex);
  return d_negotiating;
}

void modulation_negotiation_impl::send_quality_feedback(
    const std::string& remote_station_id, float snr_db, float ber,
    float quality_score) {
  {
    std::lock_guard<std::recursive_mutex> lock(d_mutex);
    check_negotiation_timeout();
  }
  // Encode and send quality feedback frame
  std::vector<uint8_t> frame_data = encode_quality_feedback(
      d_station_id, snr_db, ber, quality_score);
  send_kiss_frame(KISS_CMD_QUALITY_FB, frame_data);
}

void modulation_negotiation_impl::apply_negotiated_mode(modulation_mode_t mode)
{
  d_negotiated_mode = mode;
  d_pending_mode = mode;
  d_last_monitored_mode = mode;
  if (d_rate_control)
    d_rate_control->set_modulation_mode(mode);
}

void modulation_negotiation_impl::abort_negotiation()
{
  d_negotiating = false;
  d_awaiting_resp = false;
  d_awaiting_ack = false;
  d_awaiting_confirm = false;
  d_pending_mode = d_negotiated_mode;
}

void modulation_negotiation_impl::complete_handshake(modulation_mode_t mode)
{
  apply_negotiated_mode(mode);
  abort_negotiation();
}

void modulation_negotiation_impl::fallback_to_2fsk()
{
  if (d_falling_back) {
    apply_negotiated_mode(modulation_mode_t::MODE_2FSK);
    abort_negotiation();
    return;
  }
  d_falling_back = true;
  std::vector<uint8_t> frame_data =
      encode_mode_change(d_station_id, modulation_mode_t::MODE_2FSK);
  // Announce in the mode both ends are still using, switch, then announce
  // again in 2FSK so a peer that missed the first notice can still follow.
  if (d_negotiated_mode != modulation_mode_t::MODE_2FSK) {
    send_kiss_frame(KISS_CMD_MODE_CHANGE, frame_data);
    apply_negotiated_mode(modulation_mode_t::MODE_2FSK);
  }
  send_kiss_frame(KISS_CMD_MODE_CHANGE, frame_data);
  apply_negotiated_mode(modulation_mode_t::MODE_2FSK);
  abort_negotiation();
  d_falling_back = false;
}

void modulation_negotiation_impl::retry_pending_handshake()
{
  if (!d_negotiating)
    return;
  d_negotiation_start_time =
      std::chrono::duration_cast<std::chrono::milliseconds>(
          std::chrono::steady_clock::now().time_since_epoch())
          .count();
  if (d_awaiting_resp) {
    std::vector<uint8_t> frame_data = encode_negotiation_request(
        d_station_id, d_pending_mode, d_supported_modes);
    send_kiss_frame(KISS_CMD_NEG_REQ, frame_data);
  } else if (d_awaiting_ack) {
    std::vector<uint8_t> resp_data =
        encode_negotiation_response(d_station_id, true, d_pending_mode);
    send_kiss_frame(KISS_CMD_NEG_RESP, resp_data);
  } else if (d_awaiting_confirm) {
    std::vector<uint8_t> ack_data = encode_mode_change(d_station_id, d_pending_mode);
    send_kiss_frame(KISS_CMD_NEG_ACK, ack_data);
  }
}

void modulation_negotiation_impl::note_good_control_frame()
{
  d_missed_control_frames = 0;
}

void modulation_negotiation_impl::note_missed_control_frame()
{
  std::lock_guard<std::recursive_mutex> lock(d_mutex);
  d_missed_control_frames += 1;
  if (d_missed_control_frames >= d_fallback_limit)
    fallback_to_2fsk();
}

int modulation_negotiation_impl::get_missed_control_frames() const
{
  std::lock_guard<std::recursive_mutex> lock(d_mutex);
  return d_missed_control_frames;
}

void modulation_negotiation_impl::handle_negotiation_frame(uint8_t command,
                                                            const uint8_t* data, size_t length) {
  std::lock_guard<std::recursive_mutex> lock(d_mutex);
  check_negotiation_timeout();
  
  switch (command) {
    case KISS_CMD_NEG_REQ: {
      // Received negotiation request
      std::string remote_id;
      modulation_mode_t proposed_mode;
      std::vector<modulation_mode_t> remote_supported_modes;
      
      if (decode_negotiation_request(data, length, remote_id, proposed_mode,
                                     remote_supported_modes)) {
        note_good_control_frame();
        // Check if proposed mode is supported
        bool mode_supported = std::find(d_supported_modes.begin(), d_supported_modes.end(),
                                        proposed_mode) != d_supported_modes.end();
        
        modulation_mode_t pick = proposed_mode;
        bool accept = mode_supported;
        if (!accept) {
          for (auto mode : remote_supported_modes) {
            if (std::find(d_supported_modes.begin(), d_supported_modes.end(), mode) !=
                d_supported_modes.end()) {
              pick = mode;
              accept = true;
              break;
            }
          }
        }
        if (accept) {
          d_pending_mode = pick;
          d_remote_station_id = remote_id;
          d_awaiting_resp = false;
          d_awaiting_ack = true;
          d_awaiting_confirm = false;
          d_negotiating = true;
          d_negotiation_start_time =
              std::chrono::duration_cast<std::chrono::milliseconds>(
                  std::chrono::steady_clock::now().time_since_epoch())
                  .count();
          // Stay on the current mode. The initiator must still be able to
          // receive this response, and the later ACK, in that mode.
          std::vector<uint8_t> resp_data =
              encode_negotiation_response(d_station_id, true, pick);
          send_kiss_frame(KISS_CMD_NEG_RESP, resp_data);
        } else {
          std::vector<uint8_t> resp_data =
              encode_negotiation_response(d_station_id, false, d_negotiated_mode);
          send_kiss_frame(KISS_CMD_NEG_RESP, resp_data);
        }
      } else {
        d_missed_control_frames += 1;
        if (d_missed_control_frames >= d_fallback_limit)
          fallback_to_2fsk();
      }
      break;
    }
    
    case KISS_CMD_NEG_RESP: {
      // Received negotiation response
      std::string remote_id;
      bool accepted;
      modulation_mode_t negotiated_mode;
      
      if (decode_negotiation_response(data, length, remote_id, accepted, negotiated_mode)) {
        note_good_control_frame();
        if (accepted) {
          d_negotiated_modes[remote_id] = negotiated_mode;
          d_pending_mode = negotiated_mode;
          d_remote_station_id = remote_id;
          d_awaiting_resp = false;
          d_awaiting_confirm = true;
          d_awaiting_ack = false;
          d_negotiating = true;
          d_negotiation_start_time =
              std::chrono::duration_cast<std::chrono::milliseconds>(
                  std::chrono::steady_clock::now().time_since_epoch())
                  .count();
          // Send the ACK in the mode both ends are still using. Do not apply
          // the new mode until the peer confirms that it received this ACK.
          std::vector<uint8_t> ack_data = encode_mode_change(d_station_id, negotiated_mode);
          send_kiss_frame(KISS_CMD_NEG_ACK, ack_data);
        } else {
          abort_negotiation();
        }
      } else {
        d_missed_control_frames += 1;
        if (d_missed_control_frames >= d_fallback_limit)
          fallback_to_2fsk();
      }
      break;
    }
    
    case KISS_CMD_NEG_ACK: {
      std::string remote_id;
      modulation_mode_t new_mode;

      if (decode_mode_change(data, length, remote_id, new_mode)) {
        note_good_control_frame();
        d_negotiated_modes[remote_id] = new_mode;
        if (d_awaiting_ack) {
          // Peer acknowledged the response. Confirm in the current mode, then
          // switch only after that confirmation has been sent.
          d_pending_mode = new_mode;
          std::vector<uint8_t> confirm_data =
              encode_mode_change(d_station_id, d_pending_mode);
          send_kiss_frame(KISS_CMD_NEG_ACK, confirm_data);
          complete_handshake(d_pending_mode);
        } else if (d_awaiting_confirm) {
          complete_handshake(d_pending_mode);
        }
      } else {
        d_missed_control_frames += 1;
        if (d_missed_control_frames >= d_fallback_limit)
          fallback_to_2fsk();
      }
      break;
    }

    case KISS_CMD_MODE_CHANGE: {
      std::string remote_id;
      modulation_mode_t new_mode;

      if (decode_mode_change(data, length, remote_id, new_mode)) {
        note_good_control_frame();
        d_negotiated_modes[remote_id] = new_mode;
        // A lone mode-change is not a completed negotiation. The only
        // unilateral switch allowed here is a shared fallback to 2FSK.
        if (new_mode == modulation_mode_t::MODE_2FSK) {
          if (d_negotiated_mode == modulation_mode_t::MODE_2FSK)
            abort_negotiation();
          else
            fallback_to_2fsk();
        }
      } else {
        d_missed_control_frames += 1;
        if (d_missed_control_frames >= d_fallback_limit)
          fallback_to_2fsk();
      }
      break;
    }

    case KISS_CMD_QUALITY_FB: {
      std::string remote_id;
      float snr_db, ber, quality_score;

      if (decode_quality_feedback(data, length, remote_id, snr_db, ber, quality_score)) {
        note_good_control_frame();
        d_remote_station_id = remote_id;
        d_remote_snr_db = snr_db;
        d_remote_ber = ber;
        d_remote_quality = quality_score;
        d_have_remote_quality = true;
        if (d_rate_control) {
          // Record quality only. The transmitter stays on the negotiated mode
          // until both ends complete a negotiation.
          d_rate_control->update_quality(snr_db, ber, quality_score);
          modulation_mode_t recommended = d_rate_control->get_recommended_mode();
          modulation_mode_t proposed = recommended;
          int rec_rate = d_rate_control->get_data_rate_for_mode(recommended);
          int cur_rate = d_rate_control->get_data_rate_for_mode(d_negotiated_mode);
          if (rec_rate > cur_rate) {
            // Step up one supported mode at a time.
            proposed = d_negotiated_mode;
            int best = cur_rate;
            bool found = false;
            for (auto mode : d_supported_modes) {
              int rate = d_rate_control->get_data_rate_for_mode(mode);
              if (rate > cur_rate && rate <= rec_rate && (!found || rate < best || proposed == d_negotiated_mode)) {
                proposed = mode;
                best = rate;
                found = true;
              }
            }
            if (!found)
              proposed = d_negotiated_mode;
          }
          if (d_negotiating) {
            retry_pending_handshake();
          } else if (proposed != d_negotiated_mode) {
            initiate_negotiation(remote_id, proposed);
          }
        }
      } else {
        d_missed_control_frames += 1;
        if (d_missed_control_frames >= d_fallback_limit)
          fallback_to_2fsk();
      }
      break;
    }
    
    default:
      break;
  }
}

void modulation_negotiation_impl::set_kiss_frame_sender(
    std::function<void(uint8_t, const std::vector<uint8_t>&)> callback) {
  std::lock_guard<std::recursive_mutex> lock(d_mutex);
  d_send_kiss_frame_callback = callback;
}

void modulation_negotiation_impl::send_kiss_frame(uint8_t command,
                                                   const std::vector<uint8_t>& data) {
  if (d_send_kiss_frame_callback) {
    d_send_kiss_frame_callback(command, data);
  }
}

void modulation_negotiation_impl::set_auto_negotiation_enabled(bool enabled,
                                                                 adaptive_rate_control* rate_control) {
  std::lock_guard<std::recursive_mutex> lock(d_mutex);
  d_auto_negotiation_enabled = enabled;
  d_rate_control = rate_control;
  if (rate_control) {
    d_last_monitored_mode = rate_control->get_modulation_mode();
    rate_control->set_supported_modes(d_supported_modes);
    rate_control->set_local_switching_enabled(!enabled);
  }
}

void modulation_negotiation_impl::check_mode_change() {
  if (!d_rate_control) {
    return;
  }
  
  modulation_mode_t current_mode = d_rate_control->get_modulation_mode();
  if (current_mode != d_last_monitored_mode) {
    // Mode changed - initiate negotiation with all known remote stations
    d_last_monitored_mode = current_mode;
    
    // Send mode change notification to all negotiated stations
    for (const auto& pair : d_negotiated_modes) {
      std::vector<uint8_t> frame_data = encode_mode_change(d_station_id, current_mode);
      send_kiss_frame(KISS_CMD_MODE_CHANGE, frame_data);
    }
    
    // If we have an active remote station, negotiate with it
    if (!d_remote_station_id.empty()) {
      initiate_negotiation(d_remote_station_id, current_mode);
    }
  }
}

std::vector<modulation_mode_t> modulation_negotiation_impl::get_supported_modes() const {
  std::lock_guard<std::recursive_mutex> lock(d_mutex);
  return d_supported_modes;
}

} // namespace packet_protocols
} // namespace gr

