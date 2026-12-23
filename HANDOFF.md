# Agent / contributor handoff — gr-packet-protocols

Read [`test-results.md`](test-results.md) before changing anything. It holds the runbooks for both branches and the latest verified results.

This repository has two active branches:

- **`main`** — GNU Radio 3.x out-of-tree module.
- **`gnuradio4`** — GNU Radio 4 headers under `gnuradio4/`, built against `/opt/gnuradio4-gcc` with GCC 14 or newer.

Do not mix APIs between branches.

## Protocol / codec on `gnuradio4`

- AX.25 uses HDLC flags, bit stuffing, and the AX.25 FCS.
- FX.25 uses the published 64-bit correlation tags. The decoder corrects Reed-Solomon first, then checks the inner AX.25 FCS.
- IL2P uses the published format: `0x55` preamble, sync `0xF15E48`, FEC-protected header, scrambler `x^9+x^4+1`, and Reed-Solomon payload blocks. IL2P does not use HDLC flags or bit stuffing.
- FX.25 deinterleaving reverses the interleaver.
- `AdaptiveRateEngine::recommend_mode()` does not fall back to 2FSK merely because SNR is above a mode ceiling.
- `recommend_mode_among()` keeps quality-feedback choices inside the supported mode list.
- Quality feedback does not leave the local engine on a mode that has not been negotiated.

## Tests

The latest GNU Radio 4 `ctest` run is recorded in `test-results.md`. IQ modem tests remain on `main`.

## Known limitations

- Reed-Solomon encoder parity does not match `reedsolo` byte-for-byte. The C++ golden vectors are the reference.
- There is no GNU Radio 4 adaptive IQ demodulator in this tree.
