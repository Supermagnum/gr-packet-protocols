#ifndef INCLUDED_PACKET_PROTOCOLS_FX25_DECODER_IMPL_H
#define INCLUDED_PACKET_PROTOCOLS_FX25_DECODER_IMPL_H

#include <gnuradio/packet_protocols/fx25_decoder.h>
#include <cstdint>
#include <deque>
#include <vector>

namespace gr {
namespace packet_protocols {

class fx25_decoder_impl : public fx25_decoder
{
private:
    uint64_t d_shift{ 0 };
    int d_bits{ 0 };
    bool d_collecting{ false };
    int d_tag_id{ -1 };
    int d_need_bits{ 0 };
    uint8_t d_byte{ 0 };
    int d_byte_bits{ 0 };
    std::vector<uint8_t> d_block;
    std::vector<uint8_t> d_hdlc_acc;
    int d_interleaver_depth{ 1 };
    std::deque<uint8_t> d_out_queue;

    void process_bit(bool bit);
    void finish_block();

public:
    explicit fx25_decoder_impl(int interleaver_depth = 1);
    ~fx25_decoder_impl() override = default;
    void set_interleaver_depth(int depth);
    void forecast(int noutput_items, gr_vector_int& ninput_items_required) override;
    int general_work(int noutput_items,
                     gr_vector_int& ninput_items,
                     gr_vector_const_void_star& input_items,
                     gr_vector_void_star& output_items) override;
};

} // namespace packet_protocols
} // namespace gr

#endif
