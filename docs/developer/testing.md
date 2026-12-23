# Testing Framework Documentation

This document describes how tests are organized for the GNU Radio 4 branch. Authoritative runbooks and recorded results are in [`../../test-results.md`](../../test-results.md). Build notes are in [`../../gnuradio4/README.md`](../../gnuradio4/README.md).

## Testing Overview

Branch `gnuradio4` builds Boost.UT tests from `gnuradio4/test/`. There is no `tests/unit` CppUnit tree in this repository.

GNU Radio 4 tests cover AX.25, published FX.25, published IL2P, KISS helpers, Reed-Solomon golden vectors, and adaptive rate control. `qa_FxIl2pPublished` checks the published framing. There is no GNU Radio 4 IQ modem test.

## Running CTest on `gnuradio4`

```bash
cmake -S gnuradio4 -B build-gr4 \
  -DCMAKE_PREFIX_PATH=/opt/gnuradio4-gcc \
  -DCMAKE_CXX_COMPILER=g++-14 \
  -DCMAKE_C_COMPILER=gcc-14
cmake --build build-gr4 -j
cd build-gr4
ctest --output-on-failure
```

Use GCC 14 or newer if the default compiler cannot compile GNU Radio 4 headers.

## GNU Radio 3

Python QA, IQ-chain tests, and the link-budget simulation live on branch `main`. Do not run those GNU Radio 3 tests as if they were GNU Radio 4 coverage.

## Protocol checks covered by GNU Radio 4 QA

- AX.25 frame encode and decode
- Published FX.25 correlation tags, Reed-Solomon correction before the AX.25 FCS check, and reversible deinterleaving
- Published IL2P preamble, sync, scrambler `x^9+x^4+1`, and Reed-Solomon payload blocks, without HDLC
- Adaptive rate recommendation that does not fall back to 2FSK merely because SNR is above a mode ceiling
- Negotiation quality feedback that stays on the negotiated mode until a change is agreed
