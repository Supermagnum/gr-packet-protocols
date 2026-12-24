// SPDX-License-Identifier: GPL-3.0-or-later
#ifndef GNURADIO4_PACKET_PROTOCOLS_DETAIL_NEGOTIATION_SERVICE_HPP
#define GNURADIO4_PACKET_PROTOCOLS_DETAIL_NEGOTIATION_SERVICE_HPP

#include <gnuradio-4.0/packet_protocols/detail/AdaptiveRateEngine.hpp>
#include <gnuradio-4.0/packet_protocols/detail/ModulationMode.hpp>
#include <gnuradio-4.0/packet_protocols/detail/NegotiationFrame.hpp>
#include <gnuradio-4.0/packet_protocols/detail/ProtocolConstants.hpp>

#include <algorithm>
#include <cstddef>
#include <cstdint>
#include <functional>
#include <string>
#include <unordered_map>
#include <utility>
#include <vector>

namespace gnuradio4::packet_protocols::detail {

using NegotiationEmit = std::function<void(std::uint8_t command, std::vector<std::uint8_t>&& frame_body)>;

struct NegotiationSession {
    ModulationMode                                   negotiated_mode{ModulationMode::mode_4fsk};
    ModulationMode                                   pending_mode{ModulationMode::mode_4fsk};
    std::unordered_map<std::string, ModulationMode> peers{};
    std::string                                      remote_id{};
    bool                                             negotiating{false};
    bool                                             awaiting_resp{false};
    bool                                             awaiting_ack{false};
    bool                                             awaiting_confirm{false};
    bool                                             falling_back{false};
    int                                              missed_control_frames{0};
    int                                              fallback_limit{3};
};

inline ModulationMode next_supported_mode_up(ModulationMode current,
                                             ModulationMode ceiling,
                                             const std::vector<ModulationMode>& supported,
                                             AdaptiveRateEngine* engine) {
    const int current_rate = engine != nullptr ? engine->data_rate_for(current) : 1200;
    const int ceiling_rate = engine != nullptr ? engine->data_rate_for(ceiling) : current_rate;
    ModulationMode next    = current;
    int            next_rate = current_rate;
    bool           found     = false;
    for (auto mode : supported) {
        const int rate = engine != nullptr ? engine->data_rate_for(mode) : 1200;
        if (rate > current_rate && rate <= ceiling_rate && (!found || rate < next_rate)) {
            next      = mode;
            next_rate = rate;
            found     = true;
        }
    }
    return found ? next : current;
}

inline void abort_negotiation(NegotiationSession& session) {
    session.negotiating      = false;
    session.awaiting_resp    = false;
    session.awaiting_ack     = false;
    session.awaiting_confirm = false;
    session.pending_mode     = session.negotiated_mode;
}

inline void apply_negotiated_mode(NegotiationSession& session,
                                  ModulationMode mode,
                                  AdaptiveRateEngine* engine) {
    session.negotiated_mode = mode;
    session.pending_mode    = mode;
    if (engine != nullptr) {
        engine->set_modulation_mode(mode);
    }
}

inline void complete_handshake(NegotiationSession& session,
                               ModulationMode mode,
                               AdaptiveRateEngine* engine) {
    apply_negotiated_mode(session, mode, engine);
    abort_negotiation(session);
}

inline void fallback_to_2fsk(const std::string& station_identifier,
                             NegotiationSession& session,
                             const NegotiationEmit& emit,
                             AdaptiveRateEngine* engine) {
    if (session.falling_back) {
        apply_negotiated_mode(session, ModulationMode::mode_2fsk, engine);
        abort_negotiation(session);
        return;
    }
    session.falling_back = true;
    auto notice          = encode_mode_change(station_identifier, ModulationMode::mode_2fsk);
    if (session.negotiated_mode != ModulationMode::mode_2fsk) {
        emit(kiss_cmd_mode_ch, std::vector<std::uint8_t>(notice));
        apply_negotiated_mode(session, ModulationMode::mode_2fsk, engine);
    }
    emit(kiss_cmd_mode_ch, std::move(notice));
    apply_negotiated_mode(session, ModulationMode::mode_2fsk, engine);
    abort_negotiation(session);
    session.falling_back = false;
}

inline void note_good_control_frame(NegotiationSession& session) { session.missed_control_frames = 0; }

inline void note_missed_control_frame(const std::string& station_identifier,
                                      NegotiationSession& session,
                                      const NegotiationEmit& emit,
                                      AdaptiveRateEngine* engine) {
    session.missed_control_frames += 1;
    if (session.missed_control_frames >= session.fallback_limit) {
        fallback_to_2fsk(station_identifier, session, emit, engine);
    }
}

inline void retry_pending_handshake(const std::string& station_identifier,
                                    const std::vector<ModulationMode>& supported_modes,
                                    NegotiationSession& session,
                                    const NegotiationEmit& emit) {
    if (!session.negotiating) {
        return;
    }
    if (session.awaiting_resp) {
        emit(kiss_cmd_neg_req,
             encode_negotiation_request(station_identifier, session.pending_mode, supported_modes));
    } else if (session.awaiting_ack) {
        emit(kiss_cmd_neg_resp, encode_negotiation_response(station_identifier, true, session.pending_mode));
    } else if (session.awaiting_confirm) {
        emit(kiss_cmd_neg_ack, encode_mode_change(station_identifier, session.pending_mode));
    }
}

inline void start_negotiation(const std::string& station_identifier,
                              const std::vector<ModulationMode>& supported_modes,
                              NegotiationSession& session,
                              ModulationMode proposed,
                              const NegotiationEmit& emit) {
    session.pending_mode     = proposed;
    session.negotiating      = true;
    session.awaiting_resp    = true;
    session.awaiting_ack     = false;
    session.awaiting_confirm = false;
    emit(kiss_cmd_neg_req, encode_negotiation_request(station_identifier, proposed, supported_modes));
}

inline void dispatch_negotiation_command(const std::string&                 station_identifier,
                                         const std::vector<ModulationMode>& supported_modes,
                                         NegotiationSession&                session,
                                         std::uint8_t                       kiss_cmd,
                                         const std::uint8_t*                payload_bytes,
                                         std::size_t                        payload_length,
                                         const NegotiationEmit&             emit,
                                         AdaptiveRateEngine*                engine = nullptr) {
    if (engine != nullptr) {
        engine->set_supported_modes(supported_modes);
        engine->set_local_switching_enabled(false);
    }

    switch (kiss_cmd) {
    case kiss_cmd_neg_req: {
        std::string rid;
        ModulationMode proposed{};
        std::vector<ModulationMode> remote_supported{};
        if (!decode_negotiation_request(payload_bytes, payload_length, rid, proposed, remote_supported)) {
            note_missed_control_frame(station_identifier, session, emit, engine);
            return;
        }
        note_good_control_frame(session);
        bool ok             = std::find(supported_modes.begin(), supported_modes.end(), proposed) != supported_modes.end();
        ModulationMode pick = session.negotiated_mode;
        if (ok) {
            pick = proposed;
        } else {
            for (auto mode : remote_supported) {
                if (std::find(supported_modes.begin(), supported_modes.end(), mode) != supported_modes.end()) {
                    pick = mode;
                    ok   = true;
                    break;
                }
            }
        }
        if (ok) {
            session.peers[rid]          = pick;
            session.remote_id           = rid;
            session.pending_mode        = pick;
            session.negotiating         = true;
            session.awaiting_resp       = false;
            session.awaiting_ack        = true;
            session.awaiting_confirm    = false;
            emit(kiss_cmd_neg_resp, encode_negotiation_response(station_identifier, true, pick));
        } else {
            emit(kiss_cmd_neg_resp, encode_negotiation_response(station_identifier, false, session.negotiated_mode));
        }
        return;
    }
    case kiss_cmd_neg_resp: {
        std::string rid;
        bool        accepted{};
        ModulationMode mode{};
        if (!decode_negotiation_response(payload_bytes, payload_length, rid, accepted, mode)) {
            note_missed_control_frame(station_identifier, session, emit, engine);
            return;
        }
        note_good_control_frame(session);
        if (!accepted) {
            abort_negotiation(session);
            return;
        }
        session.peers[rid]          = mode;
        session.remote_id           = rid;
        session.pending_mode        = mode;
        session.negotiating         = true;
        session.awaiting_resp       = false;
        session.awaiting_ack        = false;
        session.awaiting_confirm    = true;
        emit(kiss_cmd_neg_ack, encode_mode_change(station_identifier, mode));
        return;
    }
    case kiss_cmd_neg_ack: {
        std::string rid;
        ModulationMode nm{};
        if (!decode_mode_change(payload_bytes, payload_length, rid, nm)) {
            note_missed_control_frame(station_identifier, session, emit, engine);
            return;
        }
        note_good_control_frame(session);
        session.peers[rid] = nm;
        if (session.awaiting_ack) {
            session.pending_mode = nm;
            emit(kiss_cmd_neg_ack, encode_mode_change(station_identifier, session.pending_mode));
            complete_handshake(session, session.pending_mode, engine);
        } else if (session.awaiting_confirm) {
            complete_handshake(session, session.pending_mode, engine);
        }
        return;
    }
    case kiss_cmd_mode_ch: {
        std::string rid;
        ModulationMode nm{};
        if (!decode_mode_change(payload_bytes, payload_length, rid, nm)) {
            note_missed_control_frame(station_identifier, session, emit, engine);
            return;
        }
        note_good_control_frame(session);
        session.peers[rid] = nm;
        if (nm == ModulationMode::mode_2fsk) {
            if (session.negotiated_mode == ModulationMode::mode_2fsk) {
                abort_negotiation(session);
            } else {
                fallback_to_2fsk(station_identifier, session, emit, engine);
            }
        }
        return;
    }
    case kiss_cmd_qual_fb: {
        std::string rid;
        float snr_db  = 0.F;
        float ber     = 0.F;
        float quality = 0.F;
        if (!decode_quality_feedback(payload_bytes, payload_length, rid, snr_db, ber, quality)) {
            note_missed_control_frame(station_identifier, session, emit, engine);
            return;
        }
        note_good_control_frame(session);
        session.remote_id = rid;
        ModulationMode recommended = session.negotiated_mode;
        if (engine != nullptr) {
            engine->update_quality(snr_db, ber, quality);
            recommended = engine->recommended_mode();
            engine->set_modulation_mode(session.negotiated_mode);
        } else {
            AdaptiveRateEngine local(session.negotiated_mode, true, 2.F, false);
            local.set_supported_modes(supported_modes);
            recommended = local.recommend_mode_among(snr_db, ber, supported_modes);
        }
        ModulationMode proposed = recommended;
        if (engine != nullptr && engine->data_rate_for(recommended) > engine->data_rate_for(session.negotiated_mode)) {
            proposed = next_supported_mode_up(session.negotiated_mode, recommended, supported_modes, engine);
        }
        if (session.negotiating) {
            retry_pending_handshake(station_identifier, supported_modes, session, emit);
        } else if (proposed != session.negotiated_mode) {
            start_negotiation(station_identifier, supported_modes, session, proposed, emit);
        }
        return;
    }
    default:
        return;
    }
}

} // namespace gnuradio4::packet_protocols::detail

#endif
