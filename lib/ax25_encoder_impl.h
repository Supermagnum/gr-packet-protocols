#ifndef INCLUDED_PACKET_PROTOCOLS_AX25_ENCODER_IMPL_H
#define INCLUDED_PACKET_PROTOCOLS_AX25_ENCODER_IMPL_H

#include <gnuradio/packet_protocols/ax25_encoder.h>
#include <vector>

namespace gr {
namespace packet_protocols {

class ax25_encoder_impl : public ax25_encoder
{
private:
    std::string d_dest_callsign;
    std::string d_dest_ssid;
    std::string d_src_callsign;
    std::string d_src_ssid;
    std::string d_digipeaters;
    bool d_command_response;
    bool d_poll_final;
    int d_payload_length;
    std::vector<uint8_t> d_payload;
    std::vector<uint8_t> d_bit_queue;
    size_t d_bit_q_read{ 0 };

    void emit_frame();
    bool payload_ready() const;

public:
    ax25_encoder_impl(const std::string& dest_callsign,
                      const std::string& dest_ssid,
                      const std::string& src_callsign,
                      const std::string& src_ssid,
                      const std::string& digipeaters,
                      bool command_response,
                      bool poll_final,
                      int payload_length);
    ~ax25_encoder_impl() override = default;

    void set_payload_length(int payload_length) override;
    void forecast(int noutput_items, gr_vector_int& ninput_items_required) override;
    int general_work(int noutput_items,
                     gr_vector_int& ninput_items,
                     gr_vector_const_void_star& input_items,
                     gr_vector_void_star& output_items) override;
};

} // namespace packet_protocols
} // namespace gr

#endif
