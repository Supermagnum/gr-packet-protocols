/*
 * Copyright 2024 gr-packet-protocols
 *
 * This file is part of gr-packet-protocols
 */

#ifndef INCLUDED_PACKET_PROTOCOLS_ADAPTIVE_RATE_CONTROL_IMPL_H
#define INCLUDED_PACKET_PROTOCOLS_ADAPTIVE_RATE_CONTROL_IMPL_H

#include <gnuradio/packet_protocols/adaptive_rate_control.h>
#include <map>
#include <mutex>
#include <vector>

namespace gr {
namespace packet_protocols {

class adaptive_rate_control_impl : public adaptive_rate_control {
 private:
  modulation_mode_t d_current_mode;
  bool d_adaptation_enabled;
  float d_hysteresis_db;
  bool d_enable_tier4;  // Enable Tier 4 broadband modes (disabled by default)
  float d_last_snr_db;
  modulation_mode_t d_last_mode;
  bool d_local_switching_enabled;
  bool d_have_average;
  float d_avg_snr_db;
  float d_avg_ber;
  float d_avg_quality;
  int d_up_votes;
  modulation_mode_t d_recommended_mode;
  std::vector<modulation_mode_t> d_supported_modes;

  // Mode thresholds
  std::map<modulation_mode_t, rate_thresholds_t> d_mode_thresholds;

  // Data rates for each mode (bits per second)
  std::map<modulation_mode_t, int> d_mode_data_rates;

  mutable std::mutex d_mutex;

  // Initialize mode thresholds
  void initialize_thresholds();

  // Get threshold for a mode
  rate_thresholds_t get_thresholds(modulation_mode_t mode) const;

 public:
  adaptive_rate_control_impl(modulation_mode_t initial_mode, bool enable_adaptation,
                              float hysteresis_db, bool enable_tier4 = false);
  ~adaptive_rate_control_impl();

  int work(int noutput_items, gr_vector_const_void_star& input_items,
           gr_vector_void_star& output_items) override;

  modulation_mode_t get_modulation_mode() const override;
  void set_modulation_mode(modulation_mode_t mode) override;
  void set_adaptation_enabled(bool enabled) override;
  void set_tier4_enabled(bool enabled);
  void update_quality(float snr_db, float ber, float quality_score) override;
  void set_supported_modes(const std::vector<modulation_mode_t>& modes) override;
  std::vector<modulation_mode_t> get_supported_modes() const override;
  void set_local_switching_enabled(bool enabled) override;
  modulation_mode_t get_recommended_mode() const override;
  float get_averaged_snr_db() const override;
  modulation_mode_t recommend_mode(float snr_db, float ber) const override;
  modulation_mode_t recommend_mode_among(
      float snr_db, float ber, const std::vector<modulation_mode_t>& allowed) const override;
  int get_data_rate() const override;
  int get_data_rate_for_mode(modulation_mode_t mode) const override;
  int data_rate_for(modulation_mode_t mode) const;
  modulation_mode_t step_up_one(modulation_mode_t current, modulation_mode_t ceiling) const;
  std::vector<modulation_mode_t> allowed_modes_locked() const;
  
  // Check if a mode is a Tier 4 mode
  bool is_tier4_mode(modulation_mode_t mode) const;
};

} // namespace packet_protocols
} // namespace gr

#endif /* INCLUDED_PACKET_PROTOCOLS_ADAPTIVE_RATE_CONTROL_IMPL_H */

