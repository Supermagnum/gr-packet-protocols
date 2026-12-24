// SPDX-License-Identifier: GPL-3.0-or-later
/*
 * Check IL2P Reed-Solomon parity against the published IL2P specification
 * examples cited by Dire Wolf il2p_test.c. IL2P uses first consecutive root 0.
 * FX.25 keeps first consecutive root 1 and is not covered by these vectors.
 */

#include <gnuradio/packet_protocols/fx25_il2p_codec.h>

#include <cstdio>
#include <cstdint>
#include <vector>

namespace {

int fail(const char* msg)
{
    std::fprintf(stderr, "%s\n", msg);
    return 1;
}

bool parity_matches(const std::vector<uint8_t>& data,
                    int nroots,
                    const uint8_t* expect,
                    const char* label)
{
    std::vector<uint8_t> parity;
    if (!gr::packet_protocols::rs_encode_short(data, nroots, parity)) {
        std::fprintf(stderr, "%s: encode failed\n", label);
        return false;
    }
    if (static_cast<int>(parity.size()) != nroots) {
        std::fprintf(stderr, "%s: parity length mismatch\n", label);
        return false;
    }
    for (int i = 0; i < nroots; ++i) {
        if (parity[static_cast<size_t>(i)] != expect[i]) {
            std::fprintf(stderr,
                         "%s: parity[%d]=0x%02x expected 0x%02x\n",
                         label,
                         i,
                         parity[static_cast<size_t>(i)],
                         expect[i]);
            return false;
        }
    }
    std::vector<uint8_t> block = data;
    block.insert(block.end(), parity.begin(), parity.end());
    if (!gr::packet_protocols::rs_decode_short(block, static_cast<int>(data.size()), nroots)) {
        std::fprintf(stderr, "%s: decode of clean block failed\n", label);
        return false;
    }
    return true;
}

} // namespace

int main()
{
    // IL2P specification example 1 after scrambling: parity 8a 97.
    const uint8_t scram1[] = {0x26, 0x57, 0x4d, 0x57, 0xf1, 0x96, 0xcc,
                              0x85, 0x42, 0xe7, 0x24, 0xf7, 0x2e};
    const uint8_t parity1[] = {0x8a, 0x97};
    if (!parity_matches(std::vector<uint8_t>(scram1, scram1 + 13), 2, parity1, "example1"))
        return 1;

    // IL2P specification example 2 after scrambling: parity 91 bd.
    const uint8_t scram2[] = {0x6a, 0xea, 0x9c, 0xc2, 0x01, 0x11, 0xfc,
                              0x14, 0x1f, 0xda, 0x6e, 0xf2, 0x53};
    const uint8_t parity2[] = {0x91, 0xbd};
    if (!parity_matches(std::vector<uint8_t>(scram2, scram2 + 13), 2, parity2, "example2"))
        return 1;

    uint8_t plain2[] = {0x63, 0xf1, 0x40, 0x40, 0x40, 0x00, 0x6b,
                        0x2b, 0x54, 0x28, 0x25, 0x2a, 0x0f};
    uint8_t scrambled[13];
    gr::packet_protocols::il2p_scramble_block(plain2, scrambled, 13);
    for (int i = 0; i < 13; ++i) {
        if (scrambled[i] != scram2[i])
            return fail("example2 scramble does not match the IL2P specification");
    }

    // A codec that still used FX.25 FCR=1 would not produce these parity bytes.
    std::printf("IL2P specification vectors matched with first consecutive root 0\n");
    return 0;
}
