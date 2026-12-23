#ifndef INCLUDED_PACKET_PROTOCOLS_IL2P_ENCODER_IMPL_H
#define INCLUDED_PACKET_PROTOCOLS_IL2P_ENCODER_IMPL_H

#include <gnuradio/packet_protocols/il2p_encoder.h>
#include <string>
#include <vector>

namespace gr {
namespace packet_protocols {

class il2p_encoder_impl : public il2p_encoder
{
private:
    std::string d_dest_callsign;
    std::string d_dest_ssid;
    std::string d_src_callsign;
    std::string d_src_ssid;
    int d_fec_type;
    bool d_add_checksum;
    int d_payload_length;
    std::vector<uint8_t> d_payload;
    std::vector<uint8_t> d_bit_queue;
    size_t d_bit_q_read{ 0 };

    void emit_frame();

public:
    il2p_encoder_impl(const std::string& dest_callsign,
                      const std::string& dest_ssid,
                      const std::string& src_callsign,
                      const std::string& src_ssid,
                      int fec_type,
                      bool add_checksum,
                      int payload_length);
    ~il2p_encoder_impl() override = default;

    void set_fec_type(int fec_type) override;
    void set_add_checksum(bool add_checksum) override;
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
