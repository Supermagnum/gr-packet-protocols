# Test results

This directory holds the published graphs and the latest post-fix verification results for branch **`main`** (GNU Radio 3.x out-of-tree module). The GNU Radio 4 port lives on branch **`gnuradio4`** and is not mixed into this tree.

Last recorded verification: **2026-12-24**.

Earlier figures in this directory, README Status, and RESULTS.md were invalid and are replaced here.

## Graphs

Frame error rate versus SNR from the 1000-frame IQ link-budget simulation:

![Frame error rate versus SNR](fer_vs_snr.png)

Adaptation sweep (measured SNR, selected mode, and goodput):

![Adaptation SNR, mode, and goodput](adapt_snr_mode_goodput.png)

The same plot files remain available under `simulations/link_budget/plots/`. Full numerical tables are in [`simulations/link_budget/RESULTS.md`](../../simulations/link_budget/RESULTS.md).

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

The 1000-frame IQ simulation finished on **`main`**. [`simulations/link_budget/RESULTS.md`](../../simulations/link_budget/RESULTS.md) records 2448 fixed-mode points, 180 weather IQ points, and 32 adaptation runs. Handheld-to-station and station-to-handheld budgets were identical, so each pair was run once.

End-to-end dual-hop decode and re-encode used FX.25, a 64-byte payload, and 1000 frames on 2 m. Forward recovered 1000 / 1000 frames. Reverse recovered 1000 / 1000 frames.

Adaptation pass criteria in that file require both ends to agree, the mode data rate to rise on the way up and fall on the way down, and no repeated mode cycling at steady SNR. Of the 32 adaptation runs, 0 passed and 32 failed that check. Every normal stepped SNR sweep failed because the two ends did not agree. Dropped-negotiation runs stayed on `MODE_2FSK` with both ends agreeing and failed because the mode data rate did not rise and then fall.

Items listed as not run:

- P.1853 rain-fade time series; the 3 cm rain event used stepped rain rates 0, 5, 20, 50 and 0 mm/h.
