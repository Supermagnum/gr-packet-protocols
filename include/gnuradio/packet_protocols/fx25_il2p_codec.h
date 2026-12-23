/*
 * Copyright 2024 gr-packet-protocols
 *
 * SPDX-License-Identifier: GPL-3.0-or-later
 *
 * Published FX.25 and IL2P framing helpers.
 *
 * FX.25: 64-bit Gold-code correlation tag, unmodified AX.25 (flags and bit
 * stuffing included) inside the Reed-Solomon codeblock. Tag is outside FEC.
 * Reference: TAPR FX.25 draft 0.01 and Dire Wolf AX25_plus_FEC notes.
 *
 * IL2P: unscrambled preamble and 0xF15E48 sync, multiplicative scrambler
 * x^9+x^4+1 reset per block, RS after scrambling, parity unscrambled, header
 * FEC-protected. Reference: IL2P draft and Dire Wolf il2p_*.c.
 */

#ifndef INCLUDED_PACKET_PROTOCOLS_FX25_IL2P_CODEC_H
#define INCLUDED_PACKET_PROTOCOLS_FX25_IL2P_CODEC_H

#include <gnuradio/packet_protocols/api.h>
#include <cstdint>
#include <string>
#include <vector>

namespace gr {
namespace packet_protocols {

struct Fx25TagInfo {
    uint64_t value;
    int n_block_radio;
    int k_data_radio;
    int k_data_rs;
    int nroots;
    int tag_id;
};

PACKET_PROTOCOLS_API const Fx25TagInfo* fx25_tag_table(int* count);
PACKET_PROTOCOLS_API int fx25_find_tag(uint64_t received, int max_hamming = 8);
PACKET_PROTOCOLS_API int fx25_pick_tag(int fec_type, int data_len);

PACKET_PROTOCOLS_API std::vector<uint8_t> fx25_interleave(const std::vector<uint8_t>& data,
                                                         int depth);
PACKET_PROTOCOLS_API std::vector<uint8_t> fx25_deinterleave(const std::vector<uint8_t>& data,
                                                           int depth);

PACKET_PROTOCOLS_API std::vector<uint8_t>
fx25_encode_ax25(const std::vector<uint8_t>& ax25_unstuffed_without_flags,
                 int fec_type,
                 int interleaver_depth);

PACKET_PROTOCOLS_API bool fx25_correct_codeblock(const std::vector<uint8_t>& radio_block,
                                                 const Fx25TagInfo& tag,
                                                 int interleaver_depth,
                                                 std::vector<uint8_t>& stuffed_radio);

PACKET_PROTOCOLS_API bool fx25_decode_codeblock(const std::vector<uint8_t>& radio_block,
                                                const Fx25TagInfo& tag,
                                                int interleaver_depth,
                                                std::vector<uint8_t>& ax25_unstuffed);

PACKET_PROTOCOLS_API void push_lsb_bits_raw(uint8_t byte, std::vector<uint8_t>& q);
PACKET_PROTOCOLS_API void push_lsb_bits_stuffed(uint8_t byte,
                                                std::vector<uint8_t>& q,
                                                int& ones_run);
PACKET_PROTOCOLS_API void push_msb_bits_raw(uint8_t byte, std::vector<uint8_t>& q);

PACKET_PROTOCOLS_API std::vector<uint8_t>
hdlc_frame_ax25(const std::vector<uint8_t>& unstuffed_without_flags);

PACKET_PROTOCOLS_API bool hdlc_extract_ax25(const std::vector<uint8_t>& stuffed_bytes,
                                            std::vector<uint8_t>& unstuffed_without_flags);

PACKET_PROTOCOLS_API uint16_t ax25_fcs(const uint8_t* data, size_t len);
PACKET_PROTOCOLS_API bool ax25_check_fcs(const std::vector<uint8_t>& unstuffed_without_flags);

PACKET_PROTOCOLS_API std::vector<uint8_t>
build_ax25_ui_frame(const std::string& dest_call,
                    const std::string& dest_ssid,
                    const std::string& src_call,
                    const std::string& src_ssid,
                    const std::vector<uint8_t>& info);

PACKET_PROTOCOLS_API std::vector<uint8_t>
extract_ax25_info(const std::vector<uint8_t>& unstuffed_without_flags);

PACKET_PROTOCOLS_API void il2p_scramble_block(const uint8_t* in, uint8_t* out, int len);
PACKET_PROTOCOLS_API void il2p_descramble_block(const uint8_t* in, uint8_t* out, int len);

PACKET_PROTOCOLS_API std::vector<uint8_t>
il2p_encode_payload_frame(const std::string& dest_call,
                          const std::string& dest_ssid,
                          const std::string& src_call,
                          const std::string& src_ssid,
                          const std::vector<uint8_t>& payload,
                          bool max_fec);

PACKET_PROTOCOLS_API bool il2p_decode_payload_frame(const std::vector<uint8_t>& bytes_after_sync,
                                                    std::vector<uint8_t>& payload);

PACKET_PROTOCOLS_API bool rs_encode_short(const std::vector<uint8_t>& data,
                                          int nroots,
                                          std::vector<uint8_t>& parity);
PACKET_PROTOCOLS_API bool rs_decode_short(std::vector<uint8_t>& data_and_parity,
                                          int data_len,
                                          int nroots);

} // namespace packet_protocols
} // namespace gr

#endif
