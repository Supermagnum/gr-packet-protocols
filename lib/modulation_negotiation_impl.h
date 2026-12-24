/*
 * Copyright 2024 gr-packet-protocols
 *
 * This file is part of gr-packet-protocols
 */

#ifndef INCLUDED_PACKET_PROTOCOLS_MODULATION_NEGOTIATION_IMPL_H
#define INCLUDED_PACKET_PROTOCOLS_MODULATION_NEGOTIATION_IMPL_H

#include <gnuradio/packet_protocols/modulation_negotiation.h>
#include "negotiation_frame.h"
#include <gnuradio/message.h>
#include <pmt/pmt.h>
#include <map>
#include <mutex>
#include <string>
#include <functional>

namespace gr {
namespace packet_protocols {

class modulation_negotiation_impl : public modulation_negotiation {
 private:
  std::string d_station_id;
  std::vector<modulation_mode_t> d_supported_modes;
  int d_negotiation_timeout_ms;

  // Negotiation state
  mutable std::recursive_mutex d_mutex;
  bool d_negotiating;
  std::string d_remote_station_id;
  modulation_mode_t d_negotiated_mode;
  modulation_mode_t d_pending_mode;
  uint64_t d_negotiation_start_time;

  // Active negotiations per station
  std::map<std::string, modulation_mode_t> d_negotiated_modes;
  
  // Callback for sending KISS frames (set by user)
  std::function<void(uint8_t, const std::vector<uint8_t>&)> d_send_kiss_frame_callback;
  
  // Automatic negotiation
  bool d_auto_negotiation_enabled;
  adaptive_rate_control* d_rate_control;
  modulation_mode_t d_last_monitored_mode;
  float d_remote_snr_db{ 0.0f };
  float d_remote_ber{ 0.0f };
  float d_remote_quality{ 0.0f };
  bool d_have_remote_quality{ false };
  bool d_awaiting_resp{ false };
  bool d_awaiting_ack{ false };
  bool d_awaiting_confirm{ false };
  bool d_falling_back{ false };
  int d_missed_control_frames{ 0 };
  int d_fallback_limit{ 3 };

 public:
  modulation_negotiation_impl(const std::string& station_id,
                               const std::vector<modulation_mode_t>& supported_modes,
                               int negotiation_timeout_ms);
  ~modulation_negotiation_impl();

  int work(int noutput_items, gr_vector_const_void_star& input_items,
           gr_vector_void_star& output_items) override;

  void initiate_negotiation(const std::string& remote_station_id,
                             modulation_mode_t proposed_mode) override;
  modulation_mode_t get_negotiated_mode() const override;
  bool is_negotiating() const override;
  void send_quality_feedback(const std::string& remote_station_id, float snr_db,
                               float ber, float quality_score) override;
  std::vector<modulation_mode_t> get_supported_modes() const override;
  
  // Handle received negotiation frame
  void handle_negotiation_frame(uint8_t command, const uint8_t* data, size_t length) override;
  void note_missed_control_frame() override;
  int get_missed_control_frames() const override;
  
  // Set callback for sending KISS frames
  void set_kiss_frame_sender(std::function<void(uint8_t, const std::vector<uint8_t>&)> callback) override;
  
  // Enable automatic negotiation
  void set_auto_negotiation_enabled(bool enabled, adaptive_rate_control* rate_control = nullptr) override;
  
  // Send KISS frame via callback
  void send_kiss_frame(uint8_t command, const std::vector<uint8_t>& data);
  
  // Check for mode changes and trigger negotiation if needed
  void check_mode_change();

  void apply_negotiated_mode(modulation_mode_t mode);
  void abort_negotiation();
  void complete_handshake(modulation_mode_t mode);
  void fallback_to_2fsk();
  void note_good_control_frame();
  void check_negotiation_timeout();
  void retry_pending_handshake();
};

} // namespace packet_protocols
} // namespace gr

#endif /* INCLUDED_PACKET_PROTOCOLS_MODULATION_NEGOTIATION_IMPL_H */

