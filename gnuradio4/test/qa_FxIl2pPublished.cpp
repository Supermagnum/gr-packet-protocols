// SPDX-License-Identifier: GPL-3.0-or-later
#include <boost/ut.hpp>

#include <gnuradio-4.0/packet_protocols/detail/FxIl2pCodec.hpp>
#include <gnuradio-4.0/packet_protocols/detail/NegotiationService.hpp>

#include <cstdint>
#include <string>
#include <unordered_map>
#include <vector>

using namespace boost::ut;

namespace {

using gnuradio4::packet_protocols::detail::AdaptiveRateEngine;
using gnuradio4::packet_protocols::detail::ModulationMode;
using gnuradio4::packet_protocols::detail::NegotiationSession;

struct PairLink {
    std::vector<ModulationMode> modes;
    NegotiationSession a;
    NegotiationSession b;
    AdaptiveRateEngine a_eng;
    AdaptiveRateEngine b_eng;
    bool drop_ack{false};

    PairLink(std::vector<ModulationMode> supported, ModulationMode initial)
        : modes(std::move(supported)),
          a_eng(initial, true, 2.F, false),
          b_eng(initial, true, 2.F, false) {
        a.negotiated_mode = initial;
        a.pending_mode    = initial;
        b.negotiated_mode = initial;
        b.pending_mode    = initial;
    }

    void deliver(bool to_b, std::uint8_t cmd, std::vector<std::uint8_t>&& body) {
        if (drop_ack && cmd == gnuradio4::packet_protocols::detail::kiss_cmd_neg_ack) {
            auto& peer = to_b ? b : a;
            gnuradio4::packet_protocols::detail::note_missed_control_frame(
                to_b ? "B" : "A",
                peer,
                [](std::uint8_t, std::vector<std::uint8_t>&&) {},
                to_b ? &b_eng : &a_eng);
            return;
        }
        if (to_b) {
            gnuradio4::packet_protocols::detail::dispatch_negotiation_command(
                "B", modes, b, cmd, body.data(), body.size(),
                [&](std::uint8_t c, std::vector<std::uint8_t>&& pb) { deliver(false, c, std::move(pb)); },
                &b_eng);
        } else {
            gnuradio4::packet_protocols::detail::dispatch_negotiation_command(
                "A", modes, a, cmd, body.data(), body.size(),
                [&](std::uint8_t c, std::vector<std::uint8_t>&& pb) { deliver(true, c, std::move(pb)); },
                &a_eng);
        }
    }

