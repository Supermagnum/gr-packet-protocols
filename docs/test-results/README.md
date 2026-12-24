# Test results

This directory holds the published graphs and the latest verification results for branch **`main`** (GNU Radio 3.x out-of-tree module). The GNU Radio 4 port lives on branch **`gnuradio4`** and is not mixed into this tree.

Last recorded verification: **2026-12-24**.

Earlier figures in this directory, README Status, and RESULTS.md were invalid and are replaced here.

## Graphs

Frame error rate versus SNR from the 1000-frame fixed-mode IQ link-budget simulation after the negotiation handshake fix:

![Frame error rate versus SNR](fer_vs_snr.png)

Adaptation SNR, mode data rate, and goodput from the 1000-frame adaptation matrix after the handshake fix. Each adaptation step was held for 1000 frames:

![Adaptation SNR, mode data rate, and goodput, 1000 frames per step](adapt_snr_mode_goodput.png)

The same plot files remain available under `simulations/link_budget/plots/`. Full numerical tables from the 1000-frame matrix are in [`simulations/link_budget/RESULTS.md`](../../simulations/link_budget/RESULTS.md).

## Automated tests (`main`)

Host GNU Radio for the IQ and Python QA path was **3.11.0.0git-1032-gab049f6e**. The interpreter was **`/usr/bin/python3`** (3.12). **`reedsolo`** was not installed.

Reproduce after configure and build:

```bash
cmake -S . -B build
cmake --build build -j
cd build
export PYTHONPATH="$(pwd)/test_modules${PYTHONPATH:+:$PYTHONPATH}"
export LD_LIBRARY_PATH="$(pwd)/lib${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"
ctest --output-on-failure
```

| Item | Result |
|------|--------|
| `ctest` | 16 passed, 0 failed, 0 skipped |
| `qa_packet_iq_chain.py -v` | 6 passed, 0 failed, 0 skipped |
| `qa_modulation_negotiation.py -v` | 11 passed, 0 failed, 0 skipped |
| `qa_rs_fec_codec.py -v` | 0 passed, 0 failed, 2 skipped (`reedsolo` missing) |
| Import with the documented `PYTHONPATH` only | failed: loaded `/usr/local` `packet_protocols` and raised `undefined symbol: il2p_encoder::make` |
| Import after `qa_gr_test_env.ensure_build_packet_protocols_first()` | exit 0 |
| `security/scapy_tests/run_scapy_tests.sh` | attack vectors 68 passed; AX.25 parser 80 passed; KISS parser 50 passed |
| `simulations/link_budget/qa_link_physics.py -v` | 11 passed, 0 failed, 0 skipped |

Registered CTest names on this tree:

1. `packet_protocols_rs_single_symbol_flip`
2. `packet_protocols_il2p_spec_vectors`
3. `qa_ax25_encoder`
4. `qa_ax25_decoder`
5. `qa_fx25_encoder`
6. `qa_fx25_decoder`
7. `qa_il2p_encoder`
8. `qa_il2p_decoder`
9. `qa_kiss_tnc`
10. `qa_link_quality_monitor`
11. `qa_adaptive_rate_control`
12. `qa_rs_fec_codec`
13. `qa_rs_cpp_golden_match`
14. `qa_packet_iq_chain`
15. `qa_modulation_negotiation`
16. `qa_adaptive_modem`

Runbooks, environment pitfalls, and earlier verification notes remain in [`test-results.md`](../../test-results.md).

## Link simulation

The 1000-frame IQ simulation finished on **`main`** after the negotiation handshake fix. [`simulations/link_budget/RESULTS.md`](../../simulations/link_budget/RESULTS.md) records 2448 fixed-mode points, 180 weather IQ points, and 32 adaptation runs. Handheld-to-station and station-to-handheld budgets were identical, so each pair was run once.

End-to-end dual-hop decode and re-encode used FX.25, a 64-byte payload, and 1000 frames on 2 m. Forward recovered 1000 / 1000 frames. Reverse recovered 1000 / 1000 frames.

Weather IQ recorded frame error rate 0.0 on clear air, fog, rain at 5 mm/h, rain at 20 mm/h, and the return to 0 mm/h. Rain at 50 mm/h recorded frame error rate greater than 0 on 17 of 30 points.

Both ends agreed on all 32 adaptation runs. Adaptation pass criteria in RESULTS.md require both ends to agree, the mode data rate to rise on the way up and fall on the way down, and no repeated mode cycling at steady SNR. Of those 32 runs, 5 passed and 27 failed that check. Steady SNR cycling was 0 on every run.

### 3 cm link loss

The recorded fog budgets are BB-3cm-AB SNR 40.73 dB with path loss 153.97 dB, and BB-3cm-BA SNR 40.56 dB with path loss 154.14 dB. Free-space loss on those 100 km paths is 152.61 dB and 152.78 dB. The extra loss is P.526 diffraction plus P.676 gas plus P.840 fog. P.530 multipath fade depth of about 23 dB is required margin and is not subtracted from median SNR.

At rain 50 mm/h, P.838-3 rain attenuation raised BB-3cm-AB path loss by 33.27 dB to 187.24 dB and lowered SNR to 7.46 dB. BB-3cm-BA path loss rose by 34.71 dB to 188.85 dB and SNR fell to 5.85 dB. After rain returned to 0 mm/h, both directions returned to the fog budgets.

The 3 cm weather adaptation runs used those stepped budgets with 1000 frames per step. Both ends agreed. On the 50 mm/h step both ends stayed on QAM16, with frame error rate 0.947 on BB-3cm-AB and 1.000 on BB-3cm-BA. After rain cleared both ends moved to BPSK_12500.

Items listed as not run:

- P.1853 rain-fade time series; the 3 cm rain event used stepped rain rates 0, 5, 20, 50 and 0 mm/h.
