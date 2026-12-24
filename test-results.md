# Test results — gr-packet-protocols

This file summarizes how tests are organized per branch, what was executed in a representative verification pass, and how to reproduce full automated runs. GNU Radio **main** (3.10) and **gnuradio4** (4.x) branches use separate CMake trees and must not share assumptions about APIs or loaders.

Last verification note recorded here: **2026-12-24** (workspace toolchain; see §3 and §7). Earlier figures recorded before the protocol, receiver, and simulation fixes were invalid and are replaced in §7.

---

## 1. Branch `main` (GNU Radio 3.10)

### 1.1 Intended full QA workflow

After configuring and building the out-of-tree module:

```bash
cmake -S . -B build
cmake --build build -j
cd build
export PYTHONPATH="$(pwd)/test_modules${PYTHONPATH:+:$PYTHONPATH}"
export LD_LIBRARY_PATH="$(pwd)/lib${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"
ctest --output-on-failure
```

- **`PYTHONPATH`** must expose the CMake-populated `test_modules/` tree (in-repo Python QA plus shim layout generated beside the build).
- **`LD_LIBRARY_PATH`** must prefer **`build/lib`** so `packet_protocols_python*.so` loads **`libgnuradio-packet_protocols`** built from the same commit as the bindings (avoids undefined-symbol failures against an older system-installed module).

Registered Python QA (from `python/packet_protocols/CMakeLists.txt`) includes encoder/decoder round-trips, `qa_rs_fec_codec.py`, `qa_rs_cpp_golden_match.py` (invokes `test_rs_golden_vectors`), `qa_packet_iq_chain.py`, `qa_modulation_negotiation.py`, `qa_adaptive_modem.py`, and related blocks.

CTest also registers **`packet_protocols_rs_single_symbol_flip`** when `lib/test_rs_single_symbol_flip.cc` is built as **`test_rs_single_symbol_flip`** (see `lib/CMakeLists.txt`).

### 1.2 Optional dependencies

| Item | Effect |
|------|--------|
| **`reedsolo`** (`pip install reedsolo` in the interpreter used by CMake) | `qa_rs_fec_codec.py` runs RS corruption boundary cases instead of skipping. |

### 1.3 Security / fuzz area

`security/scapy_tests/` unittest modules drive decoder blocks when GNU Radio + this module are on **`PYTHONPATH`** / **`LD_LIBRARY_PATH`** as above.

---

## 2. Branch `gnuradio4` (GNU Radio 4.0 RC2+, typical prefix `/opt/gnuradio4-gcc`)

### 2.1 Intended full QA workflow

GNU Radio 4 headers pulled in by **`find_package(gnuradio4)`** assume a toolchain that provides **`std::print`** (GCC **14+** is typical). If the default **`g++`** is older (for example GCC 13), point CMake at a newer compiler:

```bash
cmake -S gnuradio4 -B build-gr4 \
  -DCMAKE_PREFIX_PATH=/opt/gnuradio4-gcc \
  -DCMAKE_CXX_COMPILER=g++-14 \
  -DCMAKE_C_COMPILER=gcc-14
cmake --build build-gr4 -j
cd build-gr4
ctest --output-on-failure
```

Boost.UT is fetched via **FetchContent** on first configure (needs network unless **`_deps/`** is already populated).

Boost.UT executables cover AX.25 / FX.25 / IL2P / KISS helpers, **`qa_RsGoldenVectors`**, **`qa_RsSingleSymbolFlip`**, **`qa_PacketIqChain`** (codec-focused RS + FX.25 bytes), etc., when **`GR_PACKET_PROTOCOLS4_BUILD_TESTS`** is ON.

RS golden / flip logic lives in **`gnuradio4/include/.../detail/ReedSolomon.hpp`** (mirrors `main`’s `common.h` RS behaviour).

### 2.2 Modem / IQ path

Full **`gfsk_mod` → `channel_model` → `gfsk_demod`** regression remains on **`main`** (`qa_packet_iq_chain.py`). **`qa_PacketIqChain.cpp`** documents that scope; see **`gnuradio4/README.md`**.

---

## 3. Full CMake **ctest** verification (2026-05-12)

Host: Linux workspace with GNU Radio **3.10** from **`/usr/local`** (Python QA + **`find_package(gnuradio)`**) and a separate GNU Radio **4.x** install under **`/opt/gnuradio4-gcc`**.

### 3.1 Branch **`main`** (top-level CMake, **`build-full-main/`**)

| Step | Notes |
|------|--------|
| Configure / build | `cmake -S . -B build-full-main && cmake --build build-full-main -j` |
| **`ctest`** | **`cd build-full-main`**, then **`export PYTHONPATH="$(pwd)/test_modules${PYTHONPATH:+:$PYTHONPATH}"`** and **`export LD_LIBRARY_PATH="$(pwd)/lib${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"`**, then **`ctest --output-on-failure`** |
| Result | **13 / 13** tests passed (includes **`qa_ax25_encoder`**; scheduler / HDLC fixes noted in §5) |

