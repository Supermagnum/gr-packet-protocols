#ifndef INCLUDED_PACKET_PROTOCOLS_IL2P_DECODER_IMPL_H
#define INCLUDED_PACKET_PROTOCOLS_IL2P_DECODER_IMPL_H

#include <gnuradio/packet_protocols/il2p_decoder.h>
#include <cstdint>
#include <deque>
#include <vector>

namespace gr {
namespace packet_protocols {

class il2p_decoder_impl : public il2p_decoder
{
private:
    uint32_t d_shift{ 0 };
    int d_bits{ 0 };
    bool d_collecting{ false };
    uint8_t d_byte{ 0 };
    int d_byte_bits{ 0 };
    std::vector<uint8_t> d_frame;
    int d_need{ 0 };
    std::deque<uint8_t> d_out_queue;

    void process_bit(bool bit);
    void try_finish();

public:
    il2p_decoder_impl();
    ~il2p_decoder_impl() override = default;
    void forecast(int noutput_items, gr_vector_int& ninput_items_required) override;
    int general_work(int noutput_items,
                     gr_vector_int& ninput_items,
                     gr_vector_const_void_star& input_items,
                     gr_vector_void_star& output_items) override;
};

} // namespace packet_protocols
} // namespace gr

#endif
