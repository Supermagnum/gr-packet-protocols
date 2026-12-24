# Testing Framework Documentation

This document describes how tests are organized for gr-packet-protocols. Authoritative runbooks, environment variables, and recorded results are in [`../../test-results.md`](../../test-results.md). Published graphs and the latest post-fix summary are in [`../test-results/README.md`](../test-results/README.md).

## Testing Overview

The GNU Radio 3.10 tree on branch `main` uses CTest. Tests live next to the code they exercise:

- C++ Reed-Solomon checks: `lib/test_rs_golden_vectors.cc` and `lib/test_rs_single_symbol_flip.cc`
- Python QA: `python/packet_protocols/qa_*.py`
- Scapy attack and parser tests: `security/scapy_tests/`
- Link-budget IQ simulation: `simulations/link_budget/`

There is no `tests/unit` CppUnit tree in this repository.

## Running CTest on `main`

```bash
cmake -S . -B build
cmake --build build -j
cd build
export PYTHONPATH="$(pwd)/test_modules${PYTHONPATH:+:$PYTHONPATH}"
export LD_LIBRARY_PATH="$(pwd)/lib${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"
ctest --output-on-failure
```

Use `/usr/bin/python3` when that is the interpreter configured by CMake. `PYTHONPATH` must expose the build `test_modules/` tree. `LD_LIBRARY_PATH` must prefer `build/lib`.

Registered CTest names on the current `main` tree:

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

`qa_rs_fec_codec.py` skips its `reedsolo` comparisons when that package is missing. `qa_packet_iq_chain.py` fails if a 20 dB payload is not decoded.

## Protocol checks covered by QA

- AX.25 HDLC flags, bit stuffing, and FCS
- Published FX.25 correlation tags, Reed-Solomon correction before the AX.25 FCS check, and reversible deinterleaving
- Published IL2P preamble, sync, scrambler `x^9+x^4+1`, and Reed-Solomon payload blocks, without HDLC
- Modulation negotiation, including QUALITY_FB, NEG_ACK, and MODE_CHANGE
- Adaptive modulator and demodulator, including per-mode baud and measured SNR

## GNU Radio 4

GNU Radio 4 tests live on branch `gnuradio4` under `gnuradio4/test/`. That tree has no IQ modem path. See `test-results.md` on that branch.

## Security tests

```bash
cd security/scapy_tests
./run_scapy_tests.sh
```

The same `PYTHONPATH` and `LD_LIBRARY_PATH` settings as CTest are required when the parser tests import this module.

## Link simulation

`simulations/link_budget/RESULTS.md` records the 1000-frame IQ simulation, including dual-hop decode and re-encode. A P.1853 rain time series was not run. Adaptation pass and fail outcomes are listed in that file and summarized in `docs/test-results/README.md`.