    void feedback(float snr, float ber, float quality) {
        auto fb = gnuradio4::packet_protocols::detail::encode_quality_feedback("B", snr, ber, quality);
        deliver(false, gnuradio4::packet_protocols::detail::kiss_cmd_qual_fb, std::vector<std::uint8_t>(fb));
    }
};

} // namespace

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
        PairLink link({ModulationMode::mode_2fsk, ModulationMode::mode_qam256}, ModulationMode::mode_2fsk);
        for (int i = 0; i < 8; ++i) {
            link.feedback(40.F, 0.00001F, 0.99F);
        }
        expect(link.a.negotiated_mode == ModulationMode::mode_qam256);
        expect(link.b.negotiated_mode == ModulationMode::mode_qam256);
    };

    "quality feedback clamps to the supported mode list"_test = [] {
        PairLink link({ModulationMode::mode_2fsk,
                       ModulationMode::mode_4fsk,
                       ModulationMode::mode_8fsk,
                       ModulationMode::mode_16fsk,
                       ModulationMode::mode_bpsk,
                       ModulationMode::mode_qpsk,
                       ModulationMode::mode_8psk,
                       ModulationMode::mode_qam16,
                       ModulationMode::mode_qam64_6250},
                      ModulationMode::mode_2fsk);
        for (int i = 0; i < 24; ++i) {
            link.feedback(40.F, 0.00001F, 0.99F);
        }
        expect(link.a.negotiated_mode == ModulationMode::mode_qam64_6250);
        expect(link.b.negotiated_mode == ModulationMode::mode_qam64_6250);
        expect(link.a_eng.current_mode() == ModulationMode::mode_qam64_6250);
        link.feedback(55.F, 0.0F, 0.99F);
        expect(link.a.negotiated_mode == ModulationMode::mode_qam64_6250);
        expect(link.a_eng.current_mode() == ModulationMode::mode_qam64_6250);
    };

    "corrupted negotiation frames are rejected by CRC"_test = [] {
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
        NegotiationSession session;
        session.negotiated_mode = ModulationMode::mode_4fsk;
        session.pending_mode    = ModulationMode::mode_4fsk;
        std::vector<ModulationMode> modes{ModulationMode::mode_2fsk, ModulationMode::mode_4fsk};
        gnuradio4::packet_protocols::detail::dispatch_negotiation_command(
            "A", modes, session, gnuradio4::packet_protocols::detail::kiss_cmd_qual_fb,
            frame.data(), frame.size(),
            [](std::uint8_t, std::vector<std::uint8_t>&&) {});
        expect(eq(session.missed_control_frames, 1));
        expect(session.negotiated_mode == ModulationMode::mode_4fsk);
    };

    "three bad control frames fall back to 2FSK"_test = [] {
        NegotiationSession session;
        session.negotiated_mode = ModulationMode::mode_qpsk;
        session.pending_mode    = ModulationMode::mode_qpsk;
        std::vector<ModulationMode> modes{ModulationMode::mode_2fsk, ModulationMode::mode_qpsk};
        AdaptiveRateEngine engine(ModulationMode::mode_qpsk, true, 2.F, false);
        std::uint8_t bad[4] = {1, 2, 3, 4};
        for (int i = 0; i < 3; ++i) {
            gnuradio4::packet_protocols::detail::dispatch_negotiation_command(
                "A", modes, session, gnuradio4::packet_protocols::detail::kiss_cmd_qual_fb,
                bad, 4, [](std::uint8_t, std::vector<std::uint8_t>&&) {},
                &engine);
        }
        expect(session.negotiated_mode == ModulationMode::mode_2fsk);
        expect(engine.current_mode() == ModulationMode::mode_2fsk);
    };

    "negotiation request carries more than eight supported modes"_test = [] {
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

    "both ends agree after a successful negotiation"_test = [] {
        PairLink link({ModulationMode::mode_2fsk, ModulationMode::mode_4fsk, ModulationMode::mode_qpsk},
                      ModulationMode::mode_2fsk);
        for (int i = 0; i < 8; ++i) {
            link.feedback(18.F, 0.0001F, 0.9F);
        }
        expect(link.a.negotiated_mode == link.b.negotiated_mode);
        expect(link.a.negotiated_mode != ModulationMode::mode_2fsk);
        expect(!link.a.negotiating);
        expect(!link.b.negotiating);
    };

    "lost ack does not leave the ends on different modes"_test = [] {
        PairLink link({ModulationMode::mode_2fsk, ModulationMode::mode_4fsk, ModulationMode::mode_qpsk},
                      ModulationMode::mode_2fsk);
        link.drop_ack = true;
        link.feedback(18.F, 0.0001F, 0.9F);
        expect(link.a.negotiated_mode == link.b.negotiated_mode);
        expect(link.a.negotiated_mode == ModulationMode::mode_2fsk);
        expect(link.b.negotiated_mode == ModulationMode::mode_2fsk);
    };

    "repeated loss falls both ends back to 2FSK"_test = [] {
        PairLink link({ModulationMode::mode_2fsk, ModulationMode::mode_4fsk, ModulationMode::mode_qpsk},
                      ModulationMode::mode_2fsk);
        for (int i = 0; i < 8; ++i) {
            link.feedback(18.F, 0.0001F, 0.9F);
        }
        expect(link.a.negotiated_mode == link.b.negotiated_mode);
        expect(link.a.negotiated_mode != ModulationMode::mode_2fsk);
        std::uint8_t bad[4] = {1, 2, 3, 4};
        for (int i = 0; i < 3; ++i) {
            gnuradio4::packet_protocols::detail::dispatch_negotiation_command(
                "A", link.modes, link.a, gnuradio4::packet_protocols::detail::kiss_cmd_qual_fb,
                bad, 4,
                [&](std::uint8_t c, std::vector<std::uint8_t>&& pb) { link.deliver(true, c, std::move(pb)); },
                &link.a_eng);
        }
        expect(link.a.negotiated_mode == ModulationMode::mode_2fsk);
        expect(link.b.negotiated_mode == ModulationMode::mode_2fsk);
    };

    "after conditions recover both ends negotiate up again"_test = [] {
        PairLink link({ModulationMode::mode_2fsk, ModulationMode::mode_4fsk, ModulationMode::mode_qpsk},
                      ModulationMode::mode_2fsk);
        for (int i = 0; i < 8; ++i) {
            link.feedback(18.F, 0.0001F, 0.9F);
        }
        expect(link.a.negotiated_mode != ModulationMode::mode_2fsk);
        std::uint8_t bad[4] = {1, 2, 3, 4};
        for (int i = 0; i < 3; ++i) {
            gnuradio4::packet_protocols::detail::dispatch_negotiation_command(
                "A", link.modes, link.a, gnuradio4::packet_protocols::detail::kiss_cmd_qual_fb,
                bad, 4,
                [&](std::uint8_t c, std::vector<std::uint8_t>&& pb) { link.deliver(true, c, std::move(pb)); },
                &link.a_eng);
        }
        expect(link.a.negotiated_mode == ModulationMode::mode_2fsk);
        expect(link.b.negotiated_mode == ModulationMode::mode_2fsk);
        for (int i = 0; i < 8; ++i) {
            link.feedback(18.F, 0.0001F, 0.9F);
        }
        expect(link.a.negotiated_mode == link.b.negotiated_mode);
        expect(link.a.negotiated_mode != ModulationMode::mode_2fsk);
    };

    "measured quality does not change the receiver mode by itself"_test = [] {
        PairLink link({ModulationMode::mode_2fsk, ModulationMode::mode_qpsk}, ModulationMode::mode_2fsk);
        link.b_eng.set_local_switching_enabled(false);
        link.b_eng.update_quality(40.F, 0.00001F, 0.99F);
        expect(link.b.negotiated_mode == ModulationMode::mode_2fsk);
        expect(link.b_eng.current_mode() == ModulationMode::mode_2fsk);
        expect(link.b_eng.recommended_mode() != ModulationMode::mode_2fsk);
    };
};

int main() { return boost::ut::cfg<boost::ut::override>.run(); }
