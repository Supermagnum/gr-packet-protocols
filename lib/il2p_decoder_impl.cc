/*
 * Copyright 2024 gr-packet-protocols
 * SPDX-License-Identifier: GPL-3.0-or-later
 *
 * Hunt IL2P sync, correct header with RS, then decode payload. Integrity is
 * implied by successful RS decode of header and payload blocks.
 */

#ifdef HAVE_CONFIG_H
#include "config.h"
#endif

#include "il2p_decoder_impl.h"
#include <algorithm>
#include <gnuradio/io_signature.h>
#include <gnuradio/packet_protocols/fx25_il2p_codec.h>

namespace gr {
namespace packet_protocols {

il2p_decoder::sptr il2p_decoder::make()
{
    return gnuradio::make_block_sptr<il2p_decoder_impl>();
}

il2p_decoder_impl::il2p_decoder_impl()
    : gr::block("il2p_decoder",
                gr::io_signature::make(1, 1, sizeof(char)),
                gr::io_signature::make(1, 1, sizeof(char)))
{
}

void il2p_decoder_impl::forecast(int noutput_items, gr_vector_int& ninput_items_required)
{
    const int pending = static_cast<int>(d_out_queue.size());
    if (noutput_items <= pending) {
        ninput_items_required[0] = 0;
        return;
    }
    ninput_items_required[0] = std::max((noutput_items - pending) * 8, 1);
}

int il2p_decoder_impl::general_work(int noutput_items,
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

void il2p_decoder_impl::process_bit(bool bit)
{
    if (!d_collecting) {
        d_shift = ((d_shift << 1) | (bit ? 1u : 0u)) & 0xFFFFFFu;
        if (d_bits < 24)
            d_bits++;
        if (d_bits >= 24 && d_shift == 0xF15E48u) {
            d_collecting = true;
            d_frame.clear();
            d_byte = 0;
            d_byte_bits = 0;
            d_need = 15; // header + parity first
        }
        return;
    }

    d_byte = static_cast<uint8_t>((d_byte << 1) | (bit ? 1 : 0));
    d_byte_bits++;
    if (d_byte_bits == 8) {
        d_frame.push_back(d_byte);
        d_byte = 0;
        d_byte_bits = 0;
        try_finish();
    }
}

void il2p_decoder_impl::try_finish()
{
    if (d_frame.size() < 15)
        return;
    std::vector<uint8_t> payload;
    if (il2p_decode_payload_frame(d_frame, payload)) {
        for (uint8_t b : payload)
            d_out_queue.push_back(b);
        d_collecting = false;
        d_shift = 0;
        d_bits = 0;
        d_frame.clear();
        return;
    }
    // Header not yet complete or payload still arriving. If header RS fails
    // after 15 bytes, keep collecting a conservative maximum and retry.
    if (d_frame.size() >= 15 + 1023 + 5 * 16) {
        d_collecting = false;
        d_shift = 0;
        d_bits = 0;
        d_frame.clear();
    }
}

} // namespace packet_protocols
} // namespace gr
