/*
 * Copyright 2024 gr-packet-protocols
 * SPDX-License-Identifier: GPL-3.0-or-later
 *
 * On-air format is published FX.25: 64-bit correlation tag followed by an
 * RS codeblock that contains the unmodified AX.25 frame (flags and stuffing).
 */

#ifdef HAVE_CONFIG_H
#include "config.h"
#endif

#include "fx25_encoder_impl.h"
#include <algorithm>
#include <gnuradio/io_signature.h>
#include <gnuradio/packet_protocols/fx25_il2p_codec.h>

namespace gr {
namespace packet_protocols {

fx25_encoder::sptr fx25_encoder::make(int fec_type,
                                      int interleaver_depth,
                                      bool add_checksum,
                                      int payload_length,
                                      const std::string& dest_callsign,
                                      const std::string& dest_ssid,
                                      const std::string& src_callsign,
                                      const std::string& src_ssid)
{
    return gnuradio::make_block_sptr<fx25_encoder_impl>(fec_type,
                                                        interleaver_depth,
                                                        add_checksum,
                                                        payload_length,
                                                        dest_callsign,
                                                        dest_ssid,
                                                        src_callsign,
                                                        src_ssid);
}

fx25_encoder_impl::fx25_encoder_impl(int fec_type,
                                     int interleaver_depth,
                                     bool add_checksum,
                                     int payload_length,
                                     const std::string& dest_callsign,
                                     const std::string& dest_ssid,
                                     const std::string& src_callsign,
                                     const std::string& src_ssid)
    : gr::block("fx25_encoder",
                gr::io_signature::make(1, 1, sizeof(char)),
                gr::io_signature::make(1, 1, sizeof(char))),
      d_fec_type(fec_type),
      d_interleaver_depth(interleaver_depth > 0 ? interleaver_depth : 1),
      d_add_checksum(add_checksum),
      d_payload_length(payload_length > 0 ? payload_length : 1),
      d_dest_callsign(dest_callsign),
      d_dest_ssid(dest_ssid),
      d_src_callsign(src_callsign),
      d_src_ssid(src_ssid)
{
}

void fx25_encoder_impl::set_fec_type(int fec_type) { d_fec_type = fec_type; }
void fx25_encoder_impl::set_interleaver_depth(int depth)
{
    d_interleaver_depth = depth > 0 ? depth : 1;
}
void fx25_encoder_impl::set_add_checksum(bool add_checksum) { d_add_checksum = add_checksum; }
void fx25_encoder_impl::set_payload_length(int payload_length)
{
    d_payload_length = payload_length > 0 ? payload_length : 1;
}

void fx25_encoder_impl::emit_frame()
{
    std::vector<uint8_t> info(d_payload.begin(), d_payload.begin() + d_payload_length);
    d_payload.erase(d_payload.begin(), d_payload.begin() + d_payload_length);
    auto ax25 = build_ax25_ui_frame(
        d_dest_callsign, d_dest_ssid, d_src_callsign, d_src_ssid, info);
    auto radio = fx25_encode_ax25(ax25, d_fec_type, d_interleaver_depth);
    d_bit_queue.clear();
    d_bit_q_read = 0;
    for (uint8_t b : radio)
        push_lsb_bits_raw(b, d_bit_queue);
}

void fx25_encoder_impl::forecast(int noutput_items, gr_vector_int& ninput_items_required)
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

int fx25_encoder_impl::general_work(int noutput_items,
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
        if (static_cast<int>(d_payload.size()) >= d_payload_length) {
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