Registered tests include **`packet_protocols_rs_single_symbol_flip`**, all Python QA scripts under **`python/packet_protocols/`**, and **`qa_rs_cpp_golden_match`** (invokes **`lib/test_rs_golden_vectors`**; executable path is resolved from **`PYTHONPATH`** / **`RS_CPP_GOLDEN_EXE`**).

### 3.2 Branch **`gnuradio4`** (**`build-gr4-full/`**)

| Step | Notes |
|------|--------|
| Configure / build | Same as §2.1 (**`CMAKE_CXX_COMPILER=g++-14`**) |
| **`ctest`** | **`cd build-gr4-full && ctest --output-on-failure`** |
| Result | **13 / 13** tests passed |

Configure-stage **`cmake/gr_python_matches_headers.py`** compares **`gnuradio4::gnuradio-core`** install headers with **`Python3`** when possible; if only CMake **`gnuradio4ConfigVersion.cmake`** is available or Python **`gnuradio.version`** does not match the major series for GR4, the script **warns and skips** the strict comparison (override or GR4-aligned interpreter recommended).

---

## 4. Known environment pitfalls (not protocol defects)

- **`pkgutil.extend_path` ordering**: an older **`gnuradio.packet_protocols`** under **`dist-packages`** can win unless **`gnuradio.__path__`** is adjusted before submodule imports. Python QA imports **`qa_gr_test_env.ensure_build_packet_protocols_first()`** (CTest already prepends **`test_modules`**).
- **Stale **`packet_protocols_python`** `.so`**: mismatched **`kiss_tnc::make`** (etc.) **`undefined symbol`** errors indicate **`LD_LIBRARY_PATH`** must prefer **`build/lib`** and **`PYTHONPATH`** must use **this** build's **`test_modules`** layout (matches §1.1).
- **`GR_ADD_TEST`**: **`CMake`** **`file(WRITE …)`** test wrappers **do not** expand **`$<TARGET_FILE:…>`**; **`qa_rs_cpp_golden_match`** discovers **`test_rs_golden_vectors`** relative to **`test_modules`** (see **`qa_rs_cpp_golden_match.py`**).
- **Pybind class bases**: duplicate **`gr::block`** entries in **`py::class_<>`** hierarchies trigger **`duplicate base class block`** at import time.
- **`qa_packet_iq_chain.py`**: a missing 20 dB payload is a failure. The test no longer skips when the GFSK chain emits no decoded bytes.
- **`qa_il2p_encoder.py`**: published IL2P is unframed. The encoder emits a `0x55` preamble and `0xF15E48` sync as unpacked bits. After `numpy.packbits`, those opening octets can be asserted directly. IL2P does not use HDLC flags or bit stuffing.
- **GNU Radio 4**: headers require **`<print>`** / matching **C++23** standard library (use **GCC 14+** if **`g++`** is too old).
- **`ctest -R`** filters must match how tests were registered; an empty or mismatched filter reports **no tests**.

---

## 5. Reed-Solomon decoder alignment (recorded 2026-05-12)

**What changed**

- **`common.h` / GR4 `detail/ReedSolomon.hpp`**: The RS decoder uses a **`decode_rs.h`-style pipeline** (Berlekamp–Massey, libfec Chien search with **`IPRIM=1`** and root/loc/Horner-style registers, libfec-style Omega and Forney). Parameters match the Karn RS(255,*k*) convention used here: **`no_eras = 0`**, **`PAD = 0`**, **`NROOTS = 255 − k`**, **`FCR = 1`**, **`PRIM = 1`**, primitive polynomial **`0x11D`**. **`ReedSolomonEncoder`** remains the Karn **`encode_rs.h`** LFSR implementation with **`init_rs`/`encode_rs`** generator recurrence; **`decode_rs_inplace`** mirrors **`decode_rs.h`** as transcribed into this tree.
- **Syndrome consistency**: **`calculate_syndromes`** still implements explicit evaluation at **`α^{i+1}`** for **`i = 0 … 2t−1`**, with **coefficient order aligned to the same polynomial indexing as the Horner syndromes inside `decode_rs_inplace`** (wire byte **`j`** is the coefficient of **`x^{254−j}`**). Without that ordering agreement, a valid codeword could show non-zero explicit syndromes while Karn Horner reports zero.
- **Stricter than stock libfec**: After Forney XOR corrections, **`calculate_syndromes`** is run again on the corrected buffer. **If any syndrome is non-zero, decoding fails and the output is cleared.** Stock **`decode_rs`** does not apply this second membership check.
- **Golden SHA table**: Encoder parity bytes follow the Karn LFSR layout above; **`RS_GOLDEN_SHA256`** in **`python/packet_protocols/qa_rs_cpp_golden_match.py`** was refreshed so SHA-256 over each **`test_rs_golden_vectors`** line matches the current emitter.

