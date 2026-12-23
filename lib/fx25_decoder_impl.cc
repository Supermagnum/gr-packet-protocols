/*
 * Copyright 2024 gr-packet-protocols
 * SPDX-License-Identifier: GPL-3.0-or-later
 *
 * Hunt the 64-bit FX.25 correlation tag, then Reed-Solomon decode the
 * codeblock before checking the inner AX.25 FCS.
 */

#ifdef HAVE_CONFIG_H
#include "config.h"
#endif

#include "fx25_decoder_impl.h"
#include <algorithm>
#include <gnuradio/io_signature.h>
#include <gnuradio/packet_protocols/fx25_il2p_codec.h>

namespace gr {
namespace packet_protocols {

fx25_decoder::sptr fx25_decoder::make(int interleaver_depth)
{
    return gnuradio::make_block_sptr<fx25_decoder_impl>(interleaver_depth);
}

fx25_decoder_impl::fx25_decoder_impl(int interleaver_depth)
    : gr::block("fx25_decoder",
                gr::io_signature::make(1, 1, sizeof(char)),
                gr::io_signature::make(1, 1, sizeof(char))),
      d_interleaver_depth(interleaver_depth > 0 ? interleaver_depth : 1)
{
}

void fx25_decoder_impl::set_interleaver_depth(int depth)
{
    d_interleaver_depth = depth > 0 ? depth : 1;
}

void fx25_decoder_impl::forecast(int noutput_items, gr_vector_int& ninput_items_required)
{
    const int pending = static_cast<int>(d_out_queue.size());
    if (noutput_items <= pending) {
        ninput_items_required[0] = 0;
        return;
    }
    ninput_items_required[0] = std::max((noutput_items - pending) * 8, 1);
}

int fx25_decoder_impl::general_work(int noutput_items,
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
        process_bit(in[consumed++] != 0);
        while (produced < noutput_items && !d_out_queue.empty()) {
            out[produced++] = static_cast<char>(d_out_queue.front());
            d_out_queue.pop_front();
        }
    }

    consume_each(consumed);
    return produced;
}

void fx25_decoder_impl::process_bit(bool bit)
{
    if (!d_collecting) {
        d_shift = (d_shift >> 1) | (bit ? (1ULL << 63) : 0);
        if (d_bits < 64)
            d_bits++;
        if (d_bits >= 64) {
            int tag = fx25_find_tag(d_shift, 8);
            if (tag >= 0) {
                int count = 0;
                const Fx25TagInfo* table = fx25_tag_table(&count);
                d_tag_id = tag;
                d_need_bits = table[tag].n_block_radio * 8;
                d_collecting = true;
                d_block.clear();
                d_byte = 0;
                d_byte_bits = 0;
            }
        }
        return;
    }

    if (bit)
        d_byte = static_cast<uint8_t>(d_byte | (1u << d_byte_bits));
    d_byte_bits++;
    d_need_bits--;
    if (d_byte_bits == 8) {
        d_block.push_back(d_byte);
        d_byte = 0;
        d_byte_bits = 0;
    }
    if (d_need_bits <= 0)
        finish_block();
}

void fx25_decoder_impl::finish_block()
{
    int count = 0;
    const Fx25TagInfo* table = fx25_tag_table(&count);
    std::vector<uint8_t> stuffed;
    if (d_tag_id >= 0 && d_tag_id < count &&
        fx25_correct_codeblock(d_block, table[d_tag_id], d_interleaver_depth, stuffed)) {
        d_hdlc_acc.insert(d_hdlc_acc.end(), stuffed.begin(), stuffed.end());
        std::vector<uint8_t> ax25;
        if (hdlc_extract_ax25(d_hdlc_acc, ax25) && ax25_check_fcs(ax25)) {
            for (uint8_t b : ax25)
                d_out_queue.push_back(b);
            d_hdlc_acc.clear();
        } else if (d_hdlc_acc.size() > 2048) {
            d_hdlc_acc.clear();
        }
    } else {
        d_hdlc_acc.clear();
    }
    d_collecting = false;
    d_tag_id = -1;
    d_shift = 0;
    d_bits = 0;
    d_block.clear();
}

} // namespace packet_protocols
} // namespace gr
