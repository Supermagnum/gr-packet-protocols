# Test results

This directory holds the published graphs and the latest post-fix verification results for branch **`main`** (GNU Radio 3.x out-of-tree module). The GNU Radio 4 port lives on branch **`gnuradio4`** and is not mixed into this tree.

Last recorded verification: **2026-12-23**.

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
| `ctest` | 15 passed, 0 failed, 0 skipped |
| `qa_packet_iq_chain.py -v` | 6 passed, 0 failed, 0 skipped |
| `qa_rs_fec_codec.py -v` | 0 passed, 0 failed, 2 skipped (`reedsolo` missing) |
| Import from the build tree, then interpreter shutdown | exit 0 |
| `security/scapy_tests/run_scapy_tests.sh` | attack vectors 68 passed; AX.25 parser 80 passed; KISS parser 50 passed |

Baseline before the protocol and modem fixes: `ctest` 13/13, with `qa_rs_fec_codec.py` skipping 2 tests and `qa_packet_iq_chain.py` skipping 3 payload checks. Import of the then-current tree failed.

Registered CTest names on this tree:

1. `packet_protocols_rs_single_symbol_flip`
2. `qa_ax25_encoder`
3. `qa_ax25_decoder`
4. `qa_fx25_encoder`
5. `qa_fx25_decoder`
6. `qa_il2p_encoder`
7. `qa_il2p_decoder`
8. `qa_kiss_tnc`
9. `qa_link_quality_monitor`
10. `qa_adaptive_rate_control`
11. `qa_rs_fec_codec`
12. `qa_rs_cpp_golden_match`
13. `qa_packet_iq_chain`
14. `qa_modulation_negotiation`
15. `qa_adaptive_modem`

Runbooks, environment pitfalls, and earlier verification notes remain in [`test-results.md`](../../test-results.md).

## Link simulation

The 1000-frame IQ simulation finished on **`main`**. [`simulations/link_budget/RESULTS.md`](../../simulations/link_budget/RESULTS.md) records 3600 fixed-mode points and 48 adaptation runs. Dual-hop decode and a P.1853 rain time series were not run and are listed there as not run. They are not estimated.

Adaptation pass criteria in that file require both ends to agree and the mode to step down and back up, with fewer than 40 mode changes. Of the 48 adaptation runs, 19 passed and 29 failed that check. The 3 cm rain sweeps stayed on `MODE_2FSK` with frame error rate 1.0 and goodput 0, which does not beat the best fixed mode.

Items listed as not run:

- End-to-end dual-hop decode and re-encode as a separate matrix; each hop was simulated on its own IQ path.
- P.1853 rain-fade time series; the 3 cm rain event used stepped rain rates 0, 5, 20, 50 and 0 mm/h.
