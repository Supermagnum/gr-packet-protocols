# Agent / contributor handoff — gr-packet-protocols

Read [`test-results.md`](test-results.md) before changing anything. It holds the runbooks for both branches and the latest verified results.

This repository has two active branches:

- **`main`** — GNU Radio 3.x out-of-tree module. The workspace used for the latest verification had GNU Radio 3.11 installed, not 3.10.
- **`gnuradio4`** — GNU Radio 4 headers under `gnuradio4/`, built against `/opt/gnuradio4-gcc`.

Do not mix APIs between branches.

## Protocol / codec on `main`

- AX.25 uses HDLC flags, bit stuffing, and FCS polynomial `0x8408`.
- FX.25 uses the published 64-bit correlation tags and shortened Reed-Solomon blocks. The inner AX.25 frame is unchanged. The decoder corrects the Reed-Solomon block first, then checks the AX.25 FCS.
- IL2P uses the published format: `0x55` preamble, sync `0xF15E48`, 13-byte header plus parity, scrambler `x^9+x^4+1`, and Reed-Solomon payload blocks. IL2P does not use HDLC flags or bit stuffing.
- FX.25 deinterleaving reverses the interleaver. Payload length is not truncated to 8 bits.
- Reed-Solomon codecs are cached and owned; FEC changes do not leak a previous codec.

## Adaptive modem on `main`

- `recommend_mode()` does not treat `snr_max` as a ceiling that forces a fall back to 2FSK.
- `recommend_mode_among()` keeps the choice inside the modes allowed on the link.
- `modulation_negotiation` uses a recursive mutex. Quality feedback, NEG_ACK, and MODE_CHANGE update both ends. The transmitter stays on the negotiated mode until the peer acknowledges a change.
- `adaptive_modulator` gives each mode its own baud. 8FSK and 16FSK are true M-FSK.
- `adaptive_demodulator` recovers bits and measures SNR from the received IQ. There is no GRC YAML for this block; import it from Python.
- Linear modes send a training prefix and periodic pilots. Gardner timing and pilot-aided gain tracking recover non-differential PSK and QAM when the carrier starts away from zero phase.
- Adaptive examples use measured SNR rather than a random SNR source.
- 12.5 kbaud QAM needs enough samples per symbol. At 48 kHz a QAM256 FX.25 stream is not recoverable. 150 kHz gives every non-tier-4 mode an integer samples/symbol.

## Tests

See `test-results.md` for the latest counts. `qa_packet_iq_chain.py` fails if a 20 dB payload is not decoded. `qa_rs_fec_codec.py` skips only when `reedsolo` is missing.

## Known limitations

- Reed-Solomon encoder parity does not match `reedsolo` byte-for-byte. The C++ golden vectors are the reference.
- GNU Radio 4 has no IQ modem path. IQ regression stays on `main`.
- libgpiod was not installed in the latest verification workspace, so KISS PTT used the sysfs fallback.
