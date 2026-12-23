/*
 * Copyright 2024 gr-packet-protocols
 * SPDX-License-Identifier: GPL-3.0-or-later
 */

#ifdef HAVE_CONFIG_H
#include "config.h"
#endif

#include "ax25_encoder_impl.h"
#include <algorithm>
#include <gnuradio/io_signature.h>
#include <gnuradio/packet_protocols/fx25_il2p_codec.h>

namespace gr {
namespace packet_protocols {

ax25_encoder::sptr ax25_encoder::make(const std::string& dest_callsign,
                                      const std::string& dest_ssid,
                                      const std::string& src_callsign,
                                      const std::string& src_ssid,
                                      const std::string& digipeaters,
                                      bool command_response,
                                      bool poll_final,
                                      int payload_length)
{
    return gnuradio::make_block_sptr<ax25_encoder_impl>(dest_callsign,
                                                        dest_ssid,
                                                        src_callsign,
                                                        src_ssid,
                                                        digipeaters,
                                                        command_response,
                                                        poll_final,
                                                        payload_length);
}

ax25_encoder_impl::ax25_encoder_impl(const std::string& dest_callsign,
                                     const std::string& dest_ssid,
                                     const std::string& src_callsign,
                                     const std::string& src_ssid,
                                     const std::string& digipeaters,
                                     bool command_response,
                                     bool poll_final,
                                     int payload_length)
    : gr::block("ax25_encoder",
                gr::io_signature::make(1, 1, sizeof(char)),
                gr::io_signature::make(1, 1, sizeof(char))),
      d_dest_callsign(dest_callsign),
      d_dest_ssid(dest_ssid),
      d_src_callsign(src_callsign),
      d_src_ssid(src_ssid),
      d_digipeaters(digipeaters),
      d_command_response(command_response),
      d_poll_final(poll_final),
      d_payload_length(payload_length > 0 ? payload_length : 1)
{
}

void ax25_encoder_impl::set_payload_length(int payload_length)
{
    d_payload_length = payload_length > 0 ? payload_length : 1;
}

bool ax25_encoder_impl::payload_ready() const
{
    return static_cast<int>(d_payload.size()) >= d_payload_length;
}

void ax25_encoder_impl::emit_frame()
{
    std::vector<uint8_t> info(d_payload.begin(), d_payload.begin() + d_payload_length);
    d_payload.erase(d_payload.begin(), d_payload.begin() + d_payload_length);
    auto frame = build_ax25_ui_frame(
        d_dest_callsign, d_dest_ssid, d_src_callsign, d_src_ssid, info);
    d_bit_queue.clear();
    d_bit_q_read = 0;
    push_lsb_bits_raw(0x7E, d_bit_queue);
    int ones = 0;
    for (uint8_t b : frame)
        push_lsb_bits_stuffed(b, d_bit_queue, ones);
    push_lsb_bits_raw(0x7E, d_bit_queue);
}

void ax25_encoder_impl::forecast(int noutput_items, gr_vector_int& ninput_items_required)
{
    if (d_bit_q_read < d_bit_queue.size()) {
        ninput_items_required[0] = 0;
        return;
    }
    const int have = static_cast<int>(d_payload.size());
    if (have >= d_payload_length) {
        ninput_items_required[0] = 0;
        return;
    }
    ninput_items_required[0] = (noutput_items > 0) ? std::max(1, d_payload_length - have) : 0;
}

int ax25_encoder_impl::general_work(int noutput_items,
                                    gr_vector_int& ninput_items,
                                    gr_vector_const_void_star& input_items,
                                    gr_vector_void_star& output_items)
{
    const char* in = static_cast<const char*>(input_items[0]);
    char* out = static_cast<char*>(output_items[0]);
    int produced = 0;
    int consumed = 0;
    const int n_in = ninput_items[0];

    while (produced < noutput_items) {
        while (d_bit_q_read < d_bit_queue.size() && produced < noutput_items)
            out[produced++] = static_cast<char>(d_bit_queue[d_bit_q_read++]);
        if (produced >= noutput_items)
            break;
        if (d_bit_q_read >= d_bit_queue.size() && !d_bit_queue.empty()) {
            d_bit_queue.clear();
            d_bit_q_read = 0;
        }
        if (payload_ready()) {
            emit_frame();
            continue;
        }
        if (consumed >= n_in)
            break;
        d_payload.push_back(static_cast<uint8_t>(in[consumed++]));
    }

    consume_each(consumed);
    return produced;
}

} // namespace packet_protocols
} // namespace gr
