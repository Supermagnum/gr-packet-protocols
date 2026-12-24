// SPDX-License-Identifier: GPL-3.0-or-later
#include <boost/ut.hpp>

#include <gnuradio-4.0/packet_protocols/detail/FxIl2pCodec.hpp>
#include <gnuradio-4.0/packet_protocols/detail/NegotiationService.hpp>

#include <cstdint>
#include <string>
#include <unordered_map>
#include <vector>

using namespace boost::ut;

static suite PublishedCodec = [] {
    "interleaver depths 2 through 32 are reversible"_test = [] {
        std::vector<std::uint8_t> data(255);
        for (std::size_t i = 0; i < data.size(); ++i) {
            data[i] = static_cast<std::uint8_t>(i);
        }
        for (int depth = 2; depth <= 32; ++depth) {
            auto interleaved = gnuradio4::packet_protocols::detail::fx25_interleave(data, depth);
            auto restored    = gnuradio4::packet_protocols::detail::fx25_deinterleave(interleaved, depth);
            expect(eq(restored.size(), data.size()));
            expect(restored == data);
        }
    };

    "quality feedback starts negotiation and ack switches both ends"_test = [] {
        using gnuradio4::packet_protocols::detail::ModulationMode;
        std::vector<ModulationMode> modes{ModulationMode::mode_2fsk, ModulationMode::mode_qam256};
        ModulationMode a_mode = ModulationMode::mode_2fsk;
        ModulationMode b_mode = ModulationMode::mode_2fsk;
        std::unordered_map<std::string, ModulationMode> a_peers;
        std::unordered_map<std::string, ModulationMode> b_peers;
        gnuradio4::packet_protocols::detail::AdaptiveRateEngine a_eng(a_mode, true, 2.F, false);
        gnuradio4::packet_protocols::detail::AdaptiveRateEngine b_eng(b_mode, true, 2.F, false);

        auto deliver = [&](auto& self, bool to_b, std::uint8_t cmd, std::vector<std::uint8_t>&& body) -> void {
            if (to_b) {
                gnuradio4::packet_protocols::detail::dispatch_negotiation_command(
                    "B", modes, b_mode, b_peers, cmd, body.data(), body.size(),
                    [&](std::uint8_t c, std::vector<std::uint8_t>&& pb) { self(self, false, c, std::move(pb)); },
                    &b_eng);
            } else {
                gnuradio4::packet_protocols::detail::dispatch_negotiation_command(
                    "A", modes, a_mode, a_peers, cmd, body.data(), body.size(),
                    [&](std::uint8_t c, std::vector<std::uint8_t>&& pb) { self(self, true, c, std::move(pb)); },
                    &a_eng);
            }
        };

        for (int i = 0; i < 8; ++i) {
            auto fb = gnuradio4::packet_protocols::detail::encode_quality_feedback("B", 40.F, 0.00001F, 0.99F);
            deliver(deliver, false, gnuradio4::packet_protocols::detail::kiss_cmd_qual_fb, std::vector<std::uint8_t>(fb));
        }
        expect(a_mode == ModulationMode::mode_qam256);
        expect(b_mode == ModulationMode::mode_qam256);
    };

    "quality feedback clamps to the supported mode list"_test = [] {
        using gnuradio4::packet_protocols::detail::ModulationMode;
        std::vector<ModulationMode> modes{ModulationMode::mode_2fsk,
                                          ModulationMode::mode_4fsk,
                                          ModulationMode::mode_8fsk,
                                          ModulationMode::mode_16fsk,
                                          ModulationMode::mode_bpsk,
                                          ModulationMode::mode_qpsk,
                                          ModulationMode::mode_8psk,
                                          ModulationMode::mode_qam16,
                                          ModulationMode::mode_qam64_6250};
        ModulationMode a_mode = ModulationMode::mode_2fsk;
        ModulationMode b_mode = ModulationMode::mode_2fsk;
        std::unordered_map<std::string, ModulationMode> a_peers;
        std::unordered_map<std::string, ModulationMode> b_peers;
        gnuradio4::packet_protocols::detail::AdaptiveRateEngine a_eng(a_mode, true, 2.F, false);
        gnuradio4::packet_protocols::detail::AdaptiveRateEngine b_eng(b_mode, true, 2.F, false);

        auto deliver = [&](auto& self, bool to_b, std::uint8_t cmd, std::vector<std::uint8_t>&& body) -> void {
            if (to_b) {
                gnuradio4::packet_protocols::detail::dispatch_negotiation_command(
                    "B", modes, b_mode, b_peers, cmd, body.data(), body.size(),
                    [&](std::uint8_t c, std::vector<std::uint8_t>&& pb) { self(self, false, c, std::move(pb)); },
                    &b_eng);
            } else {
                gnuradio4::packet_protocols::detail::dispatch_negotiation_command(
                    "A", modes, a_mode, a_peers, cmd, body.data(), body.size(),
                    [&](std::uint8_t c, std::vector<std::uint8_t>&& pb) { self(self, true, c, std::move(pb)); },
                    &a_eng);
            }
        };

        for (int i = 0; i < 24; ++i) {
            auto fb = gnuradio4::packet_protocols::detail::encode_quality_feedback("B", 40.F, 0.00001F, 0.99F);
            deliver(deliver, false, gnuradio4::packet_protocols::detail::kiss_cmd_qual_fb, std::vector<std::uint8_t>(fb));
        }
        expect(a_mode == ModulationMode::mode_qam64_6250);
        expect(b_mode == ModulationMode::mode_qam64_6250);
        expect(a_eng.current_mode() == ModulationMode::mode_qam64_6250);
        auto high = gnuradio4::packet_protocols::detail::encode_quality_feedback("B", 55.F, 0.0F, 0.99F);
        deliver(deliver, false, gnuradio4::packet_protocols::detail::kiss_cmd_qual_fb, std::vector<std::uint8_t>(high));
        expect(a_mode == ModulationMode::mode_qam64_6250);
        expect(a_eng.current_mode() == ModulationMode::mode_qam64_6250);
    };

    "corrupted negotiation frames are rejected by CRC"_test = [] {
        using gnuradio4::packet_protocols::detail::ModulationMode;
        auto frame = gnuradio4::packet_protocols::detail::encode_quality_feedback("B", 12.F, 0.001F, 0.6F);
        expect(frame.size() >= 3UZ);
        std::string rid;
        float snr = 0.F;
        float ber = 0.F;
        float quality = 0.F;
        expect(gnuradio4::packet_protocols::detail::decode_quality_feedback(
            frame.data(), frame.size(), rid, snr, ber, quality));
        frame[0] ^= 0xFF;
        expect(!gnuradio4::packet_protocols::detail::decode_quality_feedback(
            frame.data(), frame.size(), rid, snr, ber, quality));
        ModulationMode mode = ModulationMode::mode_4fsk;
        std::unordered_map<std::string, ModulationMode> peers;
        int missed = 0;
        std::vector<ModulationMode> modes{ModulationMode::mode_2fsk, ModulationMode::mode_4fsk};
        gnuradio4::packet_protocols::detail::dispatch_negotiation_command(
            "A", modes, mode, peers, gnuradio4::packet_protocols::detail::kiss_cmd_qual_fb,
            frame.data(), frame.size(),
            [](std::uint8_t, std::vector<std::uint8_t>&&) {},
            nullptr, &missed);
        expect(eq(missed, 1));
        expect(mode == ModulationMode::mode_4fsk);
    };

    "three bad control frames fall back to 2FSK"_test = [] {
        using gnuradio4::packet_protocols::detail::ModulationMode;
        ModulationMode mode = ModulationMode::mode_qpsk;
        std::unordered_map<std::string, ModulationMode> peers;
        int missed = 0;
        std::vector<ModulationMode> modes{ModulationMode::mode_2fsk, ModulationMode::mode_qpsk};
        gnuradio4::packet_protocols::detail::AdaptiveRateEngine engine(mode, true, 2.F, false);
        std::uint8_t bad[4] = {1, 2, 3, 4};
        for (int i = 0; i < 3; ++i) {
            gnuradio4::packet_protocols::detail::dispatch_negotiation_command(
                "A", modes, mode, peers, gnuradio4::packet_protocols::detail::kiss_cmd_qual_fb,
                bad, 4, [](std::uint8_t, std::vector<std::uint8_t>&&) {},
                &engine, &missed);
        }
        expect(mode == ModulationMode::mode_2fsk);
        expect(engine.current_mode() == ModulationMode::mode_2fsk);
    };

    "negotiation request carries more than eight supported modes"_test = [] {
        using gnuradio4::packet_protocols::detail::ModulationMode;
        std::vector<ModulationMode> modes;
        for (int i = 0; i < 12; ++i) {
            modes.push_back(static_cast<ModulationMode>(i));
        }
        auto frame = gnuradio4::packet_protocols::detail::encode_negotiation_request(
            "A", ModulationMode::mode_qam64_6250, modes);
        std::string rid;
        ModulationMode proposed{};
        std::vector<ModulationMode> decoded;
        expect(gnuradio4::packet_protocols::detail::decode_negotiation_request(
            frame.data(), frame.size(), rid, proposed, decoded));
        expect(eq(decoded.size(), modes.size()));
    };
};

int main() { return boost::ut::cfg<boost::ut::override>.run(); }