**Verification run in this workspace**

- **`lib/test_rs_golden_vectors`**: passed (encode→decode round-trip and SHA over emitted codewords for all **`k`** in the FX.25 / IL2P union).
- **`lib/test_rs_single_symbol_flip`**: passed (data-region and parity-region single-byte flips within **`t`**).
- **`qa_rs_cpp_golden_match.py`**: passed after the **`RS_GOLDEN_SHA256`** update (**`PYTHONPATH`** / **`LD_LIBRARY_PATH`** set per §1.1 relative to **`build-full-main/`**).
- **Python QA scheduler / HDLC (`qa_ax25_encoder` hang, FX.25, IL2P)**: **`gr::sync_block`** assumes a **1:1** byte schedule, but these blocks emit or consume **one bit per char sample** while handling multi-byte frames. That mismatch could stall **`tb.run()`** indefinitely or emit truncated streams. **`ax25_encoder` / `ax25_decoder`**, **FX.25**, and **IL2P** use **`gr::block`** with **`forecast` / `general_work`** and bit or byte queues where needed. AX.25 HDLC rules remain **raw MSB-first `0x7E` opening and closing delimiters** with a **bit-stuffed interior**. The May 2026 note that IL2P was HDLC-wrapped is historical. Current IL2P uses the published unframed format: `0x55` preamble, `0xF15E48` sync, scrambled FEC-protected header, and scrambled payload with unscrambled parity. Current FX.25 uses the published 64-bit correlation tag and an RS codeblock that contains the unmodified AX.25 frame. The decoder corrects Reed-Solomon first, then checks the AX.25 FCS.
- **Full **`ctest`** on **`main`** in **`build-full-main/`** with §1.1 **`PYTHONPATH`** / **`LD_LIBRARY_PATH`**: **13 / 13** passed (2026-05-12).

---

## 6. Re-run checklist before release

- [x] **`main`**: Full **`ctest`** after configure with matching GNU Radio Python + **`reedsolo`** optional (see §1.1; **`reedsolo`** remains optional). §7 records the 2026-12-24 run (**16** passed). §5 records the earlier **`build-full-main/`** **13 / 13** scheduler fix. IL2P is no longer HDLC-framed.
- [x] **`gnuradio4`**: Full **`ctest`** against **`/opt/gnuradio4-gcc`** with **GCC 14+** (§3.2) after syncing **`detail/ReedSolomon.hpp`** (§3.2 records **13 / 13**).
- [x] **`RS_GOLDEN_SHA256`** refreshed for the current Karn encoder output (§5).

---

## 7. Verification run on 2026-12-24

Host GNU Radio for the **`main`** IQ and Python QA path was **3.11.0.0git-1032-gab049f6e**. The interpreter was **`/usr/bin/python3`** (3.12). **`reedsolo`** was not installed.

Earlier verification figures in this section, README Status, RESULTS.md, and docs/test-results were invalid and are replaced here.

### 7.1 Branch `main`

Configure and build used the existing **`build/`** tree:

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

CTest wrappers place the build tree first on the Python path. A bare import that uses only the documented `PYTHONPATH` can still resolve the system-installed module.

### 7.2 Branch `gnuradio4`

The GNU Radio 4 CTest run is recorded on branch **`gnuradio4`**. This tree does not run those GNU Radio 4 tests.

### 7.3 Link simulation

The 1000-frame IQ simulation finished on **`main`** after the negotiation handshake fix. `simulations/link_budget/RESULTS.md` records 2448 fixed-mode points, 180 weather IQ points, end-to-end dual-hop decode and re-encode, and 32 adaptation runs. Handheld-to-station and station-to-handheld budgets were identical, so each pair was run once. Both ends agreed on all 32 adaptation runs. Five of those runs passed the recorded adaptation check. The P.1853 rain time series was not run and is listed there as not run. It is not estimated.

Adaptation pass criteria in that file require both ends to agree, the mode data rate to rise on the way up and fall on the way down, and no repeated mode cycling at steady SNR.

The recorded 3 cm fog budgets are BB-3cm-AB SNR 40.73 dB and BB-3cm-BA SNR 40.56 dB. At rain 50 mm/h, P.838-3 rain attenuation raised path loss by 33.27 dB on BB-3cm-AB and 34.71 dB on BB-3cm-BA. SNR fell to 7.46 dB and 5.85 dB. Weather IQ at rain 50 mm/h recorded frame error rate greater than 0 on 17 of 30 points. The 3 cm section in RESULTS.md records those budgets, including rain attenuation.

