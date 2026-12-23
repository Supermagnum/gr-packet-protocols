#ifndef INCLUDED_PACKET_PROTOCOLS_FX25_ENCODER_IMPL_H
#define INCLUDED_PACKET_PROTOCOLS_FX25_ENCODER_IMPL_H

#include <gnuradio/packet_protocols/fx25_encoder.h>
#include <string>
#include <vector>

namespace gr {
namespace packet_protocols {

class fx25_encoder_impl : public fx25_encoder
{
private:
    int d_fec_type;
    int d_interleaver_depth;
    bool d_add_checksum;
    int d_payload_length;
    std::string d_dest_callsign;
    std::string d_dest_ssid;
    std::string d_src_callsign;
    std::string d_src_ssid;
    std::vector<uint8_t> d_payload;
    std::vector<uint8_t> d_bit_queue;
    size_t d_bit_q_read{ 0 };

    void emit_frame();

public:
    fx25_encoder_impl(int fec_type,
                      int interleaver_depth,
                      bool add_checksum,
                      int payload_length,
                      const std::string& dest_callsign,
                      const std::string& dest_ssid,
                      const std::string& src_callsign,
                      const std::string& src_ssid);
    ~fx25_encoder_impl() override = default;

    void set_fec_type(int fec_type) override;
    void set_interleaver_depth(int depth) override;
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
