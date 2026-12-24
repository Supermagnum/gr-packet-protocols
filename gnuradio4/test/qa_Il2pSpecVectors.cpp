// SPDX-License-Identifier: GPL-3.0-or-later
#include <boost/ut.hpp>

#include <gnuradio-4.0/packet_protocols/detail/FxIl2pCodec.hpp>

#include <cstdint>
#include <vector>

using namespace boost::ut;

static suite Il2pSpecVectors = [] {
    "IL2P specification example 1 parity uses first consecutive root 0"_test = [] {
        const std::vector<std::uint8_t> scram{0x26, 0x57, 0x4d, 0x57, 0xf1, 0x96, 0xcc,
                                              0x85, 0x42, 0xe7, 0x24, 0xf7, 0x2e};
        std::vector<std::uint8_t> parity;
        expect(gnuradio4::packet_protocols::detail::rs_encode_short(scram, 2, parity));
        expect(eq(parity.size(), 2UZ));
        expect(eq(parity[0], std::uint8_t{0x8a}));
        expect(eq(parity[1], std::uint8_t{0x97}));
        auto block = scram;
        block.insert(block.end(), parity.begin(), parity.end());
        expect(gnuradio4::packet_protocols::detail::rs_decode_short(block, 13, 2));
    };

    "IL2P specification example 2 parity uses first consecutive root 0"_test = [] {
        const std::vector<std::uint8_t> scram{0x6a, 0xea, 0x9c, 0xc2, 0x01, 0x11, 0xfc,
                                              0x14, 0x1f, 0xda, 0x6e, 0xf2, 0x53};
        std::vector<std::uint8_t> parity;
        expect(gnuradio4::packet_protocols::detail::rs_encode_short(scram, 2, parity));
        expect(eq(parity.size(), 2UZ));
        expect(eq(parity[0], std::uint8_t{0x91}));
        expect(eq(parity[1], std::uint8_t{0xbd}));
        std::uint8_t plain[13] = {0x63, 0xf1, 0x40, 0x40, 0x40, 0x00, 0x6b,
                                  0x2b, 0x54, 0x28, 0x25, 0x2a, 0x0f};
        std::uint8_t scrambled[13];
        gnuradio4::packet_protocols::detail::il2p_scramble_block(plain, scrambled, 13);
        for (int i = 0; i < 13; ++i) {
            expect(eq(scrambled[i], scram[static_cast<std::size_t>(i)]));
        }
    };
};

int main() { return boost::ut::cfg<boost::ut::override>.run(); }
