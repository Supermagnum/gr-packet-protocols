// SPDX-License-Identifier: GPL-3.0-or-later
#include <boost/ut.hpp>

#include <gnuradio-4.0/Message.hpp>
#include <gnuradio-4.0/Port.hpp>
#include <gnuradio-4.0/Sequence.hpp>
#include <gnuradio-4.0/Tensor.hpp>
#include <gnuradio-4.0/packet_protocols/AdaptiveRateControl.hpp>

#include <algorithm>
#include <string_view>
#include <vector>

using namespace boost::ut;

namespace {

void push_quality(gr::MsgPortOut& downstream, float snr, float ber, float q) {
    gr::property_map body;
    body[gr::convert_string_domain(std::string_view{"snr_db"})]  = gr::pmt::Value(snr);
    body[gr::convert_string_domain(std::string_view{"ber"})]    = gr::pmt::Value(ber);
    body[gr::convert_string_domain(std::string_view{"quality"})] = gr::pmt::Value(q);
    gr::Message message;
    message.cmd  = gr::message::Command::Notify;
    message.data = std::move(body);
    auto span    = downstream.streamWriter().template reserve<gr::SpanReleasePolicy::ProcessAll>(1UZ);
    span[0]      = std::move(message);
    span.publish(1UZ);
}

const gr::Tensor<std::uint8_t>* tensor_mode(const gr::property_map& body, std::string_view key) {
    const gr::pmt::Value& v = body.at(gr::convert_string_domain(key));
    return v.get_if<gr::Tensor<std::uint8_t>>();
}

} // namespace

static suite AdaptiveRateSuite = [] {
    "quality slump drops high-order modulation"_test = [] {
        gnuradio4::packet_protocols::AdaptiveRateControl block(
            gr::property_map{{std::pmr::string("adaptation_seed_mode"),
                              gr::pmt::Value(static_cast<std::uint8_t>(7))}});
        block.init(std::make_shared<gr::Sequence>());
        block.start();

        gr::MsgPortOut upstream;
        gr::MsgPortIn  mode_reader;
        expect(upstream.connect(block.quality_metric_in).has_value());
        expect(block.mode_change_out.connect(mode_reader).has_value());

        push_quality(upstream, 3.F, 5e-3F, 0.05F);
        block.processScheduledMessages();

        expect(eq(mode_reader.streamReader().available(), 1UZ));
        auto r = mode_reader.streamReader().template get<gr::SpanReleasePolicy::ProcessAll>(1UZ);
        expect(static_cast<bool>(r[0].data.has_value()));
        const gr::property_map& body = r[0].data.value();
        const auto*             prev_t = tensor_mode(body, std::string_view{"previous_modulation_mode"});
        const auto*             cur_t  = tensor_mode(body, std::string_view{"current_modulation_mode"});
        expect(prev_t != nullptr && cur_t != nullptr);
        expect(eq(prev_t->front(), std::uint8_t{7}));
        expect(eq(cur_t->front(), std::uint8_t{0}));
        expect(r.consume(r.size()));
    };

    "recommend_mode above QAM256 ceiling stays at highest mode"_test = [] {
        gnuradio4::packet_protocols::detail::AdaptiveRateEngine engine(
            gnuradio4::packet_protocols::detail::ModulationMode::mode_2fsk, true, 2.F, false);
        using M = gnuradio4::packet_protocols::detail::ModulationMode;
        expect(engine.recommend_mode(40.F, 0.00001F) == M::mode_qam256);
        expect(engine.recommend_mode(40.1F, 0.00001F) == M::mode_qam256);
        expect(engine.recommend_mode(45.F, 0.00001F) == M::mode_qam256);
    };

    "recommend_mode_among stays inside the allowed list"_test = [] {
        gnuradio4::packet_protocols::detail::AdaptiveRateEngine engine(
            gnuradio4::packet_protocols::detail::ModulationMode::mode_2fsk, true, 2.F, false);
        using M = gnuradio4::packet_protocols::detail::ModulationMode;
        std::vector<M> allowed{M::mode_2fsk, M::mode_4fsk, M::mode_qpsk, M::mode_qam16, M::mode_qam64_6250};
        expect(engine.recommend_mode(40.F, 0.00001F) == M::mode_qam256);
        expect(engine.recommend_mode_among(40.F, 0.00001F, allowed) == M::mode_qam64_6250);
    };

    "update_quality stays inside the supported 2 m mode list"_test = [] {
        using M = gnuradio4::packet_protocols::detail::ModulationMode;
        gnuradio4::packet_protocols::detail::AdaptiveRateEngine engine(M::mode_2fsk, true, 1.F, false);
        std::vector<M> allowed{M::mode_2fsk, M::mode_4fsk, M::mode_8fsk, M::mode_16fsk,
                               M::mode_bpsk, M::mode_qpsk, M::mode_8psk, M::mode_qam16,
                               M::mode_qam64_6250};
        engine.set_supported_modes(allowed);
        expect(engine.recommend_mode(40.F, 0.00001F) == M::mode_qam64_6250);
        for (int i = 0; i < 24; ++i) {
            engine.update_quality(40.F, 0.00001F, 0.99F);
        }
        expect(engine.current_mode() != M::mode_qam256);
        expect(std::find(allowed.begin(), allowed.end(), engine.current_mode()) != allowed.end());
        expect(engine.recommended_mode() == M::mode_qam64_6250);
    };

    "receiver quality update does not switch when local switching is disabled"_test = [] {
        using M = gnuradio4::packet_protocols::detail::ModulationMode;
        gnuradio4::packet_protocols::detail::AdaptiveRateEngine engine(M::mode_2fsk, true, 2.F, false);
        engine.set_local_switching_enabled(false);
        engine.update_quality(40.F, 0.00001F, 0.99F);
        expect(engine.current_mode() == M::mode_2fsk);
        expect(engine.recommended_mode() != M::mode_2fsk);
    };

    "fading uses averaged SNR and does not jump from QAM16 straight to 2FSK"_test = [] {
        using M = gnuradio4::packet_protocols::detail::ModulationMode;
        gnuradio4::packet_protocols::detail::AdaptiveRateEngine engine(M::mode_qam16, true, 1.F, false);
        std::vector<M> allowed{M::mode_2fsk, M::mode_4fsk, M::mode_8fsk, M::mode_16fsk,
                               M::mode_bpsk, M::mode_qpsk, M::mode_8psk, M::mode_qam16,
                               M::mode_qam64_6250};
        engine.set_supported_modes(allowed);
        for (int i = 0; i < 8; ++i) {
            engine.update_quality(22.F, 0.0001F, 0.9F);
        }
        engine.set_modulation_mode(M::mode_qam16);
        const int before = engine.get_data_rate();
        engine.update_quality(12.F, 0.002F, 0.5F);
        expect(engine.current_mode() != M::mode_2fsk);
        expect(engine.get_data_rate() <= before);
    };
};

int main() { return boost::ut::cfg<boost::ut::override>.run(); }
