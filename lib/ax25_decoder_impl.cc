/*
 * Copyright 2024 gr-packet-protocols
 * SPDX-License-Identifier: GPL-3.0-or-later
 */

#ifdef HAVE_CONFIG_H
#include "config.h"
#endif

#include "ax25_decoder_impl.h"
#include <algorithm>
#include <gnuradio/io_signature.h>
#include <gnuradio/packet_protocols/fx25_il2p_codec.h>

namespace gr {
namespace packet_protocols {

ax25_decoder::sptr ax25_decoder::make()
{
    return gnuradio::make_block_sptr<ax25_decoder_impl>();
}

ax25_decoder_impl::ax25_decoder_impl()
    : gr::block("ax25_decoder",
                gr::io_signature::make(1, 1, sizeof(char)),
                gr::io_signature::make(1, 1, sizeof(char))),
      d_state(STATE_IDLE),
      d_bit_buffer(0),
      d_bit_count(0),
      d_frame_buffer(4096),
      d_frame_length(0),
      d_ones_count(0),
      d_escaped(false)
{
}

ax25_decoder_impl::~ax25_decoder_impl() {}

void ax25_decoder_impl::forecast(int noutput_items, gr_vector_int& ninput_items_required)
{
    const int pending = static_cast<int>(d_out_queue.size());
    if (noutput_items <= pending) {
        ninput_items_required[0] = 0;
        return;
    }
    const int deficit = noutput_items - pending;
    ninput_items_required[0] = std::max(deficit * 8, 1);
}

int ax25_decoder_impl::general_work(int noutput_items,
                                    gr_vector_int& ninput_items,
                                    gr_vector_const_void_star& input_items,
                                    gr_vector_void_star& output_items)
{
    const char* in = static_cast<const char*>(input_items[0]);
    char* out = static_cast<char*>(output_items[0]);
    int produced = 0;
    int consumed = 0;
    const int nin = ninput_items[0];

    while (produced < noutput_items && !d_out_queue.empty()) {
        out[produced++] = static_cast<char>(d_out_queue.front());
        d_out_queue.pop_front();
    }

    while (produced < noutput_items && consumed < nin) {
        bool bit = in[consumed] != 0;
        consumed++;
        process_bit(bit);

        if (d_state == STATE_FRAME_COMPLETE) {
            if (d_frame_length > 0 && validate_frame()) {
                for (int j = 0; j < d_frame_length; j++)
                    d_out_queue.push_back(d_frame_buffer[j]);
            }
            // The closing flag may also open the next frame.
            d_state = STATE_FLAG;
            d_frame_length = 0;
            d_bit_buffer = 0;
            d_bit_count = 0;
            d_ones_count = 0;
            d_escaped = false;

            while (produced < noutput_items && !d_out_queue.empty()) {
                out[produced++] = static_cast<char>(d_out_queue.front());
                d_out_queue.pop_front();
            }
        }
    }

    consume_each(consumed);
    return produced;
}

void ax25_decoder_impl::process_bit(bool bit)
{
    switch (d_state) {
    case STATE_IDLE:
        if (bit) {
            d_ones_count++;
            if (d_ones_count >= 6) {
                d_state = STATE_FLAG;
                d_ones_count = 0;
                d_bit_buffer = 0;
                d_bit_count = 0;
                d_frame_length = 0;
            }
        } else {
            d_ones_count = 0;
        }
        break;

    case STATE_FLAG:
        if (!bit) {
            d_state = STATE_DATA;
            d_bit_buffer = 0;
            d_bit_count = 0;
            d_ones_count = 0;
        }
        break;

    case STATE_DATA: {
        auto append_data_bit = [&](bool data_bit) {
            if (data_bit)
                d_bit_buffer = static_cast<uint8_t>(d_bit_buffer | (1u << d_bit_count));
            d_bit_count++;
            if (d_bit_count == 8) {
                if (d_frame_length < static_cast<int>(d_frame_buffer.size())) {
                    d_frame_buffer[d_frame_length] = d_bit_buffer;
                    d_frame_length++;
                }
                d_bit_buffer = 0;
                d_bit_count = 0;
            }
        };

        if (bit) {
            d_ones_count++;
            if (d_ones_count >= 6) {
                d_state = STATE_FRAME_COMPLETE;
                return;
            }
            append_data_bit(true);
        } else {
            if (d_ones_count == 5) {
                d_ones_count = 0;
                return;
            }
            d_ones_count = 0;
            append_data_bit(false);
        }
    } break;

    case STATE_FRAME_COMPLETE:
        break;
    }
}

bool ax25_decoder_impl::validate_frame()
{
    std::vector<uint8_t> frame(d_frame_buffer.begin(),
                               d_frame_buffer.begin() + d_frame_length);
    return ax25_check_fcs(frame);
}

uint16_t ax25_decoder_impl::calculate_fcs()
{
    if (d_frame_length < 2)
        return 0;
    return ax25_fcs(d_frame_buffer.data(), static_cast<size_t>(d_frame_length - 2));
}

std::string ax25_decoder_impl::extract_callsign(int start_pos)
{
    std::string callsign;
    for (int i = 0; i < 6; i++) {
        char c = static_cast<char>((d_frame_buffer[start_pos + i] >> 1) & 0x7F);
        if (c != ' ')
            callsign += c;
    }
    return callsign;
}

int ax25_decoder_impl::extract_ssid(int pos)
{
    return (d_frame_buffer[pos] >> 1) & 0x0F;
}

} // namespace packet_protocols
} // namespace gr
