// SPDX-License-Identifier: GPL-3.0-or-later
#ifndef GNURADIO4_PACKET_PROTOCOLS_DETAIL_FX_IL2P_CODEC_HPP
#define GNURADIO4_PACKET_PROTOCOLS_DETAIL_FX_IL2P_CODEC_HPP

#include <gnuradio-4.0/packet_protocols/detail/ProtocolConstants.hpp>
#include <gnuradio-4.0/packet_protocols/detail/ReedSolomon.hpp>

#include <algorithm>
#include <cstdint>
#include <cstring>
#include <map>
#include <memory>
#include <mutex>
#include <optional>
#include <string>
#include <utility>
#include <vector>

namespace gnuradio4::packet_protocols::detail {

struct Fx25TagInfo {
    std::uint64_t value;
    int n_block_radio;
    int k_data_radio;
    int k_data_rs;
    int nroots;
    int tag_id;
};

namespace {

const Fx25TagInfo kTags[] = {
    {0x566ED2717946107EULL, 0, 0, 0, 0, 0},
    {0xB74DB7DF8A532F3EULL, 255, 239, 239, 16, 1},
    {0x26FF60A600CC8FDEULL, 144, 128, 239, 16, 2},
    {0xC7DC0508F3D9B09EULL, 80, 64, 239, 16, 3},
    {0x8F056EB4369660EELL, 48, 32, 239, 16, 4},
    {0x6E260B1AC5835FAEULL, 255, 223, 223, 32, 5},
    {0xFF94DC634F1CFF4EULL, 160, 128, 223, 32, 6},
    {0x1EB7B9CDBC09C00EULL, 96, 64, 223, 32, 7},
    {0xDBF869BD2DBB1776ULL, 64, 32, 223, 32, 8},
    {0x3ADB0C13DEAE2836ULL, 255, 191, 191, 64, 9},
    {0xAB69DB6A543188D6ULL, 192, 128, 191, 64, 10},
    {0x4A4ABEC4A724B796ULL, 128, 64, 191, 64, 11},
};

int popcount64(uint64_t x)
{
    int n = 0;
    while (x) {
        n += static_cast<int>(x & 1ULL);
        x >>= 1;
    }
    return n;
}

std::mutex& rs_mutex()
{
    static std::mutex mu;
    return mu;
}

ReedSolomonEncoder& encoder_for(int nroots, int fcr = 1)
{
    static std::map<std::pair<int, int>, std::unique_ptr<ReedSolomonEncoder>> cache;
    auto key = std::make_pair(nroots, fcr);
    auto& slot = cache[key];
    if (!slot)
        slot = std::make_unique<ReedSolomonEncoder>(255, 255 - nroots, fcr);
    return *slot;
}

ReedSolomonDecoder& decoder_for(int nroots, int fcr = 1)
{
    static std::map<std::pair<int, int>, std::unique_ptr<ReedSolomonDecoder>> cache;
    auto key = std::make_pair(nroots, fcr);
    auto& slot = cache[key];
    if (!slot)
        slot = std::make_unique<ReedSolomonDecoder>(255, 255 - nroots, fcr);
    return *slot;
}

constexpr int kIl2pFcr = 0;

int fx25_nroots_for_fec(int fec_type)
{
    if (fec_type == 1)
        return 16;
    if (fec_type == 3)
        return 64;
    if (fec_type >= 4)
        return 64;
    return 32;
}

int fx25_max_k_for_fec(int fec_type)
{
    const int nroots = fx25_nroots_for_fec(fec_type);
    int max_k = 0;
    for (int i = 1; i <= 11; ++i) {
        if (kTags[i].nroots == nroots && kTags[i].k_data_radio > max_k)
            max_k = kTags[i].k_data_radio;
    }
    return max_k;
}

int ascii_to_sixbit(int a)
{
    if (a >= ' ' && a <= '_')
        return a - ' ';
    if (a >= 'a' && a <= 'z')
        return (a - 32) - ' ';
    return 31;
}

int sixbit_to_ascii(int s) { return s + ' '; }

void set_field(uint8_t* hdr, int bit_num, int lsb_index, int width, int value)
{
    while (width > 0 && value != 0) {
        if (value & 1)
            hdr[lsb_index] = static_cast<uint8_t>(hdr[lsb_index] | (1 << bit_num));
        value >>= 1;
        lsb_index--;
        width--;
    }
}

int get_field(const uint8_t* hdr, int bit_num, int lsb_index, int width)
{
    int result = 0;
    lsb_index -= width - 1;
    while (width > 0) {
        result <<= 1;
        if (hdr[lsb_index] & (1 << bit_num))
            result |= 1;
        lsb_index++;
        width--;
    }
    return result;
}

void scramble_bit_tx(int in, int* state, int* out)
{
    *out = ((*state >> 4) ^ *state) & 1;
    *state = (((in ^ *state) & 1) << 9 | (*state ^ ((*state & 1) << 4))) >> 1;
}

int descramble_bit_rx(int in, int* state)
{
    int out = (in ^ *state) & 1;
    *state = ((*state >> 1) | ((in & 1) << 8)) ^ ((in & 1) << 3);
    return out;
}

int il2p_payload_layout(int payload_size,
                        bool max_fec,
                        int* block_count,
                        int* small_sz,
                        int* large_sz,
                        int* large_count,
                        int* small_count,
                        int* parity)
{
    if (payload_size < 0 || payload_size > 1023)
        return -1;
    if (payload_size == 0) {
        *block_count = 0;
        *small_sz = *large_sz = *large_count = *small_count = 0;
        *parity = max_fec ? 16 : 2;
        return 0;
    }
    if (max_fec) {
        *block_count = (payload_size + 238) / 239;
        *small_sz = payload_size / *block_count;
        *large_sz = *small_sz + 1;
        *large_count = payload_size - (*block_count * *small_sz);
        *small_count = *block_count - *large_count;
        *parity = 16;
    } else {
        *block_count = (payload_size + 246) / 247;
        *small_sz = payload_size / *block_count;
        *large_sz = *small_sz + 1;
        *large_count = payload_size - (*block_count * *small_sz);
        *small_count = *block_count - *large_count;
        if (*small_sz <= 61)
            *parity = 2;
        else if (*small_sz <= 123)
            *parity = 4;
        else if (*small_sz <= 185)
            *parity = 6;
        else if (*small_sz <= 247)
            *parity = 8;
        else
            return -1;
    }
    return (*small_count * (*small_sz + *parity) + *large_count * (*large_sz + *parity));
}

void encode_il2p_type1_header(const std::string& dest_call,
                              const std::string& dest_ssid,
                              const std::string& src_call,
                              const std::string& src_ssid,
                              int payload_len,
                              bool max_fec,
                              uint8_t hdr[13])
{
    std::memset(hdr, 0, 13);
    for (size_t i = 0; i < dest_call.size() && i < 6; ++i)
        hdr[i] = static_cast<uint8_t>(ascii_to_sixbit(static_cast<unsigned char>(dest_call[i])));
    for (size_t i = 0; i < src_call.size() && i < 6; ++i)
        hdr[6 + i] = static_cast<uint8_t>(ascii_to_sixbit(static_cast<unsigned char>(src_call[i])));
    int dssid = dest_ssid.empty() ? 0 : std::stoi(dest_ssid);
    int sssid = src_ssid.empty() ? 0 : std::stoi(src_ssid);
    hdr[12] = static_cast<uint8_t>(((dssid & 0x0F) << 4) | (sssid & 0x0F));
    set_field(hdr, 6, 0, 1, 1);          // UI
    set_field(hdr, 6, 4, 4, 0xF);        // no L3
    set_field(hdr, 6, 11, 7, (5 << 3));  // UI control
    set_field(hdr, 7, 0, 1, max_fec ? 1 : 0);
    set_field(hdr, 7, 1, 1, 1); // type 1
    set_field(hdr, 7, 11, 10, payload_len);
}

} // namespace

inline const Fx25TagInfo* fx25_tag_table(int* count)
{
    if (count)
        *count = static_cast<int>(sizeof(kTags) / sizeof(kTags[0]));
    return kTags;
}

inline int fx25_find_tag(uint64_t received, int max_hamming = 8)
{
    int best = -1;
    int best_d = max_hamming + 1;
    for (int i = 1; i <= 11; ++i) {
        int d = popcount64(received ^ kTags[i].value);
        if (d < best_d) {
            best_d = d;
            best = i;
        }
    }
    if (best_d <= max_hamming)
        return best;
    return -1;
}

inline int fx25_pick_tag(int fec_type, int data_len)
{
    int nroots = 32;
    if (fec_type == 1)
        nroots = 16;
    else if (fec_type == 3)
        nroots = 64;
    else if (fec_type >= 4)
        nroots = 64;
    int best = -1;
    for (int i = 1; i <= 11; ++i) {
        if (kTags[i].nroots != nroots)
            continue;
        if (data_len <= kTags[i].k_data_radio) {
            if (best < 0 || kTags[i].k_data_radio < kTags[best].k_data_radio)
                best = i;
        }
    }
    if (best >= 0)
        return best;
    for (int i = 1; i <= 11; ++i) {
        if (kTags[i].nroots == nroots && kTags[i].k_data_radio == 0)
            continue;
        if (kTags[i].nroots == nroots && data_len <= kTags[i].k_data_radio)
            return i;
    }
    return -1;
}

inline std::vector<uint8_t> fx25_interleave(const std::vector<uint8_t>& data, int depth)
{
    if (depth <= 1 || data.empty())
        return data;
    const size_t n = data.size();
    const size_t rows = static_cast<size_t>(depth);
    const size_t cols = (n + rows - 1) / rows;
    std::vector<uint8_t> out;
    out.reserve(n);
    for (size_t c = 0; c < cols; ++c) {
        for (size_t r = 0; r < rows; ++r) {
            size_t src = r * cols + c;
            if (src < n)
                out.push_back(data[src]);
        }
    }
    return out;
}

inline std::vector<uint8_t> fx25_deinterleave(const std::vector<uint8_t>& data, int depth)
{
    if (depth <= 1 || data.empty())
        return data;
    const size_t n = data.size();
    const size_t rows = static_cast<size_t>(depth);
    const size_t cols = (n + rows - 1) / rows;
    std::vector<uint8_t> out(n, 0);
    size_t idx = 0;
    for (size_t c = 0; c < cols; ++c) {
        for (size_t r = 0; r < rows; ++r) {
            size_t dst = r * cols + c;
            if (dst < n && idx < n)
                out[dst] = data[idx++];
        }
    }
    return out;
}

inline void push_lsb_bits_raw(uint8_t byte, std::vector<uint8_t>& q)
{
    for (int bp = 0; bp < 8; ++bp)
        q.push_back(static_cast<uint8_t>((byte >> bp) & 1));
}

inline void push_lsb_bits_stuffed(uint8_t byte, std::vector<uint8_t>& q, int& ones_run)
{
    for (int bp = 0; bp < 8; ++bp) {
        const bool bit = ((byte >> bp) & 1) != 0;
        q.push_back(bit ? 1 : 0);
        if (bit) {
            ones_run++;
            if (ones_run == 5) {
                q.push_back(0);
                ones_run = 0;
            }
        } else {
            ones_run = 0;
        }
    }
}

inline void push_msb_bits_raw(uint8_t byte, std::vector<uint8_t>& q)
{
    for (int bp = 7; bp >= 0; --bp)
        q.push_back(static_cast<uint8_t>((byte >> bp) & 1));
}

inline uint16_t ax25_fcs(const uint8_t* data, size_t len)
{
    uint16_t fcs = 0xFFFF;
    for (size_t i = 0; i < len; ++i) {
        fcs ^= data[i];
        for (int j = 0; j < 8; ++j) {
            if (fcs & 1)
                fcs = static_cast<uint16_t>((fcs >> 1) ^ 0x8408);
            else
                fcs = static_cast<uint16_t>(fcs >> 1);
        }
    }
    return static_cast<uint16_t>(fcs ^ 0xFFFF);
}

inline bool ax25_check_fcs(const std::vector<uint8_t>& unstuffed_without_flags)
{
    if (unstuffed_without_flags.size() < 17)
        return false;
    uint16_t got = static_cast<uint16_t>(
        unstuffed_without_flags[unstuffed_without_flags.size() - 2] |
        (unstuffed_without_flags[unstuffed_without_flags.size() - 1] << 8));
    uint16_t want = ax25_fcs(unstuffed_without_flags.data(), unstuffed_without_flags.size() - 2);
    return got == want;
}

inline std::vector<uint8_t> hdlc_frame_ax25(const std::vector<uint8_t>& unstuffed_without_flags)
{
    std::vector<uint8_t> bits;
    int ones = 0;
    push_lsb_bits_raw(0x7E, bits);
    ones = 0;
    for (uint8_t b : unstuffed_without_flags)
        push_lsb_bits_stuffed(b, bits, ones);
    push_lsb_bits_raw(0x7E, bits);
    std::vector<uint8_t> bytes((bits.size() + 7) / 8, 0);
    for (size_t i = 0; i < bits.size(); ++i) {
        if (bits[i])
            bytes[i / 8] = static_cast<uint8_t>(bytes[i / 8] | (1u << (i % 8)));
    }
    return bytes;
}

inline bool hdlc_extract_ax25(const std::vector<uint8_t>& stuffed_bytes,
                       std::vector<uint8_t>& unstuffed_without_flags)
{
    unstuffed_without_flags.clear();
    std::vector<uint8_t> bits;
    bits.reserve(stuffed_bytes.size() * 8);
    for (uint8_t b : stuffed_bytes) {
        for (int i = 0; i < 8; ++i)
            bits.push_back(static_cast<uint8_t>((b >> i) & 1));
    }
    enum { IDLE, FLAG, DATA } state = IDLE;
    int ones = 0;
    uint8_t acc = 0;
    int nbits = 0;
    bool started = false;
    for (uint8_t bit : bits) {
        if (state == IDLE) {
            if (bit) {
                ones++;
                if (ones >= 6) {
                    state = FLAG;
                    ones = 0;
                }
            } else {
                ones = 0;
            }
        } else if (state == FLAG) {
            if (!bit) {
                state = DATA;
                ones = 0;
                acc = 0;
                nbits = 0;
                started = true;
            }
        } else {
            if (bit) {
                ones++;
                if (ones >= 6) {
                    return started && !unstuffed_without_flags.empty();
                }
                acc = static_cast<uint8_t>(acc | (1u << nbits));
                nbits++;
            } else {
                if (ones == 5) {
                    ones = 0;
                    continue;
                }
                ones = 0;
                nbits++;
            }
            if (nbits == 8) {
                unstuffed_without_flags.push_back(acc);
                acc = 0;
                nbits = 0;
            }
        }
    }
    return false;
}

static void put_ax25_addr(std::vector<uint8_t>& out, const std::string& call, int ssid, bool last)
{
    for (int i = 0; i < 6; ++i) {
        char c = (i < static_cast<int>(call.size())) ? call[static_cast<size_t>(i)] : ' ';
        if (c >= 'a' && c <= 'z')
            c = static_cast<char>(c - 32);
        out.push_back(static_cast<uint8_t>(static_cast<unsigned char>(c) << 1));
    }
    uint8_t s = static_cast<uint8_t>(0x60 | ((ssid & 0x0F) << 1) | (last ? 1 : 0));
    out.push_back(s);
}

inline std::vector<uint8_t> build_ax25_ui_frame(const std::string& dest_call,
                                         const std::string& dest_ssid,
                                         const std::string& src_call,
                                         const std::string& src_ssid,
                                         const std::vector<uint8_t>& info)
{
    std::vector<uint8_t> f;
    int dssid = dest_ssid.empty() ? 0 : std::stoi(dest_ssid);
    int sssid = src_ssid.empty() ? 0 : std::stoi(src_ssid);
    put_ax25_addr(f, dest_call, dssid, false);
    put_ax25_addr(f, src_call, sssid, true);
    f.push_back(0x03);
    f.push_back(0xF0);
    f.insert(f.end(), info.begin(), info.end());
    uint16_t fcs = ax25_fcs(f.data(), f.size());
    f.push_back(static_cast<uint8_t>(fcs & 0xFF));
    f.push_back(static_cast<uint8_t>((fcs >> 8) & 0xFF));
    return f;
}

inline std::vector<uint8_t> extract_ax25_info(const std::vector<uint8_t>& unstuffed_without_flags)
{
    if (unstuffed_without_flags.size() < 17)
        return {};
    return std::vector<uint8_t>(unstuffed_without_flags.begin() + 16,
                                unstuffed_without_flags.end() - 2);
}

inline bool rs_encode_short(const std::vector<uint8_t>& data, int nroots, std::vector<uint8_t>& parity)
{
    if (nroots <= 0 || nroots >= 255)
        return false;
    const int k = 255 - nroots;
    if (static_cast<int>(data.size()) > k)
        return false;
    // Dire Wolf right-aligns shortened IL2P data in the 255-byte RS block.
    std::vector<uint8_t> block(static_cast<size_t>(k), 0);
    std::copy(data.begin(), data.end(), block.end() - static_cast<std::ptrdiff_t>(data.size()));
    std::lock_guard<std::mutex> lock(rs_mutex());
    auto coded = encoder_for(nroots, kIl2pFcr).encode(block);
    parity.assign(coded.begin() + k, coded.end());
    return static_cast<int>(parity.size()) == nroots;
}

inline bool rs_decode_short(std::vector<uint8_t>& data_and_parity, int data_len, int nroots)
{
    if (data_len < 0 || nroots <= 0 ||
        static_cast<int>(data_and_parity.size()) != data_len + nroots)
        return false;
    const int k = 255 - nroots;
    const int n = data_len + nroots;
    std::vector<uint8_t> work(255, 0);
    for (int i = 0; i < n; ++i)
        work[static_cast<size_t>(255 - n + i)] = data_and_parity[static_cast<size_t>(i)];
    std::vector<uint8_t> decoded;
    {
        std::lock_guard<std::mutex> lock(rs_mutex());
        if (!decoder_for(nroots, kIl2pFcr).decode(work, decoded))
            return false;
    }
    for (int i = 0; i < data_len; ++i)
        data_and_parity[static_cast<size_t>(i)] = decoded[static_cast<size_t>(k - data_len + i)];
    return true;
}

static std::vector<uint8_t> fx25_encode_one_block(const std::vector<uint8_t>& stuffed,
                                                int fec_type,
                                                int interleaver_depth)
{
    int tag_id = fx25_pick_tag(fec_type, static_cast<int>(stuffed.size()));
    if (tag_id < 0)
        return {};
    const Fx25TagInfo& tag = kTags[tag_id];
    if (tag.k_data_rs + tag.nroots > 255)
        return {};
    std::vector<uint8_t> data(static_cast<size_t>(tag.k_data_radio), 0x7E);
    if (static_cast<int>(stuffed.size()) > tag.k_data_radio)
        return {};
    std::copy(stuffed.begin(), stuffed.end(), data.begin());
    std::vector<uint8_t> rs_data(static_cast<size_t>(tag.k_data_rs), 0);
    std::copy(data.begin(), data.end(), rs_data.begin());
    std::vector<uint8_t> coded;
    {
        std::lock_guard<std::mutex> lock(rs_mutex());
        coded = encoder_for(tag.nroots).encode(rs_data);
    }
    if (static_cast<int>(coded.size()) < tag.k_data_rs + tag.nroots)
        return {};
    std::vector<uint8_t> radio;
    radio.insert(radio.end(), coded.begin(), coded.begin() + tag.k_data_radio);
    radio.insert(radio.end(),
                 coded.begin() + tag.k_data_rs,
                 coded.begin() + tag.k_data_rs + tag.nroots);
    radio = fx25_interleave(radio, interleaver_depth);
    std::vector<uint8_t> out;
    for (int k = 0; k < 8; ++k)
        out.push_back(static_cast<uint8_t>((tag.value >> (k * 8)) & 0xFF));
    out.insert(out.end(), radio.begin(), radio.end());
    return out;
}

inline std::vector<uint8_t> fx25_encode_ax25(const std::vector<uint8_t>& ax25_unstuffed_without_flags,
                                      int fec_type,
                                      int interleaver_depth)
{
    std::vector<uint8_t> stuffed = hdlc_frame_ax25(ax25_unstuffed_without_flags);
    const int max_k = fx25_max_k_for_fec(fec_type);
    if (max_k <= 0 || stuffed.empty())
        return {};
    if (static_cast<int>(stuffed.size()) <= max_k)
        return fx25_encode_one_block(stuffed, fec_type, interleaver_depth);

    // Published FX.25 carries at most one shortened RS block (max 239 data
    // bytes). Frames whose stuffed AX.25 image is longer are split across
    // consecutive tagged blocks so 256-byte payloads can still be carried.
    std::vector<uint8_t> out;
    size_t off = 0;
    while (off < stuffed.size()) {
        const size_t chunk = std::min(static_cast<size_t>(max_k), stuffed.size() - off);
        std::vector<uint8_t> part(stuffed.begin() + static_cast<std::ptrdiff_t>(off),
                                  stuffed.begin() + static_cast<std::ptrdiff_t>(off + chunk));
        auto block = fx25_encode_one_block(part, fec_type, interleaver_depth);
        if (block.empty())
            return {};
        out.insert(out.end(), block.begin(), block.end());
        off += chunk;
    }
    return out;
}

inline bool fx25_correct_codeblock(const std::vector<uint8_t>& radio_block,
                            const Fx25TagInfo& tag,
                            int interleaver_depth,
                            std::vector<uint8_t>& stuffed_radio)
{
    stuffed_radio.clear();
    if (static_cast<int>(radio_block.size()) != tag.n_block_radio)
        return false;
    if (tag.k_data_rs < tag.k_data_radio || tag.k_data_rs + tag.nroots > 255)
        return false;
    auto deint = fx25_deinterleave(radio_block, interleaver_depth);
    if (static_cast<int>(deint.size()) != tag.n_block_radio)
        return false;
    std::vector<uint8_t> work(255, 0);
    for (int i = 0; i < tag.k_data_radio; ++i)
        work[static_cast<size_t>(i)] = deint[static_cast<size_t>(i)];
    for (int i = 0; i < tag.nroots; ++i)
        work[static_cast<size_t>(tag.k_data_rs + i)] =
            deint[static_cast<size_t>(tag.k_data_radio + i)];
    std::vector<uint8_t> decoded;
    {
        std::lock_guard<std::mutex> lock(rs_mutex());
        if (!decoder_for(tag.nroots).decode(work, decoded))
            return false;
    }
    if (static_cast<int>(decoded.size()) < tag.k_data_radio)
        return false;
    stuffed_radio.assign(decoded.begin(), decoded.begin() + tag.k_data_radio);
    return true;
}

inline bool fx25_decode_codeblock(const std::vector<uint8_t>& radio_block,
                           const Fx25TagInfo& tag,
                           int interleaver_depth,
                           std::vector<uint8_t>& ax25_unstuffed)
{
    std::vector<uint8_t> stuffed;
    if (!fx25_correct_codeblock(radio_block, tag, interleaver_depth, stuffed))
        return false;
    if (!hdlc_extract_ax25(stuffed, ax25_unstuffed))
        return false;
    return ax25_check_fcs(ax25_unstuffed);
}

inline void il2p_scramble_block(const uint8_t* in, uint8_t* out, int len)
{
    int state = 0x00f;
    std::memset(out, 0, static_cast<size_t>(len));
    int skipping = 1;
    int ob = 0;
    int om = 0x80;
    for (int ib = 0; ib < len; ++ib) {
        for (int im = 0x80; im != 0; im >>= 1) {
            int s = 0;
            scramble_bit_tx((in[ib] & im) != 0, &state, &s);
            if (ib == 0 && im == 0x04)
                skipping = 0;
            if (!skipping) {
                if (s)
                    out[ob] = static_cast<uint8_t>(out[ob] | om);
                om >>= 1;
                if (om == 0) {
                    om = 0x80;
                    ob++;
                }
            }
        }
    }
    int x = state;
    for (int n = 0; n < 5; ++n) {
        int s = 0;
        scramble_bit_tx(0, &x, &s);
        if (s)
            out[ob] = static_cast<uint8_t>(out[ob] | om);
        om >>= 1;
        if (om == 0) {
            om = 0x80;
            ob++;
        }
    }
}

inline void il2p_descramble_block(const uint8_t* in, uint8_t* out, int len)
{
    int state = 0x1f0;
    std::memset(out, 0, static_cast<size_t>(len));
    for (int b = 0; b < len; ++b) {
        for (int m = 0x80; m != 0; m >>= 1) {
            int d = descramble_bit_rx((in[b] & m) != 0, &state);
            if (d)
                out[b] = static_cast<uint8_t>(out[b] | m);
        }
    }
}

inline std::vector<uint8_t> il2p_encode_payload_frame(const std::string& dest_call,
                                               const std::string& dest_ssid,
                                               const std::string& src_call,
                                               const std::string& src_ssid,
                                               const std::vector<uint8_t>& payload,
                                               bool max_fec)
{
    if (payload.size() > 1023)
        return {};
    uint8_t hdr[13];
    encode_il2p_type1_header(dest_call, dest_ssid, src_call, src_ssid,
                             static_cast<int>(payload.size()), max_fec, hdr);
    uint8_t scram_hdr[13];
    il2p_scramble_block(hdr, scram_hdr, 13);
    std::vector<uint8_t> hdr_parity;
    std::vector<uint8_t> hdr_data(scram_hdr, scram_hdr + 13);
    if (!rs_encode_short(hdr_data, 2, hdr_parity))
        return {};

    int block_count, small_sz, large_sz, large_count, small_count, parity_n;
    int enc_len = il2p_payload_layout(static_cast<int>(payload.size()), max_fec, &block_count,
                                      &small_sz, &large_sz, &large_count, &small_count, &parity_n);
    if (enc_len < 0)
        return {};

    std::vector<uint8_t> out;
    out.push_back(0x55);
    out.push_back(0xF1);
    out.push_back(0x5E);
    out.push_back(0x48);
    out.insert(out.end(), scram_hdr, scram_hdr + 13);
    out.insert(out.end(), hdr_parity.begin(), hdr_parity.end());

    const uint8_t* pin = payload.data();
    auto emit_block = [&](int sz) {
        std::vector<uint8_t> scram(static_cast<size_t>(sz));
        il2p_scramble_block(pin, scram.data(), sz);
        pin += sz;
        std::vector<uint8_t> par;
        if (!rs_encode_short(scram, parity_n, par))
            return false;
        out.insert(out.end(), scram.begin(), scram.end());
        out.insert(out.end(), par.begin(), par.end());
        return true;
    };
    for (int b = 0; b < large_count; ++b) {
        if (!emit_block(large_sz))
            return {};
    }
    for (int b = 0; b < small_count; ++b) {
        if (!emit_block(small_sz))
            return {};
    }
    return out;
}

inline bool il2p_decode_payload_frame(const std::vector<uint8_t>& bytes_after_sync,
                               std::vector<uint8_t>& payload)
{
    payload.clear();
    if (bytes_after_sync.size() < 15)
        return false;
    std::vector<uint8_t> hdr_block(bytes_after_sync.begin(), bytes_after_sync.begin() + 15);
    if (!rs_decode_short(hdr_block, 13, 2))
        return false;
    uint8_t hdr[13];
    il2p_descramble_block(hdr_block.data(), hdr, 13);
    if (get_field(hdr, 7, 1, 1) != 1)
        return false;
    int payload_len = get_field(hdr, 7, 11, 10);
    bool max_fec = get_field(hdr, 7, 0, 1) != 0;
    int block_count, small_sz, large_sz, large_count, small_count, parity_n;
    int enc_len = il2p_payload_layout(payload_len, max_fec, &block_count, &small_sz, &large_sz,
                                      &large_count, &small_count, &parity_n);
    if (enc_len < 0)
        return false;
    if (bytes_after_sync.size() < static_cast<size_t>(15 + enc_len))
        return false;
    size_t off = 15;
    payload.reserve(static_cast<size_t>(payload_len));
    auto decode_block = [&](int sz) {
        std::vector<uint8_t> blk(bytes_after_sync.begin() + static_cast<std::ptrdiff_t>(off),
                                 bytes_after_sync.begin() + static_cast<std::ptrdiff_t>(off + sz + parity_n));
        off += static_cast<size_t>(sz + parity_n);
        if (!rs_decode_short(blk, sz, parity_n))
            return false;
        std::vector<uint8_t> plain(static_cast<size_t>(sz));
        il2p_descramble_block(blk.data(), plain.data(), sz);
        payload.insert(payload.end(), plain.begin(), plain.end());
        return true;
    };
    for (int b = 0; b < large_count; ++b) {
        if (!decode_block(large_sz))
            return false;
    }
    for (int b = 0; b < small_count; ++b) {
        if (!decode_block(small_sz))
            return false;
    }
    return static_cast<int>(payload.size()) == payload_len;
}


[[nodiscard]] inline std::optional<std::vector<std::uint8_t>> encodeFx25Bytes(const std::vector<std::uint8_t>& inner_ax25_octets,
                                                                            std::uint8_t fec_type,
                                                                            std::uint8_t interleaver_depth,
                                                                            bool /*add_checksum*/) noexcept {
    if (inner_ax25_octets.empty()) {
        return std::nullopt;
    }
    std::vector<std::uint8_t> ax25 = inner_ax25_octets;
    if (!ax25.empty() && ax25.front() == 0x7EU) {
        // Already HDLC framed; strip flags and unstuff so encode path is uniform.
        std::vector<std::uint8_t> unstuffed;
        if (!hdlc_extract_ax25(ax25, unstuffed)) {
            return std::nullopt;
        }
        ax25 = std::move(unstuffed);
    }
    auto radio = fx25_encode_ax25(ax25, static_cast<int>(fec_type), static_cast<int>(interleaver_depth == 0 ? 1 : interleaver_depth));
    if (radio.empty()) {
        return std::nullopt;
    }
    return radio;
}

[[nodiscard]] inline std::optional<std::vector<std::uint8_t>> decodeFx25Bytes(const std::vector<std::uint8_t>& frame,
                                                                              bool /*had_checksum*/,
                                                                              int interleaver_depth = 1) noexcept {
    if (frame.size() < 16UZ) {
        return std::nullopt;
    }
    std::vector<std::uint8_t> stuffed_all;
    std::size_t off = 0;
    while (off + 8UZ <= frame.size()) {
        std::uint64_t tagv = 0;
        for (int k = 0; k < 8; ++k) {
            tagv |= static_cast<std::uint64_t>(frame[off + static_cast<std::size_t>(k)]) << (8 * k);
        }
        const int tag_id = fx25_find_tag(tagv);
        if (tag_id < 0) {
            return std::nullopt;
        }
        int count = 0;
        const Fx25TagInfo* tags = fx25_tag_table(&count);
        const Fx25TagInfo& tag = tags[tag_id];
        off += 8UZ;
        if (off + static_cast<std::size_t>(tag.n_block_radio) > frame.size()) {
            return std::nullopt;
        }
        std::vector<std::uint8_t> radio(frame.begin() + static_cast<std::ptrdiff_t>(off),
                                        frame.begin() + static_cast<std::ptrdiff_t>(off + static_cast<std::size_t>(tag.n_block_radio)));
        off += static_cast<std::size_t>(tag.n_block_radio);
        std::vector<std::uint8_t> stuffed;
        if (!fx25_correct_codeblock(radio, tag, interleaver_depth <= 0 ? 1 : interleaver_depth, stuffed)) {
            return std::nullopt;
        }
        stuffed_all.insert(stuffed_all.end(), stuffed.begin(), stuffed.end());
        std::vector<std::uint8_t> ax25;
        if (hdlc_extract_ax25(stuffed_all, ax25) && ax25_check_fcs(ax25)) {
            return ax25;
        }
    }
    return std::nullopt;
}

[[nodiscard]] inline std::optional<std::vector<std::uint8_t>>
encodeIl2pBytes(const std::vector<std::uint8_t>& payload,
                const std::string& dst_call,
                const std::string& dst_ssid,
                const std::string& src_call,
                const std::string& src_ssid,
                std::uint8_t fec_type,
                bool /*add_checksum*/) noexcept {
    const bool max_fec = fec_type != il2p_fec_rs255_223;
    auto frame = il2p_encode_payload_frame(dst_call, dst_ssid, src_call, src_ssid, payload, max_fec);
    if (frame.empty()) {
        return std::nullopt;
    }
    return frame;
}

[[nodiscard]] inline std::optional<std::vector<std::uint8_t>> decodeIl2pBytes(const std::vector<std::uint8_t>& frame,
                                                                              bool /*had_checksum*/) noexcept {
    if (frame.size() < 19UZ) {
        return std::nullopt;
    }
    std::size_t sync = 0;
    bool found = false;
    for (std::size_t i = 0; i + 3UZ <= frame.size(); ++i) {
        if (frame[i] == 0xF1U && frame[i + 1] == 0x5EU && frame[i + 2] == 0x48U) {
            sync = i + 3UZ;
            found = true;
            break;
        }
    }
    if (!found) {
        return std::nullopt;
    }
    std::vector<std::uint8_t> after(frame.begin() + static_cast<std::ptrdiff_t>(sync), frame.end());
    std::vector<std::uint8_t> payload;
    if (!il2p_decode_payload_frame(after, payload)) {
        return std::nullopt;
    }
    return payload;
}

} // namespace gnuradio4::packet_protocols::detail

#endif
