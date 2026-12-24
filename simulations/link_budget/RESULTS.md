# Link-budget simulation results

This file records the IQ simulation required after the protocol and modem fixes.
Earlier figures recorded before these fixes were invalid and are replaced here.
Missing matrix points are listed as not run. They are not estimated.
Handheld-to-station and station-to-handheld budgets are identical, so each pair was run once.

## Assumptions

- Peak transmit power is 3.5 W. Average power is reduced by the mode PAPR backoff.
- Noise figure is 6 dB. External noise uses the ITU-R P.372 rural man-made formula Fam = 67.2 - 27.7 log10(f_MHz).
- Handheld antennas are -3 dBi at 1.5 m. Station height is 300 m above smooth earth.
- Small-scale fading uses Rician K=10 dB and 3 dB, Rayleigh, at 0.1 to 1 Hz. These are assumptions, not ITU figures.
- Southern Norway rain uses R0.01 = 26 mm/h as a stated climate assumption.
- P.1812-8 is specified from 30 MHz to 6 GHz, so 3 cm paths are outside that range.
- P.838 rain attenuation is specified from 1 GHz to 1000 GHz.
- 144.900 MHz modes are limited to 12 kHz occupied bandwidth.
- Local GNU Radio used for the IQ chain is the workspace 3.11 build, not 3.10.
- Each mode is simulated at 16 samples/symbol, so the IQ sample rate is 16 times the mode baud rate.
- C/N0 is calculated once per link. Each mode uses sample SNR = C/N0 - 10 log10(sample rate).
- Adaptation uses SNR measured from the received IQ, not the commanded channel SNR.

## Free-space check at 100 km

- 145 MHz: computed 115.67 dB, reference 115.7 dB
- 433 MHz: computed 125.17 dB, reference 125.2 dB
- 10400 MHz: computed 152.78 dB, reference 152.8 dB

## BER calibration

- Eb/N0 0.0 dB: measured BER 0.08105, coherent BPSK theory 0.07865
- Eb/N0 4.0 dB: measured BER 0.01095, coherent BPSK theory 0.0125
- Eb/N0 8.0 dB: measured BER 0.0002, coherent BPSK theory 0.0001909

## Link budgets

| Link | FSPL dB | Path loss dB | Rx dBm | SNR dB | Fade margin dB | Backoff dB |
|---|---:|---:|---:|---:|---:|---:|
| HHSTA-2m-4km | 87.70 | 93.35 | -60.90 | 63.06 | 53.06 | 0.00 |

Note for HHSTA-2m-4km: P.1812-8 via Py1812, smooth inland path, heights 1.5 m / 300.0 m

Note for HHSTA-2m-4km: Rural P.372 Fam 7.34 dB at 144.900 MHz; C/N0 103.85 dB-Hz
| HHSTA-70cm-4km | 97.22 | 97.21 | -64.77 | 60.15 | 50.15 | 0.00 |

Note for HHSTA-70cm-4km: P.1812-8 via Py1812, smooth inland path, heights 1.5 m / 300.0 m

Note for HHSTA-70cm-4km: Rural P.372 Fam -5.85 dB at 433.700 MHz; C/N0 104.12 dB-Hz
| HHSTA-2m-12km | 97.24 | 120.53 | -88.09 | 35.87 | 25.87 | 0.00 |

Note for HHSTA-2m-12km: P.1812-8 via Py1812, smooth inland path, heights 1.5 m / 300.0 m

Note for HHSTA-2m-12km: Rural P.372 Fam 7.34 dB at 144.900 MHz; C/N0 76.66 dB-Hz
| HHSTA-70cm-12km | 106.77 | 126.50 | -94.06 | 30.85 | 20.85 | 0.00 |

Note for HHSTA-70cm-12km: P.1812-8 via Py1812, smooth inland path, heights 1.5 m / 300.0 m

Note for HHSTA-70cm-12km: Rural P.372 Fam -5.85 dB at 433.700 MHz; C/N0 74.83 dB-Hz
| BB-2m | 115.66 | 115.66 | -60.22 | 63.75 | 53.75 | 0.00 |

Note for BB-2m: P.526 k=4/3 antenna heights 300.0 m / 300.0 m above smooth earth

Note for BB-2m: P.530 multipath fade depth 0.00 dB is required margin only and is not subtracted from median SNR

Note for BB-2m: Rural P.372 Fam 7.34 dB at 144.900 MHz; C/N0 104.54 dB-Hz
| BB-70cm | 125.31 | 125.31 | -69.87 | 55.06 | 45.06 | 0.00 |

Note for BB-70cm: P.526 k=4/3 antenna heights 300.0 m / 300.0 m above smooth earth

Note for BB-70cm: P.530 multipath fade depth 0.00 dB is required margin only and is not subtracted from median SNR

Note for BB-70cm: Rural P.372 Fam -6.02 dB at 439.900 MHz; C/N0 99.04 dB-Hz
| BB-3cm-AB | 152.61 | 153.97 | -78.53 | 40.73 | 7.69 | 0.00 |

Note for BB-3cm-AB: P.526 k=4/3 antenna heights 300.0 m / 300.0 m above smooth earth

Note for BB-3cm-AB: P.530 multipath fade depth 23.04 dB is required margin only and is not subtracted from median SNR

Note for BB-3cm-AB: 3 cm extra loss uses P.676, P.840 and P.838-3 with the P.530 effective rain path

Note for BB-3cm-AB: Rural P.372 Fam -43.84 dB at 10200.000 MHz; C/N0 90.73 dB-Hz
| BB-3cm-BA | 152.78 | 154.14 | -78.70 | 40.56 | 7.47 | 0.00 |

Note for BB-3cm-BA: P.526 k=4/3 antenna heights 300.0 m / 300.0 m above smooth earth

Note for BB-3cm-BA: P.530 multipath fade depth 23.09 dB is required margin only and is not subtracted from median SNR

Note for BB-3cm-BA: 3 cm extra loss uses P.676, P.840 and P.838-3 with the P.530 effective rain path

Note for BB-3cm-BA: Rural P.372 Fam -44.07 dB at 10400.000 MHz; C/N0 90.56 dB-Hz

## 3 cm weather budgets

| Direction | Weather | SNR dB | Path loss dB |
|---|---|---:|---:|
| BB-3cm-AB | clear | 40.98 | 153.71 |
| BB-3cm-AB | fog | 40.73 | 153.97 |
| BB-3cm-AB | rain_5 | 38.85 | 155.85 |
| BB-3cm-AB | rain_20 | 30.13 | 164.57 |
| BB-3cm-AB | rain_50 | 7.46 | 187.24 |
| BB-3cm-AB | rain_0 | 40.73 | 153.97 |
| BB-3cm-BA | clear | 40.82 | 153.88 |
| BB-3cm-BA | fog | 40.56 | 154.14 |
| BB-3cm-BA | rain_5 | 38.56 | 156.14 |
| BB-3cm-BA | rain_20 | 29.41 | 165.29 |
| BB-3cm-BA | rain_50 | 5.85 | 188.85 |
| BB-3cm-BA | rain_0 | 40.56 | 154.14 |

## 3 cm link loss

The hop-budget table records the 3 cm paths with the fog climate assumption.

BB-3cm-AB free-space loss is 152.61 dB. The recorded fog path loss is 153.97 dB, so the extra 1.35 dB is P.526 diffraction plus P.676 gaseous absorption plus P.840 fog. Fog SNR is 40.73 dB. Clear-air SNR without fog is 40.98 dB.
Rain at 5 mm/h raised path loss to 155.85 dB and lowered SNR to 38.85 dB. Rain at 20 mm/h raised path loss to 164.57 dB and lowered SNR to 30.13 dB.
Rain at 50 mm/h raised path loss to 187.24 dB. That is 33.27 dB above the fog path loss and matches the P.838-3 rain attenuation of 33.27 dB on the P.530 effective rain path. SNR fell from 40.73 dB to 7.46 dB, a drop of 33.27 dB.
After rain returned to 0 mm/h, path loss returned to 153.97 dB and SNR returned to 40.73 dB.
P.530 multipath fade depth 23.04 dB is required margin only and is not subtracted from median SNR.

BB-3cm-BA free-space loss is 152.78 dB. The recorded fog path loss is 154.14 dB, so the extra 1.36 dB is P.526 diffraction plus P.676 gaseous absorption plus P.840 fog. Fog SNR is 40.56 dB. Clear-air SNR without fog is 40.82 dB.
Rain at 5 mm/h raised path loss to 156.14 dB and lowered SNR to 38.56 dB. Rain at 20 mm/h raised path loss to 165.29 dB and lowered SNR to 29.41 dB.
Rain at 50 mm/h raised path loss to 188.85 dB. That is 34.71 dB above the fog path loss and matches the P.838-3 rain attenuation of 34.71 dB on the P.530 effective rain path. SNR fell from 40.56 dB to 5.85 dB, a drop of 34.71 dB.
After rain returned to 0 mm/h, path loss returned to 154.14 dB and SNR returned to 40.56 dB.
P.530 multipath fade depth 23.09 dB is required margin only and is not subtracted from median SNR.

P.530 multipath fade depth is required margin only and is not subtracted from the recorded median SNR.

Weather IQ sample SNR is hop C/N0 converted at the mode sample rate, so slower modes show a higher sample SNR than the hop SNR above. Clear air, fog, rain at 5 mm/h, rain at 20 mm/h, and the return to 0 mm/h recorded frame error rate greater than 0 on 0 of 150 points. Rain at 50 mm/h recorded frame error rate greater than 0 on 17 of 30 points.

The 3 cm weather adaptation runs used the stepped rain budgets with 1000 frames per step.
BB-3cm-AB weather adaptation: both ends agreed=True. Lowest-SNR step used MODE_QAM16 at sample SNR 11.61 dB with frame error rate 0.947. After rain cleared the mode was MODE_BPSK_12500.
BB-3cm-BA weather adaptation: both ends agreed=True. Lowest-SNR step used MODE_QAM16 at sample SNR 10.01 dB with frame error rate 1.000. After rain cleared the mode was MODE_BPSK_12500.

## 3 cm isolation

Full-duplex 3 cm needs about 164.7 dB TX/RX isolation so 3.5 W leakage sits 10 dB below the receiver noise floor of -119.3 dBm.

## 3 cm weather IQ runs

| Link | Mode | Weather | SNR dB | FER |
|---|---|---|---:|---:|
| BB-3cm-AB-clear | MODE_2FSK | clear | 48.15 | 0.0000 |
| BB-3cm-AB-clear | MODE_4FSK | clear | 48.15 | 0.0000 |
| BB-3cm-AB-clear | MODE_8FSK | clear | 48.15 | 0.0000 |
| BB-3cm-AB-clear | MODE_16FSK | clear | 48.15 | 0.0000 |
| BB-3cm-AB-clear | MODE_BPSK | clear | 48.15 | 0.0000 |
| BB-3cm-AB-clear | MODE_QPSK | clear | 48.15 | 0.0000 |
| BB-3cm-AB-clear | MODE_8PSK | clear | 48.15 | 0.0000 |
| BB-3cm-AB-clear | MODE_QAM16 | clear | 45.14 | 0.0000 |
| BB-3cm-AB-clear | MODE_QAM64_6250 | clear | 40.98 | 0.0000 |
| BB-3cm-AB-clear | MODE_QAM64_12500 | clear | 37.97 | 0.0000 |
| BB-3cm-AB-clear | MODE_QAM256 | clear | 37.97 | 0.0000 |
| BB-3cm-AB-clear | MODE_BPSK_12500 | clear | 37.97 | 0.0000 |
| BB-3cm-AB-clear | MODE_QPSK_12500 | clear | 37.97 | 0.0000 |
| BB-3cm-AB-clear | MODE_8PSK_12500 | clear | 37.97 | 0.0000 |
| BB-3cm-AB-clear | MODE_QAM16_12500 | clear | 37.97 | 0.0000 |
| BB-3cm-AB-fog | MODE_2FSK | fog | 47.90 | 0.0000 |
| BB-3cm-AB-fog | MODE_4FSK | fog | 47.90 | 0.0000 |
| BB-3cm-AB-fog | MODE_8FSK | fog | 47.90 | 0.0000 |
| BB-3cm-AB-fog | MODE_16FSK | fog | 47.90 | 0.0000 |
| BB-3cm-AB-fog | MODE_BPSK | fog | 47.90 | 0.0000 |
| BB-3cm-AB-fog | MODE_QPSK | fog | 47.90 | 0.0000 |
| BB-3cm-AB-fog | MODE_8PSK | fog | 47.90 | 0.0000 |
| BB-3cm-AB-fog | MODE_QAM16 | fog | 44.89 | 0.0000 |
| BB-3cm-AB-fog | MODE_QAM64_6250 | fog | 40.73 | 0.0000 |
| BB-3cm-AB-fog | MODE_QAM64_12500 | fog | 37.72 | 0.0000 |
| BB-3cm-AB-fog | MODE_QAM256 | fog | 37.72 | 0.0000 |
| BB-3cm-AB-fog | MODE_BPSK_12500 | fog | 37.72 | 0.0000 |
| BB-3cm-AB-fog | MODE_QPSK_12500 | fog | 37.72 | 0.0000 |
| BB-3cm-AB-fog | MODE_8PSK_12500 | fog | 37.72 | 0.0000 |
| BB-3cm-AB-fog | MODE_QAM16_12500 | fog | 37.72 | 0.0000 |
| BB-3cm-AB-rain_5 | MODE_2FSK | rain_5 | 46.02 | 0.0000 |
| BB-3cm-AB-rain_5 | MODE_4FSK | rain_5 | 46.02 | 0.0000 |
| BB-3cm-AB-rain_5 | MODE_8FSK | rain_5 | 46.02 | 0.0000 |
| BB-3cm-AB-rain_5 | MODE_16FSK | rain_5 | 46.02 | 0.0000 |
| BB-3cm-AB-rain_5 | MODE_BPSK | rain_5 | 46.02 | 0.0000 |
| BB-3cm-AB-rain_5 | MODE_QPSK | rain_5 | 46.02 | 0.0000 |
| BB-3cm-AB-rain_5 | MODE_8PSK | rain_5 | 46.02 | 0.0000 |
| BB-3cm-AB-rain_5 | MODE_QAM16 | rain_5 | 43.01 | 0.0000 |
| BB-3cm-AB-rain_5 | MODE_QAM64_6250 | rain_5 | 38.85 | 0.0000 |
| BB-3cm-AB-rain_5 | MODE_QAM64_12500 | rain_5 | 35.84 | 0.0000 |
| BB-3cm-AB-rain_5 | MODE_QAM256 | rain_5 | 35.84 | 0.0000 |
| BB-3cm-AB-rain_5 | MODE_BPSK_12500 | rain_5 | 35.84 | 0.0000 |
| BB-3cm-AB-rain_5 | MODE_QPSK_12500 | rain_5 | 35.84 | 0.0000 |
| BB-3cm-AB-rain_5 | MODE_8PSK_12500 | rain_5 | 35.84 | 0.0000 |
| BB-3cm-AB-rain_5 | MODE_QAM16_12500 | rain_5 | 35.84 | 0.0000 |
| BB-3cm-AB-rain_20 | MODE_2FSK | rain_20 | 37.29 | 0.0000 |
| BB-3cm-AB-rain_20 | MODE_4FSK | rain_20 | 37.29 | 0.0000 |
| BB-3cm-AB-rain_20 | MODE_8FSK | rain_20 | 37.29 | 0.0000 |
| BB-3cm-AB-rain_20 | MODE_16FSK | rain_20 | 37.29 | 0.0000 |
| BB-3cm-AB-rain_20 | MODE_BPSK | rain_20 | 37.29 | 0.0000 |
| BB-3cm-AB-rain_20 | MODE_QPSK | rain_20 | 37.29 | 0.0000 |
| BB-3cm-AB-rain_20 | MODE_8PSK | rain_20 | 37.29 | 0.0000 |
| BB-3cm-AB-rain_20 | MODE_QAM16 | rain_20 | 34.28 | 0.0000 |
| BB-3cm-AB-rain_20 | MODE_QAM64_6250 | rain_20 | 30.13 | 0.0000 |
| BB-3cm-AB-rain_20 | MODE_QAM64_12500 | rain_20 | 27.12 | 0.0000 |
| BB-3cm-AB-rain_20 | MODE_QAM256 | rain_20 | 27.12 | 0.0000 |
| BB-3cm-AB-rain_20 | MODE_BPSK_12500 | rain_20 | 27.12 | 0.0000 |
| BB-3cm-AB-rain_20 | MODE_QPSK_12500 | rain_20 | 27.12 | 0.0000 |
| BB-3cm-AB-rain_20 | MODE_8PSK_12500 | rain_20 | 27.12 | 0.0000 |
| BB-3cm-AB-rain_20 | MODE_QAM16_12500 | rain_20 | 27.12 | 0.0000 |
| BB-3cm-AB-rain_50 | MODE_2FSK | rain_50 | 14.62 | 0.0000 |
| BB-3cm-AB-rain_50 | MODE_4FSK | rain_50 | 14.62 | 0.0000 |
| BB-3cm-AB-rain_50 | MODE_8FSK | rain_50 | 14.62 | 0.0000 |
| BB-3cm-AB-rain_50 | MODE_16FSK | rain_50 | 14.62 | 0.9950 |
| BB-3cm-AB-rain_50 | MODE_BPSK | rain_50 | 14.62 | 0.0000 |
| BB-3cm-AB-rain_50 | MODE_QPSK | rain_50 | 14.62 | 0.0000 |
| BB-3cm-AB-rain_50 | MODE_8PSK | rain_50 | 14.62 | 0.0000 |
| BB-3cm-AB-rain_50 | MODE_QAM16 | rain_50 | 11.61 | 0.9400 |
| BB-3cm-AB-rain_50 | MODE_QAM64_6250 | rain_50 | 7.46 | 1.0000 |
| BB-3cm-AB-rain_50 | MODE_QAM64_12500 | rain_50 | 4.45 | 1.0000 |
| BB-3cm-AB-rain_50 | MODE_QAM256 | rain_50 | 4.45 | 1.0000 |
| BB-3cm-AB-rain_50 | MODE_BPSK_12500 | rain_50 | 4.45 | 0.0000 |
| BB-3cm-AB-rain_50 | MODE_QPSK_12500 | rain_50 | 4.45 | 1.0000 |
| BB-3cm-AB-rain_50 | MODE_8PSK_12500 | rain_50 | 4.45 | 1.0000 |
| BB-3cm-AB-rain_50 | MODE_QAM16_12500 | rain_50 | 4.45 | 1.0000 |
| BB-3cm-AB-rain_0 | MODE_2FSK | rain_0 | 47.90 | 0.0000 |
| BB-3cm-AB-rain_0 | MODE_4FSK | rain_0 | 47.90 | 0.0000 |
| BB-3cm-AB-rain_0 | MODE_8FSK | rain_0 | 47.90 | 0.0000 |
| BB-3cm-AB-rain_0 | MODE_16FSK | rain_0 | 47.90 | 0.0000 |
| BB-3cm-AB-rain_0 | MODE_BPSK | rain_0 | 47.90 | 0.0000 |
| BB-3cm-AB-rain_0 | MODE_QPSK | rain_0 | 47.90 | 0.0000 |
| BB-3cm-AB-rain_0 | MODE_8PSK | rain_0 | 47.90 | 0.0000 |
| BB-3cm-AB-rain_0 | MODE_QAM16 | rain_0 | 44.89 | 0.0000 |
| BB-3cm-AB-rain_0 | MODE_QAM64_6250 | rain_0 | 40.73 | 0.0000 |
| BB-3cm-AB-rain_0 | MODE_QAM64_12500 | rain_0 | 37.72 | 0.0000 |
| BB-3cm-AB-rain_0 | MODE_QAM256 | rain_0 | 37.72 | 0.0000 |
| BB-3cm-AB-rain_0 | MODE_BPSK_12500 | rain_0 | 37.72 | 0.0000 |
| BB-3cm-AB-rain_0 | MODE_QPSK_12500 | rain_0 | 37.72 | 0.0000 |
| BB-3cm-AB-rain_0 | MODE_8PSK_12500 | rain_0 | 37.72 | 0.0000 |
| BB-3cm-AB-rain_0 | MODE_QAM16_12500 | rain_0 | 37.72 | 0.0000 |
| BB-3cm-BA-clear | MODE_2FSK | clear | 47.98 | 0.0000 |
| BB-3cm-BA-clear | MODE_4FSK | clear | 47.98 | 0.0000 |
| BB-3cm-BA-clear | MODE_8FSK | clear | 47.98 | 0.0000 |
| BB-3cm-BA-clear | MODE_16FSK | clear | 47.98 | 0.0000 |
| BB-3cm-BA-clear | MODE_BPSK | clear | 47.98 | 0.0000 |
| BB-3cm-BA-clear | MODE_QPSK | clear | 47.98 | 0.0000 |
| BB-3cm-BA-clear | MODE_8PSK | clear | 47.98 | 0.0000 |
| BB-3cm-BA-clear | MODE_QAM16 | clear | 44.97 | 0.0000 |
| BB-3cm-BA-clear | MODE_QAM64_6250 | clear | 40.82 | 0.0000 |
| BB-3cm-BA-clear | MODE_QAM64_12500 | clear | 37.81 | 0.0000 |
| BB-3cm-BA-clear | MODE_QAM256 | clear | 37.81 | 0.0000 |
| BB-3cm-BA-clear | MODE_BPSK_12500 | clear | 37.81 | 0.0000 |
| BB-3cm-BA-clear | MODE_QPSK_12500 | clear | 37.81 | 0.0000 |
| BB-3cm-BA-clear | MODE_8PSK_12500 | clear | 37.81 | 0.0000 |
| BB-3cm-BA-clear | MODE_QAM16_12500 | clear | 37.81 | 0.0000 |
| BB-3cm-BA-fog | MODE_2FSK | fog | 47.72 | 0.0000 |
| BB-3cm-BA-fog | MODE_4FSK | fog | 47.72 | 0.0000 |
| BB-3cm-BA-fog | MODE_8FSK | fog | 47.72 | 0.0000 |
| BB-3cm-BA-fog | MODE_16FSK | fog | 47.72 | 0.0000 |
| BB-3cm-BA-fog | MODE_BPSK | fog | 47.72 | 0.0000 |
| BB-3cm-BA-fog | MODE_QPSK | fog | 47.72 | 0.0000 |
| BB-3cm-BA-fog | MODE_8PSK | fog | 47.72 | 0.0000 |
| BB-3cm-BA-fog | MODE_QAM16 | fog | 44.71 | 0.0000 |
| BB-3cm-BA-fog | MODE_QAM64_6250 | fog | 40.56 | 0.0000 |
| BB-3cm-BA-fog | MODE_QAM64_12500 | fog | 37.55 | 0.0000 |
| BB-3cm-BA-fog | MODE_QAM256 | fog | 37.55 | 0.0000 |
| BB-3cm-BA-fog | MODE_BPSK_12500 | fog | 37.55 | 0.0000 |
| BB-3cm-BA-fog | MODE_QPSK_12500 | fog | 37.55 | 0.0000 |
| BB-3cm-BA-fog | MODE_8PSK_12500 | fog | 37.55 | 0.0000 |
| BB-3cm-BA-fog | MODE_QAM16_12500 | fog | 37.55 | 0.0000 |
| BB-3cm-BA-rain_5 | MODE_2FSK | rain_5 | 45.72 | 0.0000 |
| BB-3cm-BA-rain_5 | MODE_4FSK | rain_5 | 45.72 | 0.0000 |
| BB-3cm-BA-rain_5 | MODE_8FSK | rain_5 | 45.72 | 0.0000 |
| BB-3cm-BA-rain_5 | MODE_16FSK | rain_5 | 45.72 | 0.0000 |
| BB-3cm-BA-rain_5 | MODE_BPSK | rain_5 | 45.72 | 0.0000 |
| BB-3cm-BA-rain_5 | MODE_QPSK | rain_5 | 45.72 | 0.0000 |
| BB-3cm-BA-rain_5 | MODE_8PSK | rain_5 | 45.72 | 0.0000 |
| BB-3cm-BA-rain_5 | MODE_QAM16 | rain_5 | 42.71 | 0.0000 |
| BB-3cm-BA-rain_5 | MODE_QAM64_6250 | rain_5 | 38.56 | 0.0000 |
| BB-3cm-BA-rain_5 | MODE_QAM64_12500 | rain_5 | 35.55 | 0.0000 |
| BB-3cm-BA-rain_5 | MODE_QAM256 | rain_5 | 35.55 | 0.0000 |
| BB-3cm-BA-rain_5 | MODE_BPSK_12500 | rain_5 | 35.55 | 0.0000 |
| BB-3cm-BA-rain_5 | MODE_QPSK_12500 | rain_5 | 35.55 | 0.0000 |
| BB-3cm-BA-rain_5 | MODE_8PSK_12500 | rain_5 | 35.55 | 0.0000 |
| BB-3cm-BA-rain_5 | MODE_QAM16_12500 | rain_5 | 35.55 | 0.0000 |
| BB-3cm-BA-rain_20 | MODE_2FSK | rain_20 | 36.57 | 0.0000 |
| BB-3cm-BA-rain_20 | MODE_4FSK | rain_20 | 36.57 | 0.0000 |
| BB-3cm-BA-rain_20 | MODE_8FSK | rain_20 | 36.57 | 0.0000 |
| BB-3cm-BA-rain_20 | MODE_16FSK | rain_20 | 36.57 | 0.0000 |
| BB-3cm-BA-rain_20 | MODE_BPSK | rain_20 | 36.57 | 0.0000 |
| BB-3cm-BA-rain_20 | MODE_QPSK | rain_20 | 36.57 | 0.0000 |
| BB-3cm-BA-rain_20 | MODE_8PSK | rain_20 | 36.57 | 0.0000 |
| BB-3cm-BA-rain_20 | MODE_QAM16 | rain_20 | 33.56 | 0.0000 |
| BB-3cm-BA-rain_20 | MODE_QAM64_6250 | rain_20 | 29.41 | 0.0000 |
| BB-3cm-BA-rain_20 | MODE_QAM64_12500 | rain_20 | 26.40 | 0.0000 |
| BB-3cm-BA-rain_20 | MODE_QAM256 | rain_20 | 26.40 | 0.0000 |
| BB-3cm-BA-rain_20 | MODE_BPSK_12500 | rain_20 | 26.40 | 0.0000 |
| BB-3cm-BA-rain_20 | MODE_QPSK_12500 | rain_20 | 26.40 | 0.0000 |
| BB-3cm-BA-rain_20 | MODE_8PSK_12500 | rain_20 | 26.40 | 0.0000 |
| BB-3cm-BA-rain_20 | MODE_QAM16_12500 | rain_20 | 26.40 | 0.0000 |
| BB-3cm-BA-rain_50 | MODE_2FSK | rain_50 | 13.02 | 0.0000 |
| BB-3cm-BA-rain_50 | MODE_4FSK | rain_50 | 13.02 | 0.0000 |
| BB-3cm-BA-rain_50 | MODE_8FSK | rain_50 | 13.02 | 0.0000 |
| BB-3cm-BA-rain_50 | MODE_16FSK | rain_50 | 13.02 | 1.0000 |
| BB-3cm-BA-rain_50 | MODE_BPSK | rain_50 | 13.02 | 0.0000 |
| BB-3cm-BA-rain_50 | MODE_QPSK | rain_50 | 13.02 | 0.0000 |
| BB-3cm-BA-rain_50 | MODE_8PSK | rain_50 | 13.02 | 0.0000 |
| BB-3cm-BA-rain_50 | MODE_QAM16 | rain_50 | 10.01 | 1.0000 |
| BB-3cm-BA-rain_50 | MODE_QAM64_6250 | rain_50 | 5.85 | 1.0000 |
| BB-3cm-BA-rain_50 | MODE_QAM64_12500 | rain_50 | 2.84 | 1.0000 |
| BB-3cm-BA-rain_50 | MODE_QAM256 | rain_50 | 2.84 | 1.0000 |
| BB-3cm-BA-rain_50 | MODE_BPSK_12500 | rain_50 | 2.84 | 0.7180 |
| BB-3cm-BA-rain_50 | MODE_QPSK_12500 | rain_50 | 2.84 | 1.0000 |
| BB-3cm-BA-rain_50 | MODE_8PSK_12500 | rain_50 | 2.84 | 1.0000 |
| BB-3cm-BA-rain_50 | MODE_QAM16_12500 | rain_50 | 2.84 | 1.0000 |
| BB-3cm-BA-rain_0 | MODE_2FSK | rain_0 | 47.72 | 0.0000 |
| BB-3cm-BA-rain_0 | MODE_4FSK | rain_0 | 47.72 | 0.0000 |
| BB-3cm-BA-rain_0 | MODE_8FSK | rain_0 | 47.72 | 0.0000 |
| BB-3cm-BA-rain_0 | MODE_16FSK | rain_0 | 47.72 | 0.0000 |
| BB-3cm-BA-rain_0 | MODE_BPSK | rain_0 | 47.72 | 0.0000 |
| BB-3cm-BA-rain_0 | MODE_QPSK | rain_0 | 47.72 | 0.0000 |
| BB-3cm-BA-rain_0 | MODE_8PSK | rain_0 | 47.72 | 0.0000 |
| BB-3cm-BA-rain_0 | MODE_QAM16 | rain_0 | 44.71 | 0.0000 |
| BB-3cm-BA-rain_0 | MODE_QAM64_6250 | rain_0 | 40.56 | 0.0000 |
| BB-3cm-BA-rain_0 | MODE_QAM64_12500 | rain_0 | 37.55 | 0.0000 |
| BB-3cm-BA-rain_0 | MODE_QAM256 | rain_0 | 37.55 | 0.0000 |
| BB-3cm-BA-rain_0 | MODE_BPSK_12500 | rain_0 | 37.55 | 0.0000 |
| BB-3cm-BA-rain_0 | MODE_QPSK_12500 | rain_0 | 37.55 | 0.0000 |
| BB-3cm-BA-rain_0 | MODE_8PSK_12500 | rain_0 | 37.55 | 0.0000 |
| BB-3cm-BA-rain_0 | MODE_QAM16_12500 | rain_0 | 37.55 | 0.0000 |

## End to end

Handheld 1 -> A -> B -> Handheld 2 and back, FX.25 64-byte, 2 m
Forward ok 1000 / 1000 FER 0.0000. Reverse ok 1000 / 1000 FER 0.0000.

## Fixed-mode IQ runs

Frames per completed point: 1000

| Link | Protocol | Mode | Payload | Fade | SNR dB | FER | Goodput bit/s | Wrong payload as good |
|---|---|---|---:|---|---:|---:|---:|---:|
| HHSTA-2m-4km | ax25 | MODE_16FSK | 64 | none | 61.02 | 0.0000 | 3583.6 | 0 |
| HHSTA-2m-4km | ax25 | MODE_8FSK | 64 | none | 61.02 | 0.0000 | 2687.7 | 0 |
| HHSTA-2m-4km | ax25 | MODE_16FSK | 64 | rayleigh | 61.02 | 0.1550 | 3028.3 | 0 |
| HHSTA-2m-4km | ax25 | MODE_16FSK | 64 | rician10 | 61.02 | 0.0000 | 3583.4 | 0 |
| HHSTA-2m-4km | ax25 | MODE_8FSK | 64 | rician10 | 61.02 | 0.0000 | 2687.4 | 0 |
| HHSTA-2m-4km | ax25 | MODE_16FSK | 64 | rician3 | 61.02 | 0.0160 | 3525.5 | 0 |
| HHSTA-2m-4km | ax25 | MODE_8FSK | 64 | rician3 | 61.02 | 0.0040 | 2677.4 | 0 |
| HHSTA-2m-4km | ax25 | MODE_8FSK | 64 | rayleigh | 61.02 | 0.0590 | 2529.3 | 0 |
| HHSTA-2m-4km | ax25 | MODE_4FSK | 64 | none | 61.02 | 0.0000 | 1791.7 | 0 |
| HHSTA-2m-4km | ax25 | MODE_4FSK | 64 | rician10 | 61.02 | 0.0000 | 1791.8 | 0 |
| HHSTA-2m-4km | ax25 | MODE_4FSK | 64 | rician3 | 61.02 | 0.0080 | 1777.5 | 0 |
| HHSTA-2m-4km | ax25 | MODE_4FSK | 64 | rayleigh | 61.02 | 0.0620 | 1680.6 | 0 |
| HHSTA-2m-4km | ax25 | MODE_2FSK | 64 | none | 61.02 | 0.0000 | 895.9 | 0 |
| HHSTA-2m-4km | ax25 | MODE_8PSK | 64 | none | 61.02 | 0.0000 | 2389.8 | 0 |
| HHSTA-2m-4km | ax25 | MODE_QPSK | 64 | none | 61.02 | 0.0000 | 1593.0 | 0 |
| HHSTA-2m-4km | ax25 | MODE_2FSK | 64 | rician10 | 61.02 | 0.0000 | 896.0 | 0 |
| HHSTA-2m-4km | ax25 | MODE_QAM16 | 64 | none | 58.01 | 0.0000 | 6373.5 | 0 |
| HHSTA-2m-4km | ax25 | MODE_2FSK | 64 | rayleigh | 61.02 | 0.0720 | 831.2 | 0 |
| HHSTA-2m-4km | ax25 | MODE_2FSK | 64 | rician3 | 61.02 | 0.0060 | 890.6 | 0 |
| HHSTA-2m-4km | ax25 | MODE_8PSK | 64 | rician10 | 61.02 | 0.0000 | 2389.9 | 0 |
| HHSTA-2m-4km | ax25 | MODE_8PSK | 64 | rayleigh | 61.02 | 0.7710 | 547.4 | 176 |
| HHSTA-2m-4km | ax25 | MODE_8PSK | 64 | rician3 | 61.02 | 0.1310 | 2076.7 | 0 |
| HHSTA-2m-4km | ax25 | MODE_QAM64_6250 | 64 | none | 53.85 | 0.0000 | 24896.7 | 0 |
| HHSTA-2m-4km | ax25 | MODE_QPSK | 64 | rician10 | 61.02 | 0.0000 | 1593.2 | 0 |
| HHSTA-2m-4km | ax25 | MODE_QAM16 | 64 | rician10 | 58.01 | 0.0000 | 6373.1 | 0 |
| HHSTA-2m-4km | ax25 | MODE_QAM64_6250 | 64 | rician3 | 53.85 | 0.2900 | 17675.8 | 0 |
| HHSTA-2m-4km | ax25 | MODE_QPSK | 64 | rayleigh | 61.02 | 0.5940 | 646.9 | 0 |
| HHSTA-2m-4km | ax25 | MODE_QPSK | 64 | rician3 | 61.02 | 0.0680 | 1485.0 | 0 |
| HHSTA-2m-4km | ax25 | MODE_QAM64_6250 | 64 | rician10 | 53.85 | 0.0100 | 24649.9 | 0 |
| HHSTA-2m-4km | ax25 | MODE_QAM16 | 64 | rayleigh | 58.01 | 0.8130 | 1191.6 | 0 |
| HHSTA-2m-4km | ax25 | MODE_QAM16 | 64 | rician3 | 58.01 | 0.1630 | 5334.1 | 0 |
| HHSTA-2m-4km | ax25 | MODE_QAM64_6250 | 64 | rayleigh | 53.85 | 0.9090 | 2265.7 | 0 |
| HHSTA-2m-4km | ax25 | MODE_BPSK | 64 | none | 61.02 | 0.0000 | 796.8 | 0 |
| HHSTA-2m-4km | ax25 | MODE_BPSK | 64 | rician3 | 61.02 | 0.0650 | 744.9 | 0 |
| HHSTA-2m-4km | ax25 | MODE_BPSK | 64 | rayleigh | 61.02 | 0.5470 | 360.9 | 0 |
| HHSTA-2m-4km | ax25 | MODE_BPSK | 64 | rician10 | 61.02 | 0.0000 | 796.7 | 0 |
| HHSTA-2m-4km | ax25 | MODE_8FSK | 256 | none | 61.02 | 0.0000 | 3282.0 | 0 |
| HHSTA-2m-4km | ax25 | MODE_16FSK | 256 | none | 61.02 | 0.0000 | 4375.4 | 0 |
| HHSTA-2m-4km | ax25 | MODE_4FSK | 256 | none | 61.02 | 0.0000 | 2187.7 | 0 |
| HHSTA-2m-4km | ax25 | MODE_8FSK | 256 | rician3 | 61.02 | 0.0130 | 3239.0 | 0 |
| HHSTA-2m-4km | ax25 | MODE_8FSK | 256 | rician10 | 61.02 | 0.0000 | 3281.9 | 0 |
| HHSTA-2m-4km | ax25 | MODE_8FSK | 256 | rayleigh | 61.02 | 0.1930 | 2648.4 | 0 |
| HHSTA-2m-4km | ax25 | MODE_16FSK | 256 | rician10 | 61.02 | 0.0000 | 4375.8 | 0 |
| HHSTA-2m-4km | ax25 | MODE_16FSK | 256 | rician3 | 61.02 | 0.0530 | 4143.5 | 0 |
| HHSTA-2m-4km | ax25 | MODE_16FSK | 256 | rayleigh | 61.02 | 0.4000 | 2625.6 | 0 |
| HHSTA-2m-4km | ax25 | MODE_4FSK | 256 | rician3 | 61.02 | 0.0140 | 2157.4 | 0 |
| HHSTA-2m-4km | ax25 | MODE_4FSK | 256 | rician10 | 61.02 | 0.0000 | 2187.9 | 0 |
| HHSTA-2m-4km | ax25 | MODE_4FSK | 256 | rayleigh | 61.02 | 0.2590 | 1621.1 | 0 |
| HHSTA-2m-4km | ax25 | MODE_2FSK | 256 | none | 61.02 | 0.0000 | 1093.9 | 0 |
| HHSTA-2m-4km | ax25 | MODE_QAM16 | 256 | none | 58.01 | 0.0000 | 7779.9 | 0 |
| HHSTA-2m-4km | ax25 | MODE_2FSK | 256 | rician10 | 61.02 | 0.0000 | 1093.9 | 0 |
| HHSTA-2m-4km | ax25 | MODE_8PSK | 256 | none | 61.02 | 0.0000 | 2917.2 | 0 |
| HHSTA-2m-4km | ax25 | MODE_2FSK | 256 | rician3 | 61.02 | 0.0150 | 1077.5 | 0 |
| HHSTA-2m-4km | ax25 | MODE_QPSK | 256 | none | 61.02 | 0.0000 | 1945.2 | 0 |
| HHSTA-2m-4km | ax25 | MODE_8PSK | 256 | rician10 | 61.02 | 0.0000 | 2917.6 | 0 |
| HHSTA-2m-4km | ax25 | MODE_2FSK | 256 | rayleigh | 61.02 | 0.1700 | 908.0 | 0 |
| HHSTA-2m-4km | ax25 | MODE_8PSK | 256 | rayleigh | 61.02 | 0.9530 | 137.1 | 0 |
| HHSTA-2m-4km | ax25 | MODE_8PSK | 256 | rician3 | 61.02 | 0.2990 | 2045.2 | 0 |
| HHSTA-2m-4km | ax25 | MODE_QAM64_6250 | 256 | none | 53.85 | 0.0000 | 30392.3 | 0 |
| HHSTA-2m-4km | ax25 | MODE_QAM64_6250 | 256 | rician10 | 53.85 | 0.0100 | 30083.5 | 0 |
| HHSTA-2m-4km | ax25 | MODE_QAM64_6250 | 256 | rayleigh | 53.85 | 0.9750 | 759.8 | 0 |
| HHSTA-2m-4km | ax25 | MODE_QAM64_6250 | 256 | rician3 | 53.85 | 0.4260 | 17443.8 | 0 |
| HHSTA-2m-4km | ax25 | MODE_QPSK | 256 | rician3 | 61.02 | 0.1840 | 1587.2 | 0 |
| HHSTA-2m-4km | ax25 | MODE_QPSK | 256 | rayleigh | 61.02 | 0.8960 | 202.3 | 0 |
| HHSTA-2m-4km | ax25 | MODE_QPSK | 256 | rician10 | 61.02 | 0.0000 | 1944.9 | 0 |
| HHSTA-2m-4km | ax25 | MODE_QAM16 | 256 | rician10 | 58.01 | 0.0010 | 7771.5 | 0 |
| HHSTA-2m-4km | ax25 | MODE_QAM16 | 256 | rayleigh | 58.01 | 0.9600 | 311.2 | 0 |
| HHSTA-2m-4km | ax25 | MODE_QAM16 | 256 | rician3 | 58.01 | 0.3320 | 5197.0 | 0 |
| HHSTA-2m-4km | fx25 | MODE_2FSK | 64 | none | 61.02 | 0.0000 | 455.5 | 0 |
| HHSTA-2m-4km | fx25 | MODE_2FSK | 64 | rician10 | 61.02 | 0.0000 | 455.5 | 0 |
| HHSTA-2m-4km | fx25 | MODE_4FSK | 64 | none | 61.02 | 0.0000 | 911.0 | 0 |
| HHSTA-2m-4km | fx25 | MODE_8FSK | 64 | none | 61.02 | 0.0000 | 1366.5 | 0 |
| HHSTA-2m-4km | fx25 | MODE_16FSK | 64 | none | 61.02 | 0.0000 | 1822.0 | 0 |
| HHSTA-2m-4km | fx25 | MODE_8FSK | 64 | rician3 | 61.02 | 0.0000 | 1366.5 | 0 |
| HHSTA-2m-4km | fx25 | MODE_8FSK | 64 | rician10 | 61.02 | 0.0000 | 1366.5 | 0 |
| HHSTA-2m-4km | fx25 | MODE_8FSK | 64 | rayleigh | 61.02 | 0.0000 | 1366.5 | 0 |
| HHSTA-2m-4km | fx25 | MODE_4FSK | 64 | rician10 | 61.02 | 0.0000 | 911.0 | 0 |
| HHSTA-2m-4km | fx25 | MODE_16FSK | 64 | rician10 | 61.02 | 0.0000 | 1822.0 | 0 |
| HHSTA-2m-4km | fx25 | MODE_4FSK | 64 | rician3 | 61.02 | 0.0000 | 911.0 | 0 |
| HHSTA-2m-4km | fx25 | MODE_2FSK | 64 | rician3 | 61.02 | 0.0000 | 455.5 | 0 |
| HHSTA-2m-4km | fx25 | MODE_4FSK | 64 | rayleigh | 61.02 | 0.0000 | 911.0 | 0 |
| HHSTA-2m-4km | fx25 | MODE_16FSK | 64 | rician3 | 61.02 | 0.0000 | 1822.0 | 0 |
| HHSTA-2m-4km | fx25 | MODE_16FSK | 64 | rayleigh | 61.02 | 0.0000 | 1822.0 | 0 |
| HHSTA-2m-4km | ax25 | MODE_BPSK | 256 | none | 61.02 | 0.0000 | 972.4 | 0 |
| HHSTA-2m-4km | fx25 | MODE_2FSK | 64 | rayleigh | 61.02 | 0.0000 | 455.5 | 0 |
| HHSTA-2m-4km | fx25 | MODE_QAM16 | 64 | none | 58.01 | 0.0000 | 3239.7 | 0 |
| HHSTA-2m-4km | fx25 | MODE_8PSK | 64 | none | 61.02 | 0.0000 | 1214.9 | 0 |
| HHSTA-2m-4km | fx25 | MODE_QPSK | 64 | none | 61.02 | 0.0000 | 809.9 | 0 |
| HHSTA-2m-4km | fx25 | MODE_8PSK | 64 | rician10 | 61.02 | 0.0000 | 1214.9 | 0 |
| HHSTA-2m-4km | fx25 | MODE_8PSK | 64 | rician3 | 61.02 | 0.1850 | 990.1 | 0 |
| HHSTA-2m-4km | fx25 | MODE_8PSK | 64 | rayleigh | 61.02 | 0.8140 | 226.0 | 0 |
| HHSTA-2m-4km | ax25 | MODE_BPSK | 256 | rician10 | 61.02 | 0.0000 | 972.5 | 0 |
| HHSTA-2m-4km | fx25 | MODE_QPSK | 64 | rician10 | 61.02 | 0.0000 | 809.9 | 0 |
| HHSTA-2m-4km | ax25 | MODE_BPSK | 256 | rician3 | 61.02 | 0.1820 | 795.5 | 0 |
| HHSTA-2m-4km | ax25 | MODE_BPSK | 256 | rayleigh | 61.02 | 0.8970 | 100.2 | 0 |
| HHSTA-2m-4km | fx25 | MODE_QPSK | 64 | rayleigh | 61.02 | 0.5840 | 336.9 | 0 |
| HHSTA-2m-4km | fx25 | MODE_QPSK | 64 | rician3 | 61.02 | 0.0830 | 742.7 | 0 |
| HHSTA-2m-4km | fx25 | MODE_QAM16 | 64 | rician10 | 58.01 | 0.0020 | 3233.2 | 0 |
| HHSTA-2m-4km | fx25 | MODE_QAM64_6250 | 64 | none | 53.85 | 0.0000 | 12654.9 | 0 |
| HHSTA-2m-4km | fx25 | MODE_QAM16 | 64 | rician3 | 58.01 | 0.1200 | 2850.9 | 0 |
| HHSTA-2m-4km | fx25 | MODE_QAM64_6250 | 64 | rician10 | 53.85 | 0.0010 | 12642.3 | 0 |
| HHSTA-2m-4km | fx25 | MODE_QAM64_6250 | 64 | rician3 | 53.85 | 0.2800 | 9111.5 | 0 |
| HHSTA-2m-4km | fx25 | MODE_QAM16 | 64 | rayleigh | 58.01 | 0.7200 | 907.1 | 0 |
| HHSTA-2m-4km | fx25 | MODE_QAM64_6250 | 64 | rayleigh | 53.85 | 0.7870 | 2695.5 | 0 |
| HHSTA-2m-4km | fx25 | MODE_BPSK | 64 | none | 61.02 | 0.0000 | 405.0 | 0 |
| HHSTA-2m-4km | fx25 | MODE_BPSK | 64 | rician10 | 61.02 | 0.0000 | 405.0 | 0 |
| HHSTA-2m-4km | fx25 | MODE_BPSK | 64 | rician3 | 61.02 | 0.0490 | 385.1 | 0 |
| HHSTA-2m-4km | fx25 | MODE_BPSK | 64 | rayleigh | 61.02 | 0.4380 | 227.6 | 0 |
| HHSTA-2m-4km | fx25 | MODE_4FSK | 256 | none | 61.02 | 0.0000 | 1671.3 | 0 |
| HHSTA-2m-4km | fx25 | MODE_8FSK | 256 | none | 61.02 | 0.0000 | 2507.0 | 0 |
| HHSTA-2m-4km | fx25 | MODE_16FSK | 256 | none | 61.02 | 0.0000 | 3342.7 | 0 |
| HHSTA-2m-4km | fx25 | MODE_8FSK | 256 | rician3 | 61.02 | 0.0000 | 2507.0 | 0 |
| HHSTA-2m-4km | fx25 | MODE_8FSK | 256 | rician10 | 61.02 | 0.0000 | 2507.0 | 0 |
| HHSTA-2m-4km | fx25 | MODE_8FSK | 256 | rayleigh | 61.02 | 0.0000 | 2507.0 | 0 |
| HHSTA-2m-4km | fx25 | MODE_4FSK | 256 | rician10 | 61.02 | 0.0000 | 1671.3 | 0 |
| HHSTA-2m-4km | fx25 | MODE_4FSK | 256 | rayleigh | 61.02 | 0.0000 | 1671.3 | 0 |
| HHSTA-2m-4km | fx25 | MODE_16FSK | 256 | rician3 | 61.02 | 0.0000 | 3342.7 | 0 |
| HHSTA-2m-4km | fx25 | MODE_16FSK | 256 | rician10 | 61.02 | 0.0000 | 3342.7 | 0 |
| HHSTA-2m-4km | fx25 | MODE_16FSK | 256 | rayleigh | 61.02 | 0.0000 | 3342.7 | 0 |
| HHSTA-2m-4km | fx25 | MODE_4FSK | 256 | rician3 | 61.02 | 0.0000 | 1671.3 | 0 |
| HHSTA-2m-4km | fx25 | MODE_2FSK | 256 | none | 61.02 | 0.0000 | 835.7 | 0 |
| HHSTA-2m-4km | fx25 | MODE_2FSK | 256 | rician10 | 61.02 | 0.0000 | 835.7 | 0 |
| HHSTA-2m-4km | fx25 | MODE_2FSK | 256 | rician3 | 61.02 | 0.0000 | 835.7 | 0 |
| HHSTA-2m-4km | fx25 | MODE_QAM16 | 256 | none | 58.01 | 0.0000 | 5943.0 | 0 |
| HHSTA-2m-4km | fx25 | MODE_8PSK | 256 | none | 61.02 | 0.0000 | 2228.6 | 0 |
| HHSTA-2m-4km | fx25 | MODE_2FSK | 256 | rayleigh | 61.02 | 0.0000 | 835.7 | 0 |
| HHSTA-2m-4km | fx25 | MODE_8PSK | 256 | rician3 | 61.02 | 0.7330 | 595.0 | 0 |
| HHSTA-2m-4km | fx25 | MODE_8PSK | 256 | rician10 | 61.02 | 0.0000 | 2228.6 | 0 |
| HHSTA-2m-4km | fx25 | MODE_8PSK | 256 | rayleigh | 61.02 | 0.9760 | 53.5 | 0 |
| HHSTA-2m-4km | fx25 | MODE_QPSK | 256 | none | 61.02 | 0.0000 | 1485.8 | 0 |
| HHSTA-2m-4km | il2p | MODE_2FSK | 64 | none | 61.02 | 0.0000 | 876.6 | 0 |
| HHSTA-2m-4km | il2p | MODE_2FSK | 64 | rician10 | 61.02 | 0.0000 | 876.6 | 0 |
| HHSTA-2m-4km | fx25 | MODE_QAM64_6250 | 256 | none | 53.85 | 0.0000 | 23215.0 | 0 |
| HHSTA-2m-4km | fx25 | MODE_QPSK | 256 | rician10 | 61.02 | 0.0000 | 1485.8 | 0 |
| HHSTA-2m-4km | il2p | MODE_4FSK | 64 | none | 61.02 | 0.0000 | 1753.3 | 0 |
| HHSTA-2m-4km | fx25 | MODE_QPSK | 256 | rician3 | 61.02 | 0.5590 | 655.2 | 0 |
| HHSTA-2m-4km | fx25 | MODE_QAM64_6250 | 256 | rician10 | 53.85 | 0.0000 | 23215.0 | 0 |
| HHSTA-2m-4km | fx25 | MODE_QAM64_6250 | 256 | rician3 | 53.85 | 0.5150 | 11259.3 | 0 |
| HHSTA-2m-4km | fx25 | MODE_QAM64_6250 | 256 | rayleigh | 53.85 | 0.9650 | 812.5 | 0 |
| HHSTA-2m-4km | il2p | MODE_2FSK | 64 | rician3 | 61.02 | 0.0000 | 876.6 | 0 |
| HHSTA-2m-4km | fx25 | MODE_QAM16 | 256 | rician3 | 58.01 | 0.6120 | 2305.9 | 0 |
| HHSTA-2m-4km | fx25 | MODE_QPSK | 256 | rayleigh | 61.02 | 0.9380 | 92.1 | 0 |
| HHSTA-2m-4km | il2p | MODE_2FSK | 64 | rayleigh | 61.02 | 0.0020 | 874.9 | 2 |
| HHSTA-2m-4km | fx25 | MODE_QAM16 | 256 | rayleigh | 58.01 | 0.9490 | 303.1 | 0 |
| HHSTA-2m-4km | il2p | MODE_4FSK | 64 | rician10 | 61.02 | 0.0000 | 1753.3 | 0 |
| HHSTA-2m-4km | il2p | MODE_8FSK | 64 | none | 61.02 | 0.0000 | 2629.9 | 0 |
| HHSTA-2m-4km | il2p | MODE_16FSK | 64 | none | 61.02 | 0.0000 | 3506.5 | 0 |
| HHSTA-2m-4km | il2p | MODE_4FSK | 64 | rician3 | 61.02 | 0.0010 | 1751.5 | 1 |
| HHSTA-2m-4km | fx25 | MODE_QAM16 | 256 | rician10 | 58.01 | 0.0080 | 5895.5 | 0 |
| HHSTA-2m-4km | il2p | MODE_4FSK | 64 | rayleigh | 61.02 | 0.0160 | 1725.2 | 16 |
| HHSTA-2m-4km | il2p | MODE_16FSK | 64 | rician10 | 61.02 | 0.0000 | 3506.5 | 0 |
| HHSTA-2m-4km | il2p | MODE_8FSK | 64 | rician10 | 61.02 | 0.0000 | 2629.9 | 0 |
| HHSTA-2m-4km | il2p | MODE_8FSK | 64 | rayleigh | 61.02 | 0.1020 | 2361.7 | 298 |
| HHSTA-2m-4km | il2p | MODE_8FSK | 64 | rician3 | 61.02 | 0.0000 | 2629.9 | 0 |
| HHSTA-2m-4km | il2p | MODE_16FSK | 64 | rician3 | 61.02 | 0.0320 | 3394.3 | 122 |
| HHSTA-2m-4km | il2p | MODE_16FSK | 64 | rayleigh | 61.02 | 0.2940 | 2475.6 | 554 |
| HHSTA-2m-4km | il2p | MODE_8PSK | 64 | none | 61.02 | 0.0000 | 2338.6 | 0 |
| HHSTA-2m-4km | il2p | MODE_8PSK | 64 | rician10 | 61.02 | 0.0000 | 2338.6 | 0 |
| HHSTA-2m-4km | il2p | MODE_8PSK | 64 | rician3 | 61.02 | 0.4930 | 1185.7 | 493 |
| HHSTA-2m-4km | il2p | MODE_8PSK | 64 | rayleigh | 61.02 | 0.9160 | 196.4 | 999 |
| HHSTA-2m-4km | il2p | MODE_QPSK | 64 | none | 61.02 | 0.0000 | 1559.0 | 0 |
| HHSTA-2m-4km | il2p | MODE_QPSK | 64 | rician3 | 61.02 | 0.2080 | 1234.8 | 755 |
| HHSTA-2m-4km | il2p | MODE_QPSK | 64 | rician10 | 61.02 | 0.0000 | 1559.0 | 0 |
| HHSTA-2m-4km | il2p | MODE_QPSK | 64 | rayleigh | 61.02 | 0.8510 | 232.3 | 959 |
| HHSTA-2m-4km | il2p | MODE_QAM16 | 64 | none | 58.01 | 0.0000 | 6236.2 | 0 |
| HHSTA-2m-4km | il2p | MODE_QAM64_6250 | 64 | none | 53.85 | 0.0000 | 24360.2 | 0 |
| HHSTA-2m-4km | il2p | MODE_QAM16 | 64 | rician10 | 58.01 | 0.0130 | 6155.1 | 13 |
| HHSTA-2m-4km | il2p | MODE_QAM64_6250 | 64 | rician10 | 53.85 | 0.0130 | 24043.5 | 13 |
| HHSTA-2m-4km | il2p | MODE_QAM16 | 64 | rician3 | 58.01 | 0.3720 | 3916.3 | 405 |
| HHSTA-2m-4km | il2p | MODE_QAM64_6250 | 64 | rician3 | 53.85 | 0.3750 | 15225.1 | 918 |
| HHSTA-2m-4km | il2p | MODE_QAM16 | 64 | rayleigh | 58.01 | 0.9100 | 561.3 | 982 |
| HHSTA-2m-4km | il2p | MODE_QAM64_6250 | 64 | rayleigh | 53.85 | 0.9050 | 2314.2 | 1000 |
| HHSTA-2m-4km | il2p | MODE_BPSK | 64 | none | 61.02 | 0.0000 | 779.5 | 0 |
| HHSTA-2m-4km | il2p | MODE_BPSK | 64 | rician3 | 61.02 | 0.2090 | 616.6 | 981 |
| HHSTA-2m-4km | fx25 | MODE_BPSK | 256 | none | 61.02 | 0.0000 | 742.9 | 0 |
| HHSTA-2m-4km | il2p | MODE_BPSK | 64 | rician10 | 61.02 | 0.0000 | 779.5 | 0 |
| HHSTA-2m-4km | il2p | MODE_BPSK | 64 | rayleigh | 61.02 | 0.8250 | 136.4 | 932 |
| HHSTA-2m-4km | il2p | MODE_4FSK | 256 | none | 61.02 | 0.0000 | 2136.2 | 0 |
| HHSTA-2m-4km | il2p | MODE_8FSK | 256 | none | 61.02 | 0.0000 | 3204.4 | 0 |
| HHSTA-2m-4km | il2p | MODE_16FSK | 256 | none | 61.02 | 0.0000 | 4272.5 | 0 |
| HHSTA-2m-4km | il2p | MODE_4FSK | 256 | rician10 | 61.02 | 0.0000 | 2136.2 | 0 |
| HHSTA-2m-4km | il2p | MODE_4FSK | 256 | rician3 | 61.02 | 0.0000 | 2136.2 | 0 |
| HHSTA-2m-4km | il2p | MODE_8FSK | 256 | rician10 | 61.02 | 0.0000 | 3204.4 | 0 |
| HHSTA-2m-4km | il2p | MODE_8FSK | 256 | rayleigh | 61.02 | 0.0210 | 3137.1 | 21 |
| HHSTA-2m-4km | il2p | MODE_8FSK | 256 | rician3 | 61.02 | 0.0040 | 3191.5 | 4 |
| HHSTA-2m-4km | fx25 | MODE_BPSK | 256 | rician3 | 61.02 | 0.5580 | 328.4 | 0 |
| HHSTA-2m-4km | il2p | MODE_4FSK | 256 | rayleigh | 61.02 | 0.0060 | 2123.4 | 6 |
| HHSTA-2m-4km | fx25 | MODE_BPSK | 256 | rician10 | 61.02 | 0.0000 | 742.9 | 0 |
| HHSTA-2m-4km | il2p | MODE_16FSK | 256 | rician10 | 61.02 | 0.0000 | 4272.5 | 0 |
| HHSTA-2m-4km | il2p | MODE_16FSK | 256 | rician3 | 61.02 | 0.0240 | 4169.9 | 24 |
| HHSTA-2m-4km | fx25 | MODE_BPSK | 256 | rayleigh | 61.02 | 0.9170 | 61.7 | 0 |
| HHSTA-2m-4km | il2p | MODE_16FSK | 256 | rayleigh | 61.02 | 0.3320 | 2854.0 | 332 |
| HHSTA-2m-4km | il2p | MODE_2FSK | 256 | none | 61.02 | 0.0000 | 1068.1 | 0 |
| HHSTA-2m-4km | il2p | MODE_2FSK | 256 | rician10 | 61.02 | 0.0000 | 1068.1 | 0 |
| HHSTA-2m-4km | il2p | MODE_2FSK | 256 | rayleigh | 61.02 | 0.0000 | 1068.1 | 0 |
| HHSTA-2m-4km | il2p | MODE_2FSK | 256 | rician3 | 61.02 | 0.0000 | 1068.1 | 0 |
| HHSTA-2m-4km | il2p | MODE_8PSK | 256 | none | 61.02 | 0.0000 | 2848.6 | 0 |
| HHSTA-2m-4km | il2p | MODE_QAM16 | 256 | none | 58.01 | 0.0000 | 7596.3 | 0 |
| HHSTA-2m-4km | il2p | MODE_QPSK | 256 | none | 61.02 | 0.0000 | 1899.1 | 0 |
| HHSTA-2m-4km | il2p | MODE_8PSK | 256 | rician10 | 61.02 | 0.0080 | 2825.8 | 8 |
| HHSTA-2m-4km | il2p | MODE_8PSK | 256 | rician3 | 61.02 | 0.5640 | 1242.0 | 617 |
| HHSTA-2m-4km | il2p | MODE_8PSK | 256 | rayleigh | 61.02 | 0.9710 | 82.6 | 998 |
| HHSTA-2m-4km | il2p | MODE_QAM64_6250 | 256 | none | 53.85 | 0.0000 | 29673.2 | 0 |
| HHSTA-2m-4km | il2p | MODE_QAM16 | 256 | rician10 | 58.01 | 0.0010 | 7588.7 | 1 |
| HHSTA-2m-4km | il2p | MODE_QAM16 | 256 | rician3 | 58.01 | 0.4150 | 4443.9 | 1000 |
| HHSTA-2m-4km | il2p | MODE_QAM16 | 256 | rayleigh | 58.01 | 0.9490 | 387.4 | 980 |
| HHSTA-2m-4km | il2p | MODE_QAM64_6250 | 256 | rician10 | 53.85 | 0.0190 | 29109.5 | 19 |
| HHSTA-70cm-4km | ax25 | MODE_2FSK | 64 | none | 61.29 | 0.0000 | 895.9 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_4FSK | 64 | none | 61.29 | 0.0000 | 1792.1 | 0 |
| HHSTA-2m-4km | il2p | MODE_QPSK | 256 | rician10 | 61.02 | 0.0000 | 1899.1 | 0 |
| HHSTA-2m-4km | il2p | MODE_QPSK | 256 | rician3 | 61.02 | 0.3570 | 1221.1 | 905 |
| HHSTA-70cm-4km | ax25 | MODE_4FSK | 64 | rician10 | 61.29 | 0.0000 | 1791.8 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_2FSK | 64 | rician10 | 61.29 | 0.0000 | 895.9 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_4FSK | 64 | rician3 | 61.29 | 0.0100 | 1774.1 | 0 |
| HHSTA-2m-4km | il2p | MODE_QPSK | 256 | rayleigh | 61.02 | 0.9520 | 91.2 | 963 |
| HHSTA-70cm-4km | ax25 | MODE_2FSK | 64 | rician3 | 61.29 | 0.0050 | 891.2 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_8FSK | 64 | none | 61.29 | 0.0000 | 2687.2 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_2FSK | 64 | rayleigh | 61.29 | 0.0550 | 846.7 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_4FSK | 64 | rayleigh | 61.29 | 0.1010 | 1611.0 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_8FSK | 64 | rician10 | 61.29 | 0.0000 | 2687.5 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_16FSK | 64 | none | 61.29 | 0.0000 | 3583.3 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_16FSK | 64 | rician10 | 61.29 | 0.0000 | 3583.6 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_8FSK | 64 | rician3 | 61.29 | 0.0090 | 2663.5 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_8FSK | 64 | rayleigh | 61.29 | 0.0700 | 2499.6 | 0 |
| HHSTA-2m-4km | il2p | MODE_QAM64_6250 | 256 | rician3 | 53.85 | 0.4870 | 15222.4 | 515 |
| HHSTA-2m-4km | il2p | MODE_QAM64_6250 | 256 | rayleigh | 53.85 | 0.9710 | 860.5 | 996 |
| HHSTA-70cm-4km | ax25 | MODE_16FSK | 64 | rayleigh | 61.29 | 0.1950 | 2885.3 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_16FSK | 64 | rician3 | 61.29 | 0.0130 | 3536.7 | 0 |
| HHSTA-2m-4km | il2p | MODE_BPSK | 256 | none | 61.02 | 0.0000 | 949.5 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_8PSK | 64 | none | 61.29 | 0.0000 | 2390.2 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_8PSK | 64 | rayleigh | 61.29 | 0.7210 | 666.8 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_8PSK | 64 | rician10 | 61.29 | 0.0000 | 2389.6 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_8PSK | 64 | rician3 | 61.29 | 0.1580 | 2012.2 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_QPSK | 64 | none | 61.29 | 0.0000 | 1593.4 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_QAM16 | 64 | none | 58.28 | 0.0000 | 6373.4 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_QPSK | 64 | rician10 | 61.29 | 0.0000 | 1593.6 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_QPSK | 64 | rayleigh | 61.29 | 0.5670 | 690.0 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_QPSK | 64 | rician3 | 61.29 | 0.0740 | 1475.4 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_QAM64_6250 | 64 | none | 54.12 | 0.0000 | 24898.8 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_QAM16 | 64 | rician10 | 58.28 | 0.0010 | 6366.3 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_QAM16 | 64 | rician3 | 58.28 | 0.2240 | 4945.5 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_QAM16 | 64 | rayleigh | 58.28 | 0.8150 | 1178.9 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_QAM64_6250 | 64 | rician10 | 54.12 | 0.0140 | 24547.2 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_QAM64_6250 | 64 | rician3 | 54.12 | 0.3370 | 16505.1 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_QAM64_12500 | 64 | none | 51.11 | 0.0000 | 49781.8 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_QAM64_12500 | 64 | rician10 | 51.11 | 0.0010 | 49744.0 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_QAM64_6250 | 64 | rayleigh | 54.12 | 0.9260 | 1842.2 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_QAM64_12500 | 64 | rician3 | 51.11 | 0.2060 | 39540.6 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_QAM256 | 64 | rician10 | 51.11 | 0.0250 | 64733.6 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_QAM256 | 64 | none | 51.11 | 0.0000 | 66392.1 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_BPSK | 64 | none | 61.29 | 0.0000 | 796.7 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_QAM256 | 64 | rayleigh | 51.11 | 0.9740 | 1726.0 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_QAM64_12500 | 64 | rayleigh | 51.11 | 0.7350 | 13194.6 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_QAM256 | 64 | rician3 | 51.11 | 0.8370 | 10819.3 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_BPSK | 64 | rician10 | 61.29 | 0.0000 | 796.6 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_BPSK | 64 | rician3 | 61.29 | 0.0560 | 752.0 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_BPSK | 64 | rayleigh | 61.29 | 0.5360 | 369.6 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_8PSK_12500 | 64 | none | 51.11 | 0.0000 | 24894.6 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_8PSK_12500 | 64 | rician10 | 51.11 | 0.0000 | 24890.9 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_QAM16_12500 | 64 | none | 51.11 | 0.0000 | 33194.3 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_8PSK_12500 | 64 | rayleigh | 51.11 | 0.1190 | 21936.8 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_8PSK_12500 | 64 | rician3 | 51.11 | 0.0220 | 24349.1 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_QPSK_12500 | 64 | none | 51.11 | 0.0000 | 16595.3 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_QPSK_12500 | 64 | rayleigh | 51.11 | 0.0510 | 15749.9 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_QPSK_12500 | 64 | rician10 | 51.11 | 0.0000 | 16599.1 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_QPSK_12500 | 64 | rician3 | 51.11 | 0.0030 | 16547.4 | 0 |
| HHSTA-2m-4km | il2p | MODE_BPSK | 256 | rician10 | 61.02 | 0.0000 | 949.5 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_QAM16_12500 | 64 | rician10 | 51.11 | 0.0000 | 33196.2 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_QAM16_12500 | 64 | rician3 | 51.11 | 0.0310 | 32167.6 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_QAM16_12500 | 64 | rayleigh | 51.11 | 0.3010 | 23198.5 | 0 |
| HHSTA-2m-4km | il2p | MODE_BPSK | 256 | rician3 | 61.02 | 0.3190 | 646.6 | 319 |
| HHSTA-70cm-4km | ax25 | MODE_BPSK_12500 | 64 | none | 51.11 | 0.0000 | 8298.5 | 0 |
| HHSTA-2m-4km | il2p | MODE_BPSK | 256 | rayleigh | 61.02 | 0.9390 | 57.9 | 968 |
| HHSTA-70cm-4km | ax25 | MODE_BPSK_12500 | 64 | rician3 | 51.11 | 0.0050 | 8256.3 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_BPSK_12500 | 64 | rayleigh | 51.11 | 0.0640 | 7767.2 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_BPSK_12500 | 64 | rician10 | 51.11 | 0.0000 | 8298.7 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_4FSK | 256 | none | 61.29 | 0.0000 | 2188.0 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_16FSK | 256 | none | 61.29 | 0.0000 | 4375.4 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_8FSK | 256 | none | 61.29 | 0.0000 | 3281.7 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_16FSK | 256 | rician10 | 61.29 | 0.0000 | 4375.9 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_16FSK | 256 | rician3 | 61.29 | 0.0430 | 4187.1 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_8FSK | 256 | rician3 | 61.29 | 0.0110 | 3245.5 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_16FSK | 256 | rayleigh | 61.29 | 0.3710 | 2752.3 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_8FSK | 256 | rician10 | 61.29 | 0.0000 | 3281.8 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_4FSK | 256 | rician10 | 61.29 | 0.0000 | 2187.7 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_8FSK | 256 | rayleigh | 61.29 | 0.2160 | 2572.9 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_4FSK | 256 | rician3 | 61.29 | 0.0220 | 2139.8 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_4FSK | 256 | rayleigh | 61.29 | 0.2300 | 1684.7 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_2FSK | 256 | none | 61.29 | 0.0000 | 1093.8 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_2FSK | 256 | rician10 | 61.29 | 0.0000 | 1094.0 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_2FSK | 256 | rician3 | 61.29 | 0.0230 | 1068.7 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_2FSK | 256 | rayleigh | 61.29 | 0.1850 | 891.6 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_8PSK | 256 | none | 61.29 | 0.0000 | 2917.6 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_QAM16 | 256 | none | 58.28 | 0.0000 | 7779.9 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_8PSK | 256 | rician10 | 61.29 | 0.0000 | 2917.4 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_8PSK | 256 | rician3 | 61.29 | 0.3170 | 1992.6 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_QPSK | 256 | none | 61.29 | 0.0000 | 1945.1 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_8PSK | 256 | rayleigh | 61.29 | 0.9610 | 113.8 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_QAM64_6250 | 256 | none | 54.12 | 0.0000 | 30389.7 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_QAM16 | 256 | rician10 | 58.28 | 0.0080 | 7717.1 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_QAM64_6250 | 256 | rician10 | 54.12 | 0.0100 | 30086.5 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_QAM16 | 256 | rayleigh | 58.28 | 0.9520 | 373.4 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_QAM16 | 256 | rician3 | 58.28 | 0.3240 | 5259.5 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_QPSK | 256 | rician3 | 61.29 | 0.1980 | 1559.7 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_QPSK | 256 | rayleigh | 61.29 | 0.8680 | 256.8 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_QPSK | 256 | rician10 | 61.29 | 0.0000 | 1945.1 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_QAM64_6250 | 256 | rician3 | 54.12 | 0.4940 | 15376.3 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_QAM64_6250 | 256 | rayleigh | 54.12 | 0.9700 | 911.8 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_QAM64_12500 | 256 | none | 51.11 | 0.0000 | 60777.4 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_QAM64_12500 | 256 | rician10 | 51.11 | 0.0000 | 60783.6 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_QAM64_12500 | 256 | rician3 | 51.11 | 0.2640 | 44737.0 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_QAM256 | 256 | none | 51.11 | 0.0000 | 81046.0 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_QAM64_12500 | 256 | rayleigh | 51.11 | 0.7930 | 12580.5 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_QAM256 | 256 | rayleigh | 51.11 | 0.9960 | 324.2 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_QAM256 | 256 | rician10 | 51.11 | 0.0830 | 74314.7 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_QAM256 | 256 | rician3 | 51.11 | 0.6800 | 25932.3 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_BPSK | 256 | none | 61.29 | 0.0000 | 972.5 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_BPSK | 256 | rician3 | 61.29 | 0.1500 | 826.7 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_BPSK | 256 | rayleigh | 61.29 | 0.8960 | 101.1 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_BPSK | 256 | rician10 | 61.29 | 0.0000 | 972.4 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_8PSK_12500 | 256 | none | 51.11 | 0.0000 | 30392.9 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_QAM16_12500 | 256 | none | 51.11 | 0.0000 | 40516.9 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_QPSK_12500 | 256 | none | 51.11 | 0.0000 | 20257.9 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_8PSK_12500 | 256 | rician10 | 51.11 | 0.0000 | 30388.5 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_8PSK_12500 | 256 | rician3 | 51.11 | 0.0320 | 29419.1 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_8PSK_12500 | 256 | rayleigh | 51.11 | 0.1990 | 24343.8 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_QAM16_12500 | 256 | rician10 | 51.11 | 0.0000 | 40523.1 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_2FSK | 64 | none | 61.29 | 0.0000 | 455.5 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_QPSK_12500 | 256 | rician10 | 51.11 | 0.0000 | 20259.8 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_4FSK | 64 | none | 61.29 | 0.0000 | 911.0 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_QPSK_12500 | 256 | rayleigh | 51.11 | 0.1580 | 17057.8 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_QPSK_12500 | 256 | rician3 | 51.11 | 0.0290 | 19672.6 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_QAM16_12500 | 256 | rician3 | 51.11 | 0.0710 | 37643.5 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_4FSK | 64 | rician10 | 61.29 | 0.0000 | 911.0 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_QAM16_12500 | 256 | rayleigh | 51.11 | 1.0000 | 0.0 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_2FSK | 64 | rician10 | 61.29 | 0.0000 | 455.5 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_2FSK | 64 | rician3 | 61.29 | 0.0000 | 455.5 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_8FSK | 64 | none | 61.29 | 0.0000 | 1366.5 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_16FSK | 64 | none | 61.29 | 0.0000 | 1822.0 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_2FSK | 64 | rayleigh | 61.29 | 0.0000 | 455.5 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_4FSK | 64 | rayleigh | 61.29 | 0.0000 | 911.0 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_16FSK | 64 | rician10 | 61.29 | 0.0000 | 1822.0 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_4FSK | 64 | rician3 | 61.29 | 0.0000 | 911.0 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_8FSK | 64 | rayleigh | 61.29 | 0.0000 | 1366.5 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_8FSK | 64 | rician3 | 61.29 | 0.0000 | 1366.5 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_8FSK | 64 | rician10 | 61.29 | 0.0000 | 1366.5 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_16FSK | 64 | rician3 | 61.29 | 0.0000 | 1822.0 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_16FSK | 64 | rayleigh | 61.29 | 0.0010 | 1820.2 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_BPSK_12500 | 256 | none | 51.11 | 0.0000 | 10129.5 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_8PSK | 64 | none | 61.29 | 0.0000 | 1214.9 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_8PSK | 64 | rician10 | 61.29 | 0.0000 | 1214.9 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_QAM16 | 64 | none | 58.28 | 0.0000 | 3239.7 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_8PSK | 64 | rician3 | 61.29 | 0.1750 | 1002.3 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_QPSK | 64 | none | 61.29 | 0.0000 | 809.9 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_8PSK | 64 | rayleigh | 61.29 | 0.8260 | 211.4 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_QPSK | 64 | rician3 | 61.29 | 0.0720 | 751.6 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_BPSK_12500 | 256 | rician10 | 51.11 | 0.0000 | 10130.1 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_QAM64_6250 | 64 | none | 54.12 | 0.0000 | 12654.9 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_QPSK | 64 | rician10 | 61.29 | 0.0000 | 809.9 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_QAM16 | 64 | rician10 | 58.28 | 0.0010 | 3236.4 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_BPSK_12500 | 256 | rician3 | 51.11 | 0.0100 | 10028.0 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_QPSK | 64 | rayleigh | 61.29 | 0.5870 | 334.5 | 0 |
| HHSTA-70cm-4km | ax25 | MODE_BPSK_12500 | 256 | rayleigh | 51.11 | 0.1650 | 8459.0 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_QAM16 | 64 | rician3 | 58.28 | 0.1130 | 2873.6 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_QAM16 | 64 | rayleigh | 58.28 | 0.6890 | 1007.5 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_QAM64_6250 | 64 | rician10 | 54.12 | 0.0040 | 12604.3 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_QAM64_6250 | 64 | rician3 | 54.12 | 0.2290 | 9756.9 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_QAM256 | 64 | none | 51.11 | 0.0000 | 33746.4 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_QAM64_6250 | 64 | rayleigh | 54.12 | 0.7330 | 3378.9 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_QAM64_12500 | 64 | rician3 | 51.11 | 0.0590 | 23816.6 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_QAM256 | 64 | rician3 | 51.11 | 0.3650 | 21428.9 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_QAM64_12500 | 64 | none | 51.11 | 0.0000 | 25309.8 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_QAM64_12500 | 64 | rician10 | 51.11 | 0.0000 | 25309.8 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_QAM64_12500 | 64 | rayleigh | 51.11 | 0.4940 | 12806.8 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_QAM256 | 64 | rayleigh | 51.11 | 0.9590 | 1383.6 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_QAM256 | 64 | rician10 | 51.11 | 0.0020 | 33678.9 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_BPSK | 64 | none | 61.29 | 0.0000 | 405.0 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_BPSK | 64 | rician10 | 61.29 | 0.0000 | 405.0 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_BPSK | 64 | rician3 | 61.29 | 0.0480 | 385.5 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_BPSK | 64 | rayleigh | 61.29 | 0.4740 | 213.0 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_QAM16_12500 | 64 | none | 51.11 | 0.0000 | 16873.2 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_8PSK_12500 | 64 | none | 51.11 | 0.0000 | 12654.9 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_8PSK_12500 | 64 | rician3 | 51.11 | 0.0050 | 12591.6 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_8PSK_12500 | 64 | rician10 | 51.11 | 0.0000 | 12654.9 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_8PSK_12500 | 64 | rayleigh | 51.11 | 0.1220 | 11111.0 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_QPSK_12500 | 64 | none | 51.11 | 0.0000 | 8436.6 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_QAM16_12500 | 64 | rician3 | 51.11 | 0.0170 | 16586.3 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_QAM16_12500 | 64 | rician10 | 51.11 | 0.0000 | 16873.2 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_QAM16_12500 | 64 | rayleigh | 51.11 | 0.2540 | 12587.4 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_QPSK_12500 | 64 | rician3 | 51.11 | 0.0040 | 8402.8 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_QPSK_12500 | 64 | rician10 | 51.11 | 0.0000 | 8436.6 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_QPSK_12500 | 64 | rayleigh | 51.11 | 0.0870 | 7702.6 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_BPSK_12500 | 64 | none | 51.11 | 0.0000 | 4218.3 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_BPSK_12500 | 64 | rician10 | 51.11 | 0.0000 | 4218.3 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_BPSK_12500 | 64 | rician3 | 51.11 | 0.0050 | 4197.2 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_BPSK_12500 | 64 | rayleigh | 51.11 | 0.0540 | 3990.5 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_8FSK | 256 | none | 61.29 | 0.0000 | 2507.0 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_16FSK | 256 | none | 61.29 | 0.0000 | 3342.7 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_4FSK | 256 | none | 61.29 | 0.0000 | 1671.3 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_8FSK | 256 | rayleigh | 61.29 | 0.0000 | 2507.0 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_8FSK | 256 | rician3 | 61.29 | 0.0000 | 2507.0 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_8FSK | 256 | rician10 | 61.29 | 0.0000 | 2507.0 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_16FSK | 256 | rician10 | 61.29 | 0.0000 | 3342.7 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_2FSK | 256 | none | 61.29 | 0.0000 | 835.7 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_16FSK | 256 | rician3 | 61.29 | 0.0000 | 3342.7 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_4FSK | 256 | rician3 | 61.29 | 0.0000 | 1671.3 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_4FSK | 256 | rician10 | 61.29 | 0.0000 | 1671.3 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_16FSK | 256 | rayleigh | 61.29 | 0.0010 | 3339.3 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_4FSK | 256 | rayleigh | 61.29 | 0.0000 | 1671.3 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_2FSK | 256 | rician10 | 61.29 | 0.0000 | 835.7 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_QAM16 | 256 | none | 58.28 | 0.0000 | 5943.0 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_8PSK | 256 | none | 61.29 | 0.0000 | 2228.6 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_QPSK | 256 | none | 61.29 | 0.0000 | 1485.8 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_2FSK | 256 | rician3 | 61.29 | 0.0000 | 835.7 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_2FSK | 256 | rayleigh | 61.29 | 0.0000 | 835.7 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_8PSK | 256 | rician10 | 61.29 | 0.0080 | 2210.8 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_8PSK | 256 | rician3 | 61.29 | 0.7720 | 508.1 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_8PSK | 256 | rayleigh | 61.29 | 0.9660 | 75.8 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_QAM64_6250 | 256 | none | 54.12 | 0.0000 | 23215.0 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_QAM16 | 256 | rician10 | 58.28 | 0.0000 | 5943.0 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_QAM16 | 256 | rician3 | 58.28 | 0.6550 | 2050.3 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_QAM16 | 256 | rayleigh | 58.28 | 0.9720 | 166.4 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_QAM64_6250 | 256 | rician10 | 54.12 | 0.0170 | 22820.3 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_QPSK | 256 | rician10 | 61.29 | 0.0000 | 1485.8 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_QPSK | 256 | rician3 | 61.29 | 0.5930 | 604.7 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_QAM64_12500 | 256 | none | 51.11 | 0.0000 | 46430.0 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_QAM64_6250 | 256 | rician3 | 54.12 | 0.5230 | 11073.5 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_QPSK | 256 | rayleigh | 61.29 | 0.9430 | 84.7 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_QAM64_12500 | 256 | rician10 | 51.11 | 0.0000 | 46430.0 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_QAM64_6250 | 256 | rayleigh | 54.12 | 1.0000 | 0.0 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_BPSK | 256 | none | 61.29 | 0.0000 | 742.9 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_QAM256 | 256 | none | 51.11 | 0.0000 | 61906.6 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_QAM64_12500 | 256 | rician3 | 51.11 | 0.3020 | 32408.1 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_QAM256 | 256 | rician10 | 51.11 | 0.0170 | 60854.2 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_QAM256 | 256 | rician3 | 51.11 | 0.7070 | 18138.6 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_QAM64_12500 | 256 | rayleigh | 51.11 | 1.0000 | 0.0 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_QAM256 | 256 | rayleigh | 51.11 | 1.0000 | 0.0 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_BPSK | 256 | rician3 | 61.29 | 0.4150 | 434.6 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_BPSK | 256 | rayleigh | 61.29 | 0.8920 | 80.2 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_BPSK | 256 | rician10 | 61.29 | 0.0000 | 742.9 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_QAM16_12500 | 256 | none | 51.11 | 0.0000 | 30953.3 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_8PSK_12500 | 256 | none | 51.11 | 0.0000 | 23215.0 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_QPSK_12500 | 256 | none | 51.11 | 0.0000 | 15476.7 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_8PSK_12500 | 256 | rician10 | 51.11 | 0.0000 | 23215.0 | 0 |
| HHSTA-70cm-4km | il2p | MODE_2FSK | 64 | none | 61.29 | 0.0000 | 876.6 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_8PSK_12500 | 256 | rician3 | 51.11 | 0.0810 | 21334.6 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_8PSK_12500 | 256 | rayleigh | 51.11 | 0.6010 | 9262.8 | 0 |
| HHSTA-70cm-4km | il2p | MODE_4FSK | 64 | none | 61.29 | 0.0000 | 1753.3 | 0 |
| HHSTA-70cm-4km | il2p | MODE_2FSK | 64 | rician3 | 61.29 | 0.0000 | 876.6 | 0 |
| HHSTA-70cm-4km | il2p | MODE_2FSK | 64 | rician10 | 61.29 | 0.0000 | 876.6 | 0 |
| HHSTA-70cm-4km | il2p | MODE_4FSK | 64 | rician10 | 61.29 | 0.0000 | 1753.3 | 0 |
| HHSTA-70cm-4km | il2p | MODE_4FSK | 64 | rician3 | 61.29 | 0.0000 | 1753.3 | 0 |
| HHSTA-70cm-4km | il2p | MODE_2FSK | 64 | rayleigh | 61.29 | 0.0150 | 863.5 | 15 |
| HHSTA-70cm-4km | il2p | MODE_8FSK | 64 | none | 61.29 | 0.0000 | 2629.9 | 0 |
| HHSTA-70cm-4km | il2p | MODE_4FSK | 64 | rayleigh | 61.29 | 0.0450 | 1674.4 | 45 |
| HHSTA-70cm-4km | il2p | MODE_8FSK | 64 | rayleigh | 61.29 | 0.0190 | 2579.9 | 163 |
| HHSTA-70cm-4km | il2p | MODE_8FSK | 64 | rician10 | 61.29 | 0.0000 | 2629.9 | 0 |
| HHSTA-70cm-4km | il2p | MODE_8FSK | 64 | rician3 | 61.29 | 0.0000 | 2629.9 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_QPSK_12500 | 256 | rician3 | 51.11 | 0.0920 | 14052.8 | 0 |
| HHSTA-70cm-4km | il2p | MODE_16FSK | 64 | none | 61.29 | 0.0000 | 3506.5 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_QPSK_12500 | 256 | rician10 | 51.11 | 0.0000 | 15476.7 | 0 |
| HHSTA-70cm-4km | il2p | MODE_16FSK | 64 | rician10 | 61.29 | 0.0000 | 3506.5 | 0 |
| HHSTA-70cm-4km | il2p | MODE_16FSK | 64 | rician3 | 61.29 | 0.0410 | 3362.8 | 41 |
| HHSTA-70cm-4km | il2p | MODE_16FSK | 64 | rayleigh | 61.29 | 0.2900 | 2489.6 | 290 |
| HHSTA-70cm-4km | fx25 | MODE_QPSK_12500 | 256 | rayleigh | 51.11 | 0.5290 | 7289.5 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_QAM16_12500 | 256 | rician10 | 51.11 | 0.0000 | 30953.3 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_QAM16_12500 | 256 | rician3 | 51.11 | 0.0780 | 28539.0 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_QAM16_12500 | 256 | rayleigh | 51.11 | 0.6880 | 9657.4 | 0 |
| HHSTA-70cm-4km | il2p | MODE_QPSK | 64 | none | 61.29 | 0.0000 | 1559.0 | 0 |
| HHSTA-70cm-4km | il2p | MODE_8PSK | 64 | none | 61.29 | 0.0000 | 2338.6 | 0 |
| HHSTA-70cm-4km | il2p | MODE_QPSK | 64 | rician10 | 61.29 | 0.0000 | 1559.0 | 0 |
| HHSTA-70cm-4km | il2p | MODE_QPSK | 64 | rayleigh | 61.29 | 0.8560 | 224.5 | 919 |
| HHSTA-70cm-4km | il2p | MODE_QPSK | 64 | rician3 | 61.29 | 0.3630 | 993.1 | 947 |
| HHSTA-70cm-4km | il2p | MODE_8PSK | 64 | rician10 | 61.29 | 0.0000 | 2338.6 | 0 |
| HHSTA-70cm-4km | il2p | MODE_8PSK | 64 | rician3 | 61.29 | 0.4290 | 1335.3 | 429 |
| HHSTA-70cm-4km | il2p | MODE_8PSK | 64 | rayleigh | 61.29 | 0.9240 | 177.7 | 990 |
| HHSTA-70cm-4km | il2p | MODE_QAM16 | 64 | none | 58.28 | 0.0000 | 6236.2 | 0 |
| HHSTA-70cm-4km | il2p | MODE_QAM64_6250 | 64 | none | 54.12 | 0.0000 | 24360.2 | 0 |
| HHSTA-70cm-4km | il2p | MODE_QAM16 | 64 | rician10 | 58.28 | 0.0000 | 6236.2 | 0 |
| HHSTA-70cm-4km | il2p | MODE_BPSK | 64 | none | 61.29 | 0.0000 | 779.5 | 0 |
| HHSTA-70cm-4km | il2p | MODE_QAM16 | 64 | rician3 | 58.28 | 0.3920 | 3791.6 | 957 |
| HHSTA-70cm-4km | il2p | MODE_QAM64_6250 | 64 | rician10 | 54.12 | 0.0190 | 23897.3 | 19 |
| HHSTA-70cm-4km | il2p | MODE_QAM16 | 64 | rayleigh | 58.28 | 0.9020 | 611.1 | 980 |
| HHSTA-70cm-4km | il2p | MODE_BPSK | 64 | rician10 | 61.29 | 0.0000 | 779.5 | 0 |
| HHSTA-70cm-4km | il2p | MODE_QAM64_6250 | 64 | rician3 | 54.12 | 0.4210 | 14104.5 | 869 |
| HHSTA-70cm-4km | il2p | MODE_QAM64_6250 | 64 | rayleigh | 54.12 | 0.8960 | 2533.5 | 997 |
| HHSTA-70cm-4km | il2p | MODE_QAM64_12500 | 64 | none | 51.11 | 0.0000 | 48720.3 | 0 |
| HHSTA-70cm-4km | il2p | MODE_QAM256 | 64 | none | 51.11 | 0.0000 | 64960.1 | 0 |
| HHSTA-70cm-4km | il2p | MODE_BPSK | 64 | rician3 | 61.29 | 0.2280 | 601.8 | 781 |
| HHSTA-70cm-4km | il2p | MODE_QAM64_12500 | 64 | rician10 | 51.11 | 0.0020 | 48622.9 | 2 |
| HHSTA-70cm-4km | il2p | MODE_BPSK | 64 | rayleigh | 61.29 | 0.8270 | 134.9 | 953 |
| HHSTA-70cm-4km | il2p | MODE_QAM256 | 64 | rician10 | 51.11 | 0.0270 | 63206.2 | 27 |
| HHSTA-70cm-4km | il2p | MODE_QAM64_12500 | 64 | rician3 | 51.11 | 0.1960 | 39171.1 | 709 |
| HHSTA-70cm-4km | il2p | MODE_QAM64_12500 | 64 | rayleigh | 51.11 | 0.7790 | 10767.2 | 897 |
| HHSTA-70cm-4km | il2p | MODE_QAM256 | 64 | rician3 | 51.11 | 0.6470 | 22930.9 | 997 |
| HHSTA-70cm-4km | il2p | MODE_QAM256 | 64 | rayleigh | 51.11 | 0.9970 | 194.9 | 1000 |
| HHSTA-70cm-4km | fx25 | MODE_BPSK_12500 | 256 | none | 51.11 | 0.0000 | 7738.3 | 0 |
| HHSTA-70cm-4km | il2p | MODE_8PSK_12500 | 64 | none | 51.11 | 0.0000 | 24360.1 | 0 |
| HHSTA-70cm-4km | il2p | MODE_8PSK_12500 | 64 | rician10 | 51.11 | 0.0000 | 24360.1 | 0 |
| HHSTA-70cm-4km | il2p | MODE_QPSK_12500 | 64 | none | 51.11 | 0.0000 | 16240.0 | 0 |
| HHSTA-70cm-4km | il2p | MODE_QPSK_12500 | 64 | rician10 | 51.11 | 0.0000 | 16240.0 | 0 |
| HHSTA-70cm-4km | il2p | MODE_8PSK_12500 | 64 | rician3 | 51.11 | 0.0570 | 22971.5 | 57 |
| HHSTA-70cm-4km | il2p | MODE_QPSK_12500 | 64 | rayleigh | 51.11 | 0.2270 | 12553.5 | 867 |
| HHSTA-70cm-4km | il2p | MODE_QPSK_12500 | 64 | rician3 | 51.11 | 0.0170 | 15963.9 | 17 |
| HHSTA-70cm-4km | il2p | MODE_8PSK_12500 | 64 | rayleigh | 51.11 | 0.2260 | 18854.7 | 226 |
| HHSTA-70cm-4km | il2p | MODE_QAM16_12500 | 64 | none | 51.11 | 0.0000 | 32480.1 | 0 |
| HHSTA-70cm-4km | il2p | MODE_QAM16_12500 | 64 | rician10 | 51.11 | 0.0000 | 32480.1 | 0 |
| HHSTA-70cm-4km | il2p | MODE_QAM16_12500 | 64 | rician3 | 51.11 | 0.0570 | 30628.7 | 57 |
| HHSTA-70cm-4km | il2p | MODE_QAM16_12500 | 64 | rayleigh | 51.11 | 0.3630 | 20689.8 | 885 |
| HHSTA-70cm-4km | il2p | MODE_BPSK_12500 | 64 | none | 51.11 | 0.0000 | 8120.0 | 0 |
| HHSTA-70cm-4km | il2p | MODE_BPSK_12500 | 64 | rician10 | 51.11 | 0.0000 | 8120.0 | 0 |
| HHSTA-70cm-4km | il2p | MODE_BPSK_12500 | 64 | rician3 | 51.11 | 0.0140 | 8006.3 | 14 |
| HHSTA-70cm-4km | il2p | MODE_BPSK_12500 | 64 | rayleigh | 51.11 | 0.2640 | 5976.3 | 539 |
| HHSTA-70cm-4km | il2p | MODE_4FSK | 256 | none | 61.29 | 0.0000 | 2136.2 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_BPSK_12500 | 256 | rician3 | 51.11 | 0.0490 | 7359.2 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_BPSK_12500 | 256 | rayleigh | 51.11 | 0.3960 | 4674.0 | 0 |
| HHSTA-70cm-4km | fx25 | MODE_BPSK_12500 | 256 | rician10 | 51.11 | 0.0000 | 7738.3 | 0 |
| HHSTA-70cm-4km | il2p | MODE_16FSK | 256 | none | 61.29 | 0.0000 | 4272.5 | 0 |
| HHSTA-70cm-4km | il2p | MODE_8FSK | 256 | none | 61.29 | 0.0000 | 3204.4 | 0 |
| HHSTA-70cm-4km | il2p | MODE_4FSK | 256 | rician10 | 61.29 | 0.0000 | 2136.2 | 0 |
| HHSTA-70cm-4km | il2p | MODE_8FSK | 256 | rician10 | 61.29 | 0.0000 | 3204.4 | 0 |
| HHSTA-70cm-4km | il2p | MODE_8FSK | 256 | rayleigh | 61.29 | 0.0560 | 3024.9 | 916 |
| HHSTA-70cm-4km | il2p | MODE_8FSK | 256 | rician3 | 61.29 | 0.0040 | 3191.5 | 4 |
| HHSTA-70cm-4km | il2p | MODE_4FSK | 256 | rician3 | 61.29 | 0.0040 | 2127.7 | 4 |
| HHSTA-70cm-4km | il2p | MODE_16FSK | 256 | rician10 | 61.29 | 0.0000 | 4272.5 | 0 |
| HHSTA-70cm-4km | il2p | MODE_16FSK | 256 | rician3 | 61.29 | 0.0330 | 4131.5 | 33 |
| HHSTA-70cm-4km | il2p | MODE_4FSK | 256 | rayleigh | 61.29 | 0.0360 | 2059.3 | 36 |
| HHSTA-70cm-4km | il2p | MODE_16FSK | 256 | rayleigh | 61.29 | 0.3710 | 2687.4 | 917 |
| HHSTA-70cm-4km | il2p | MODE_2FSK | 256 | none | 61.29 | 0.0000 | 1068.1 | 0 |
| HHSTA-70cm-4km | il2p | MODE_2FSK | 256 | rician3 | 61.29 | 0.0000 | 1068.1 | 0 |
| HHSTA-70cm-4km | il2p | MODE_2FSK | 256 | rayleigh | 61.29 | 0.0030 | 1064.9 | 3 |
| HHSTA-70cm-4km | il2p | MODE_2FSK | 256 | rician10 | 61.29 | 0.0000 | 1068.1 | 0 |
| HHSTA-70cm-4km | il2p | MODE_QAM16 | 256 | none | 58.28 | 0.0000 | 7596.3 | 0 |
| HHSTA-70cm-4km | il2p | MODE_8PSK | 256 | none | 61.29 | 0.0000 | 2848.6 | 0 |
| HHSTA-70cm-4km | il2p | MODE_8PSK | 256 | rician10 | 61.29 | 0.0050 | 2834.4 | 5 |
| HHSTA-70cm-4km | il2p | MODE_8PSK | 256 | rician3 | 61.29 | 0.5240 | 1355.9 | 524 |
| HHSTA-70cm-4km | il2p | MODE_QPSK | 256 | none | 61.29 | 0.0000 | 1899.1 | 0 |
| HHSTA-70cm-4km | il2p | MODE_8PSK | 256 | rayleigh | 61.29 | 0.9760 | 68.4 | 976 |
| HHSTA-70cm-4km | il2p | MODE_QAM64_6250 | 256 | none | 54.12 | 0.0000 | 29673.2 | 0 |
| HHSTA-70cm-4km | il2p | MODE_QAM64_6250 | 256 | rician10 | 54.12 | 0.0160 | 29198.5 | 16 |
| HHSTA-70cm-4km | il2p | MODE_QAM16 | 256 | rician10 | 58.28 | 0.0000 | 7596.3 | 0 |
| HHSTA-70cm-4km | il2p | MODE_QPSK | 256 | rician10 | 61.29 | 0.0000 | 1899.1 | 0 |
| HHSTA-70cm-4km | il2p | MODE_QAM16 | 256 | rician3 | 58.28 | 0.4360 | 4284.3 | 436 |
| HHSTA-70cm-4km | il2p | MODE_QAM16 | 256 | rayleigh | 58.28 | 0.9610 | 296.3 | 983 |
| HHSTA-70cm-4km | il2p | MODE_QPSK | 256 | rician3 | 61.29 | 0.3900 | 1158.4 | 390 |
| HHSTA-70cm-4km | il2p | MODE_QPSK | 256 | rayleigh | 61.29 | 0.9490 | 96.9 | 965 |
| HHSTA-70cm-4km | il2p | MODE_QAM64_12500 | 256 | none | 51.11 | 0.0000 | 59346.5 | 0 |
| HHSTA-70cm-4km | il2p | MODE_QAM64_6250 | 256 | rician3 | 54.12 | 0.4940 | 15014.7 | 987 |
| HHSTA-70cm-4km | il2p | MODE_QAM64_6250 | 256 | rayleigh | 54.12 | 0.9570 | 1275.9 | 977 |
| HHSTA-70cm-4km | il2p | MODE_QAM64_12500 | 256 | rician10 | 51.11 | 0.0000 | 59346.5 | 0 |
| HHSTA-70cm-4km | il2p | MODE_QAM64_12500 | 256 | rician3 | 51.11 | 0.2030 | 47299.2 | 784 |
| HHSTA-70cm-4km | il2p | MODE_QAM64_12500 | 256 | rayleigh | 51.11 | 0.8250 | 10385.6 | 919 |
| HHSTA-70cm-4km | il2p | MODE_QAM256 | 256 | rician10 | 51.11 | 0.0960 | 71532.3 | 96 |
| HHSTA-70cm-4km | il2p | MODE_QAM256 | 256 | none | 51.11 | 0.0000 | 79128.6 | 0 |
| HHSTA-70cm-4km | il2p | MODE_QAM256 | 256 | rayleigh | 51.11 | 0.9980 | 158.3 | 999 |
| HHSTA-70cm-4km | il2p | MODE_QAM256 | 256 | rician3 | 51.11 | 0.8070 | 15271.8 | 905 |
| HHSTA-70cm-4km | il2p | MODE_BPSK | 256 | none | 61.29 | 0.0000 | 949.5 | 0 |
| HHSTA-70cm-4km | il2p | MODE_BPSK | 256 | rician3 | 61.29 | 0.3050 | 659.9 | 772 |
| HHSTA-70cm-4km | il2p | MODE_BPSK | 256 | rician10 | 61.29 | 0.0000 | 949.5 | 0 |
| HHSTA-70cm-4km | il2p | MODE_BPSK | 256 | rayleigh | 61.29 | 0.9310 | 65.5 | 985 |
| HHSTA-70cm-4km | il2p | MODE_QAM16_12500 | 256 | none | 51.11 | 0.0000 | 39564.3 | 0 |
| HHSTA-70cm-4km | il2p | MODE_QPSK_12500 | 256 | none | 51.11 | 0.0000 | 19782.1 | 0 |
| HHSTA-70cm-4km | il2p | MODE_8PSK_12500 | 256 | none | 51.11 | 0.0000 | 29673.2 | 0 |
| HHSTA-70cm-4km | il2p | MODE_8PSK_12500 | 256 | rician10 | 51.11 | 0.0000 | 29673.2 | 0 |
| HHSTA-70cm-4km | il2p | MODE_8PSK_12500 | 256 | rician3 | 51.11 | 0.0250 | 28931.4 | 395 |
| HHSTA-70cm-4km | il2p | MODE_8PSK_12500 | 256 | rayleigh | 51.11 | 0.3620 | 18931.5 | 362 |
| HHSTA-2m-12km | ax25 | MODE_2FSK | 64 | none | 33.83 | 0.0000 | 896.0 | 0 |
| HHSTA-2m-12km | ax25 | MODE_2FSK | 64 | rician10 | 33.83 | 0.0000 | 896.1 | 0 |
| HHSTA-2m-12km | ax25 | MODE_2FSK | 64 | rician3 | 33.83 | 0.0260 | 872.6 | 0 |
| HHSTA-2m-12km | ax25 | MODE_4FSK | 64 | none | 33.83 | 0.0000 | 1792.0 | 0 |
| HHSTA-2m-12km | ax25 | MODE_4FSK | 64 | rician10 | 33.83 | 0.0000 | 1791.5 | 0 |
| HHSTA-2m-12km | ax25 | MODE_4FSK | 64 | rician3 | 33.83 | 0.0220 | 1752.2 | 0 |
| HHSTA-70cm-4km | il2p | MODE_QPSK_12500 | 256 | rician3 | 51.11 | 0.0210 | 19366.7 | 21 |
| HHSTA-70cm-4km | il2p | MODE_QPSK_12500 | 256 | rician10 | 51.11 | 0.0000 | 19782.1 | 0 |
| HHSTA-2m-12km | ax25 | MODE_2FSK | 64 | rayleigh | 33.83 | 0.1360 | 774.1 | 0 |
| HHSTA-2m-12km | ax25 | MODE_8FSK | 64 | none | 33.83 | 0.0000 | 2687.9 | 0 |
| HHSTA-2m-12km | ax25 | MODE_4FSK | 64 | rayleigh | 33.83 | 0.1370 | 1546.3 | 0 |
| HHSTA-2m-12km | ax25 | MODE_8FSK | 64 | rician10 | 33.83 | 0.0000 | 2687.4 | 0 |
| HHSTA-2m-12km | ax25 | MODE_16FSK | 64 | none | 33.83 | 0.0000 | 3584.1 | 0 |
| HHSTA-2m-12km | ax25 | MODE_16FSK | 64 | rician10 | 33.83 | 0.0000 | 3583.6 | 0 |
| HHSTA-70cm-4km | il2p | MODE_QAM16_12500 | 256 | rician3 | 51.11 | 0.0730 | 36676.1 | 73 |
| HHSTA-2m-12km | ax25 | MODE_8FSK | 64 | rician3 | 33.83 | 0.0110 | 2658.1 | 0 |
| HHSTA-2m-12km | ax25 | MODE_8FSK | 64 | rayleigh | 33.83 | 0.1000 | 2418.6 | 0 |
| HHSTA-70cm-4km | il2p | MODE_QAM16_12500 | 256 | rician10 | 51.11 | 0.0000 | 39564.3 | 0 |
| HHSTA-2m-12km | ax25 | MODE_16FSK | 64 | rayleigh | 33.83 | 0.3050 | 2490.6 | 0 |
| HHSTA-2m-12km | ax25 | MODE_16FSK | 64 | rician3 | 33.83 | 0.0860 | 3275.3 | 0 |
| HHSTA-70cm-4km | il2p | MODE_QPSK_12500 | 256 | rayleigh | 51.11 | 0.2340 | 15153.1 | 234 |
| HHSTA-70cm-4km | il2p | MODE_QAM16_12500 | 256 | rayleigh | 51.11 | 0.4970 | 19900.8 | 936 |
| HHSTA-2m-12km | ax25 | MODE_8PSK | 64 | none | 33.83 | 0.0000 | 2390.0 | 0 |
| HHSTA-2m-12km | ax25 | MODE_8PSK | 64 | rician3 | 33.83 | 0.1340 | 2069.5 | 0 |
| HHSTA-2m-12km | ax25 | MODE_8PSK | 64 | rician10 | 33.83 | 0.0000 | 2390.1 | 0 |
| HHSTA-2m-12km | ax25 | MODE_QPSK | 64 | none | 33.83 | 0.0000 | 1593.4 | 0 |
| HHSTA-2m-12km | ax25 | MODE_QPSK | 64 | rayleigh | 33.83 | 0.5720 | 681.9 | 0 |
| HHSTA-2m-12km | ax25 | MODE_QPSK | 64 | rician3 | 33.83 | 0.0780 | 1468.8 | 0 |
| HHSTA-2m-12km | ax25 | MODE_8PSK | 64 | rayleigh | 33.83 | 0.7950 | 489.9 | 0 |
| HHSTA-2m-12km | ax25 | MODE_QPSK | 64 | rician10 | 33.83 | 0.0000 | 1593.5 | 0 |
| HHSTA-2m-12km | ax25 | MODE_QAM16 | 64 | none | 30.82 | 0.0000 | 6372.4 | 0 |
| HHSTA-2m-12km | ax25 | MODE_QAM16 | 64 | rician3 | 30.82 | 0.2770 | 4607.8 | 0 |
| HHSTA-2m-12km | ax25 | MODE_QAM16 | 64 | rician10 | 30.82 | 0.0030 | 6354.8 | 0 |
| HHSTA-2m-12km | ax25 | MODE_QAM64_6250 | 64 | rician10 | 26.66 | 0.0870 | 22726.1 | 0 |
| HHSTA-2m-12km | ax25 | MODE_QAM64_6250 | 64 | none | 26.66 | 0.0000 | 24895.2 | 0 |
| HHSTA-2m-12km | ax25 | MODE_QAM64_6250 | 64 | rayleigh | 26.66 | 0.9360 | 1593.6 | 0 |
| HHSTA-70cm-4km | il2p | MODE_BPSK_12500 | 256 | none | 51.11 | 0.0000 | 9891.1 | 0 |
| HHSTA-2m-12km | ax25 | MODE_QAM64_6250 | 64 | rician3 | 26.66 | 0.4880 | 12747.1 | 0 |
| HHSTA-2m-12km | ax25 | MODE_QAM16 | 64 | rayleigh | 30.82 | 0.7850 | 1370.2 | 0 |
| HHSTA-2m-12km | ax25 | MODE_BPSK | 64 | none | 33.83 | 0.0000 | 796.5 | 0 |
| HHSTA-2m-12km | ax25 | MODE_BPSK | 64 | rician3 | 33.83 | 0.0550 | 753.0 | 0 |
| HHSTA-2m-12km | ax25 | MODE_BPSK | 64 | rician10 | 33.83 | 0.0000 | 796.7 | 0 |
| HHSTA-2m-12km | ax25 | MODE_BPSK | 64 | rayleigh | 33.83 | 0.4980 | 399.9 | 0 |
| HHSTA-2m-12km | ax25 | MODE_8FSK | 256 | none | 33.83 | 0.0000 | 3281.9 | 0 |
| HHSTA-2m-12km | ax25 | MODE_16FSK | 256 | none | 33.83 | 0.0000 | 4375.6 | 0 |
| HHSTA-70cm-4km | il2p | MODE_BPSK_12500 | 256 | rician10 | 51.11 | 0.0000 | 9891.1 | 0 |
| HHSTA-2m-12km | ax25 | MODE_4FSK | 256 | none | 33.83 | 0.0000 | 2187.7 | 0 |
| HHSTA-70cm-4km | il2p | MODE_BPSK_12500 | 256 | rician3 | 51.11 | 0.0280 | 9614.1 | 28 |
| HHSTA-70cm-4km | il2p | MODE_BPSK_12500 | 256 | rayleigh | 51.11 | 0.9990 | 9.9 | 999 |
| HHSTA-2m-12km | ax25 | MODE_8FSK | 256 | rician10 | 33.83 | 0.0000 | 3281.5 | 0 |
| HHSTA-2m-12km | ax25 | MODE_8FSK | 256 | rayleigh | 33.83 | 0.3050 | 2280.9 | 0 |
| HHSTA-2m-12km | ax25 | MODE_8FSK | 256 | rician3 | 33.83 | 0.0400 | 3150.7 | 0 |
| HHSTA-2m-12km | ax25 | MODE_4FSK | 256 | rician10 | 33.83 | 0.0000 | 2188.0 | 0 |
| HHSTA-2m-12km | ax25 | MODE_4FSK | 256 | rician3 | 33.83 | 0.0390 | 2102.4 | 0 |
| HHSTA-2m-12km | ax25 | MODE_4FSK | 256 | rayleigh | 33.83 | 0.3200 | 1487.8 | 0 |
| HHSTA-2m-12km | ax25 | MODE_16FSK | 256 | rician10 | 33.83 | 0.0030 | 4362.6 | 0 |
| HHSTA-2m-12km | ax25 | MODE_16FSK | 256 | rician3 | 33.83 | 0.1760 | 3605.4 | 0 |
| HHSTA-2m-12km | ax25 | MODE_2FSK | 256 | none | 33.83 | 0.0000 | 1094.0 | 0 |
| HHSTA-2m-12km | ax25 | MODE_16FSK | 256 | rayleigh | 33.83 | 0.6210 | 1658.4 | 0 |
| HHSTA-2m-12km | ax25 | MODE_2FSK | 256 | rayleigh | 33.83 | 0.3790 | 679.3 | 0 |
| HHSTA-2m-12km | ax25 | MODE_2FSK | 256 | rician3 | 33.83 | 0.0820 | 1004.2 | 0 |
| HHSTA-2m-12km | ax25 | MODE_2FSK | 256 | rician10 | 33.83 | 0.0000 | 1093.8 | 0 |
| HHSTA-2m-12km | ax25 | MODE_8PSK | 256 | none | 33.83 | 0.0000 | 2917.5 | 0 |
| HHSTA-2m-12km | ax25 | MODE_QAM16 | 256 | none | 30.82 | 0.0000 | 7780.3 | 0 |
| HHSTA-2m-12km | ax25 | MODE_8PSK | 256 | rician3 | 33.83 | 0.3280 | 1960.4 | 0 |
| HHSTA-2m-12km | ax25 | MODE_8PSK | 256 | rician10 | 33.83 | 0.0000 | 2917.6 | 0 |
| HHSTA-2m-12km | ax25 | MODE_QPSK | 256 | none | 33.83 | 0.0000 | 1944.9 | 0 |
| HHSTA-2m-12km | ax25 | MODE_8PSK | 256 | rayleigh | 33.83 | 0.9700 | 87.5 | 0 |
| HHSTA-2m-12km | ax25 | MODE_QAM64_6250 | 256 | none | 26.66 | 0.0000 | 30390.2 | 0 |
| HHSTA-2m-12km | ax25 | MODE_QAM64_6250 | 256 | rician10 | 26.66 | 0.2170 | 23793.7 | 0 |
| HHSTA-2m-12km | ax25 | MODE_QPSK | 256 | rician10 | 33.83 | 0.0000 | 1944.8 | 0 |
| HHSTA-2m-12km | ax25 | MODE_QAM16 | 256 | rayleigh | 30.82 | 0.9360 | 497.9 | 0 |
| HHSTA-2m-12km | ax25 | MODE_QAM16 | 256 | rician10 | 30.82 | 0.0050 | 7740.8 | 0 |
| HHSTA-2m-12km | ax25 | MODE_QPSK | 256 | rician3 | 33.83 | 0.1620 | 1630.0 | 0 |
| HHSTA-2m-12km | ax25 | MODE_QAM64_6250 | 256 | rician3 | 26.66 | 0.6860 | 9543.0 | 0 |
| HHSTA-2m-12km | ax25 | MODE_QPSK | 256 | rayleigh | 33.83 | 0.8900 | 213.9 | 0 |
| HHSTA-2m-12km | ax25 | MODE_QAM16 | 256 | rician3 | 30.82 | 0.3880 | 4761.3 | 0 |
| HHSTA-2m-12km | fx25 | MODE_2FSK | 64 | none | 33.83 | 0.0000 | 455.5 | 0 |
| HHSTA-2m-12km | ax25 | MODE_QAM64_6250 | 256 | rayleigh | 26.66 | 0.9760 | 729.3 | 0 |
| HHSTA-2m-12km | fx25 | MODE_2FSK | 64 | rician10 | 33.83 | 0.0000 | 455.5 | 0 |
| HHSTA-2m-12km | fx25 | MODE_8FSK | 64 | none | 33.83 | 0.0000 | 1366.5 | 0 |
| HHSTA-2m-12km | fx25 | MODE_4FSK | 64 | none | 33.83 | 0.0000 | 911.0 | 0 |
| HHSTA-2m-12km | fx25 | MODE_8FSK | 64 | rician10 | 33.83 | 0.0000 | 1366.5 | 0 |
| HHSTA-2m-12km | fx25 | MODE_16FSK | 64 | none | 33.83 | 0.0000 | 1822.0 | 0 |
| HHSTA-2m-12km | fx25 | MODE_4FSK | 64 | rician10 | 33.83 | 0.0000 | 911.0 | 0 |
| HHSTA-2m-12km | fx25 | MODE_8FSK | 64 | rician3 | 33.83 | 0.0000 | 1366.5 | 0 |
| HHSTA-2m-12km | fx25 | MODE_2FSK | 64 | rician3 | 33.83 | 0.0000 | 455.5 | 0 |
| HHSTA-2m-12km | fx25 | MODE_8FSK | 64 | rayleigh | 33.83 | 0.0000 | 1366.5 | 0 |
| HHSTA-2m-12km | fx25 | MODE_4FSK | 64 | rician3 | 33.83 | 0.0000 | 911.0 | 0 |
| HHSTA-2m-12km | fx25 | MODE_4FSK | 64 | rayleigh | 33.83 | 0.0000 | 911.0 | 0 |
| HHSTA-2m-12km | fx25 | MODE_16FSK | 64 | rician10 | 33.83 | 0.0000 | 1822.0 | 0 |
| HHSTA-2m-12km | fx25 | MODE_16FSK | 64 | rayleigh | 33.83 | 0.0180 | 1789.2 | 0 |
| HHSTA-2m-12km | fx25 | MODE_16FSK | 64 | rician3 | 33.83 | 0.0150 | 1794.6 | 0 |
| HHSTA-2m-12km | fx25 | MODE_2FSK | 64 | rayleigh | 33.83 | 0.0000 | 455.5 | 0 |
| HHSTA-2m-12km | ax25 | MODE_BPSK | 256 | none | 33.83 | 0.0000 | 972.4 | 0 |
| HHSTA-2m-12km | fx25 | MODE_8PSK | 64 | none | 33.83 | 0.0000 | 1214.9 | 0 |
| HHSTA-2m-12km | fx25 | MODE_QAM16 | 64 | none | 30.82 | 0.0000 | 3239.7 | 0 |
| HHSTA-2m-12km | ax25 | MODE_BPSK | 256 | rayleigh | 33.83 | 0.8970 | 100.2 | 0 |
| HHSTA-2m-12km | fx25 | MODE_8PSK | 64 | rician10 | 33.83 | 0.0000 | 1214.9 | 0 |
| HHSTA-2m-12km | fx25 | MODE_QPSK | 64 | none | 33.83 | 0.0000 | 809.9 | 0 |
| HHSTA-2m-12km | ax25 | MODE_BPSK | 256 | rician10 | 33.83 | 0.0010 | 971.6 | 0 |
| HHSTA-2m-12km | fx25 | MODE_8PSK | 64 | rician3 | 33.83 | 0.2000 | 971.9 | 0 |
| HHSTA-2m-12km | fx25 | MODE_8PSK | 64 | rayleigh | 33.83 | 0.8260 | 211.4 | 0 |
| HHSTA-2m-12km | ax25 | MODE_BPSK | 256 | rician3 | 33.83 | 0.1770 | 800.3 | 0 |
| HHSTA-2m-12km | fx25 | MODE_QPSK | 64 | rician10 | 33.83 | 0.0010 | 809.1 | 0 |
| HHSTA-2m-12km | fx25 | MODE_QPSK | 64 | rayleigh | 33.83 | 0.5970 | 326.4 | 0 |
| HHSTA-2m-12km | fx25 | MODE_QPSK | 64 | rician3 | 33.83 | 0.0780 | 746.7 | 0 |
| HHSTA-2m-12km | fx25 | MODE_QAM64_6250 | 64 | none | 26.66 | 0.0000 | 12654.9 | 0 |
| HHSTA-2m-12km | fx25 | MODE_QAM16 | 64 | rician10 | 30.82 | 0.0000 | 3239.7 | 0 |
| HHSTA-2m-12km | fx25 | MODE_QAM64_6250 | 64 | rician10 | 26.66 | 0.0080 | 12553.7 | 0 |
| HHSTA-2m-12km | fx25 | MODE_QAM64_6250 | 64 | rician3 | 26.66 | 0.3060 | 8782.5 | 0 |
| HHSTA-2m-12km | fx25 | MODE_QAM16 | 64 | rician3 | 30.82 | 0.1300 | 2818.5 | 0 |
| HHSTA-2m-12km | fx25 | MODE_QAM64_6250 | 64 | rayleigh | 26.66 | 1.0000 | 0.0 | 0 |
| HHSTA-2m-12km | fx25 | MODE_QAM16 | 64 | rayleigh | 30.82 | 0.7260 | 887.7 | 0 |
| HHSTA-2m-12km | fx25 | MODE_BPSK | 64 | none | 33.83 | 0.0000 | 405.0 | 0 |
| HHSTA-2m-12km | fx25 | MODE_BPSK | 64 | rician10 | 33.83 | 0.0000 | 405.0 | 0 |
| HHSTA-2m-12km | fx25 | MODE_BPSK | 64 | rician3 | 33.83 | 0.0560 | 382.3 | 0 |
| HHSTA-2m-12km | fx25 | MODE_BPSK | 64 | rayleigh | 33.83 | 0.4630 | 217.5 | 0 |
| HHSTA-2m-12km | fx25 | MODE_8FSK | 256 | none | 33.83 | 0.0000 | 2507.0 | 0 |
| HHSTA-2m-12km | fx25 | MODE_16FSK | 256 | none | 33.83 | 0.0000 | 3342.7 | 0 |
| HHSTA-2m-12km | fx25 | MODE_4FSK | 256 | none | 33.83 | 0.0000 | 1671.3 | 0 |
| HHSTA-2m-12km | fx25 | MODE_8FSK | 256 | rician3 | 33.83 | 0.0080 | 2487.0 | 0 |
| HHSTA-2m-12km | fx25 | MODE_8FSK | 256 | rician10 | 33.83 | 0.0000 | 2507.0 | 0 |
| HHSTA-2m-12km | fx25 | MODE_8FSK | 256 | rayleigh | 33.83 | 0.0080 | 2487.0 | 0 |
| HHSTA-2m-12km | fx25 | MODE_16FSK | 256 | rician10 | 33.83 | 0.0000 | 3342.7 | 0 |
| HHSTA-2m-12km | fx25 | MODE_4FSK | 256 | rician10 | 33.83 | 0.0000 | 1671.3 | 0 |
| HHSTA-2m-12km | fx25 | MODE_4FSK | 256 | rician3 | 33.83 | 0.0000 | 1671.3 | 0 |
| HHSTA-2m-12km | fx25 | MODE_16FSK | 256 | rician3 | 33.83 | 0.1600 | 2807.9 | 0 |
| HHSTA-2m-12km | fx25 | MODE_16FSK | 256 | rayleigh | 33.83 | 0.3650 | 2122.6 | 0 |
| HHSTA-2m-12km | fx25 | MODE_4FSK | 256 | rayleigh | 33.83 | 0.0000 | 1671.3 | 0 |
| HHSTA-2m-12km | fx25 | MODE_2FSK | 256 | none | 33.83 | 0.0000 | 835.7 | 0 |
| HHSTA-2m-12km | fx25 | MODE_2FSK | 256 | rician3 | 33.83 | 0.0000 | 835.7 | 0 |
| HHSTA-2m-12km | fx25 | MODE_QAM16 | 256 | none | 30.82 | 0.0000 | 5943.0 | 0 |
| HHSTA-2m-12km | fx25 | MODE_8PSK | 256 | none | 33.83 | 0.0000 | 2228.6 | 0 |
| HHSTA-2m-12km | fx25 | MODE_2FSK | 256 | rayleigh | 33.83 | 0.0000 | 835.7 | 0 |
| HHSTA-2m-12km | fx25 | MODE_QPSK | 256 | none | 33.83 | 0.0000 | 1485.8 | 0 |
| HHSTA-2m-12km | fx25 | MODE_2FSK | 256 | rician10 | 33.83 | 0.0000 | 835.7 | 0 |
| HHSTA-2m-12km | fx25 | MODE_8PSK | 256 | rician3 | 33.83 | 0.7600 | 534.9 | 0 |
| HHSTA-2m-12km | fx25 | MODE_8PSK | 256 | rician10 | 33.83 | 0.0010 | 2226.4 | 0 |
| HHSTA-2m-12km | fx25 | MODE_8PSK | 256 | rayleigh | 33.83 | 0.9820 | 40.1 | 0 |
| HHSTA-2m-12km | il2p | MODE_2FSK | 64 | none | 33.83 | 0.0000 | 876.6 | 0 |
| HHSTA-2m-12km | fx25 | MODE_QAM64_6250 | 256 | none | 26.66 | 0.0000 | 23215.0 | 0 |
| HHSTA-2m-12km | il2p | MODE_2FSK | 64 | rician10 | 33.83 | 0.0000 | 876.6 | 0 |
| HHSTA-2m-12km | il2p | MODE_4FSK | 64 | none | 33.83 | 0.0000 | 1753.3 | 0 |
| HHSTA-2m-12km | fx25 | MODE_QAM64_6250 | 256 | rician10 | 26.66 | 0.0840 | 21264.9 | 0 |
| HHSTA-2m-12km | fx25 | MODE_QAM16 | 256 | rician3 | 30.82 | 0.6720 | 1949.3 | 0 |
| HHSTA-2m-12km | fx25 | MODE_QPSK | 256 | rician3 | 33.83 | 0.6560 | 511.1 | 0 |
| HHSTA-2m-12km | fx25 | MODE_QPSK | 256 | rayleigh | 33.83 | 1.0000 | 0.0 | 0 |
| HHSTA-2m-12km | fx25 | MODE_QAM16 | 256 | rician10 | 30.82 | 0.0160 | 5847.9 | 0 |
| HHSTA-2m-12km | il2p | MODE_2FSK | 64 | rician3 | 33.83 | 0.0030 | 874.0 | 3 |
| HHSTA-2m-12km | fx25 | MODE_QPSK | 256 | rician10 | 33.83 | 0.0000 | 1485.8 | 0 |
| HHSTA-2m-12km | fx25 | MODE_QAM64_6250 | 256 | rayleigh | 26.66 | 0.9580 | 975.0 | 0 |
| HHSTA-2m-12km | fx25 | MODE_QAM64_6250 | 256 | rician3 | 26.66 | 0.6630 | 7823.5 | 0 |
| HHSTA-2m-12km | il2p | MODE_2FSK | 64 | rayleigh | 33.83 | 0.0600 | 824.0 | 603 |
| HHSTA-2m-12km | il2p | MODE_4FSK | 64 | rician10 | 33.83 | 0.0000 | 1753.3 | 0 |
| HHSTA-2m-12km | il2p | MODE_16FSK | 64 | none | 33.83 | 0.0000 | 3506.5 | 0 |
| HHSTA-2m-12km | il2p | MODE_8FSK | 64 | rayleigh | 33.83 | 0.1330 | 2280.1 | 328 |
| HHSTA-2m-12km | il2p | MODE_8FSK | 64 | none | 33.83 | 0.0000 | 2629.9 | 0 |
| HHSTA-2m-12km | il2p | MODE_8FSK | 64 | rician10 | 33.83 | 0.0000 | 2629.9 | 0 |
| HHSTA-2m-12km | fx25 | MODE_QAM16 | 256 | rayleigh | 30.82 | 0.9460 | 320.9 | 0 |
| HHSTA-2m-12km | il2p | MODE_4FSK | 64 | rician3 | 33.83 | 0.0660 | 1637.5 | 66 |
| HHSTA-2m-12km | il2p | MODE_8FSK | 64 | rician3 | 33.83 | 0.0440 | 2514.2 | 44 |
| HHSTA-2m-12km | il2p | MODE_16FSK | 64 | rician3 | 33.83 | 0.2610 | 2591.3 | 733 |
| HHSTA-2m-12km | il2p | MODE_4FSK | 64 | rayleigh | 33.83 | 0.1130 | 1555.1 | 248 |
| HHSTA-2m-12km | il2p | MODE_16FSK | 64 | rician10 | 33.83 | 0.0000 | 3506.5 | 0 |
| HHSTA-2m-12km | il2p | MODE_16FSK | 64 | rayleigh | 33.83 | 0.5540 | 1563.9 | 855 |
| HHSTA-2m-12km | il2p | MODE_8PSK | 64 | none | 33.83 | 0.0000 | 2338.6 | 0 |
| HHSTA-2m-12km | il2p | MODE_8PSK | 64 | rician10 | 33.83 | 0.0000 | 2338.6 | 0 |
| HHSTA-2m-12km | il2p | MODE_QPSK | 64 | none | 33.83 | 0.0000 | 1559.0 | 0 |
| HHSTA-2m-12km | il2p | MODE_QPSK | 64 | rician10 | 33.83 | 0.0130 | 1538.8 | 13 |
| HHSTA-2m-12km | il2p | MODE_8PSK | 64 | rician3 | 33.83 | 0.4980 | 1174.0 | 851 |
| HHSTA-2m-12km | il2p | MODE_QPSK | 64 | rician3 | 33.83 | 0.3210 | 1058.6 | 799 |
| HHSTA-2m-12km | il2p | MODE_8PSK | 64 | rayleigh | 33.83 | 0.9160 | 196.4 | 988 |
| HHSTA-2m-12km | il2p | MODE_QPSK | 64 | rayleigh | 33.83 | 0.8270 | 269.7 | 966 |
| HHSTA-2m-12km | il2p | MODE_QAM16 | 64 | none | 30.82 | 0.0000 | 6236.2 | 0 |
| HHSTA-2m-12km | il2p | MODE_QAM64_6250 | 64 | none | 26.66 | 0.0000 | 24360.2 | 0 |
| HHSTA-2m-12km | il2p | MODE_QAM64_6250 | 64 | rician10 | 26.66 | 0.1800 | 19975.3 | 939 |
| HHSTA-2m-12km | il2p | MODE_QAM64_6250 | 64 | rician3 | 26.66 | 0.4830 | 12594.2 | 951 |
| HHSTA-2m-12km | il2p | MODE_QAM16 | 64 | rician3 | 30.82 | 0.3140 | 4278.0 | 607 |
| HHSTA-2m-12km | il2p | MODE_QAM16 | 64 | rician10 | 30.82 | 0.0000 | 6236.2 | 0 |
| HHSTA-2m-12km | il2p | MODE_QAM16 | 64 | rayleigh | 30.82 | 0.9220 | 486.4 | 984 |
| HHSTA-2m-12km | il2p | MODE_QAM64_6250 | 64 | rayleigh | 26.66 | 0.9570 | 1047.5 | 1000 |
| HHSTA-2m-12km | il2p | MODE_BPSK | 64 | none | 33.83 | 0.0000 | 779.5 | 0 |
| HHSTA-2m-12km | il2p | MODE_BPSK | 64 | rician3 | 33.83 | 0.2960 | 548.8 | 546 |
| HHSTA-2m-12km | il2p | MODE_BPSK | 64 | rayleigh | 33.83 | 0.8300 | 132.5 | 930 |
| HHSTA-2m-12km | il2p | MODE_BPSK | 64 | rician10 | 33.83 | 0.0000 | 779.5 | 0 |
| HHSTA-2m-12km | fx25 | MODE_BPSK | 256 | none | 33.83 | 0.0000 | 742.9 | 0 |
| HHSTA-2m-12km | fx25 | MODE_BPSK | 256 | rician10 | 33.83 | 0.0000 | 742.9 | 0 |
| HHSTA-2m-12km | il2p | MODE_8FSK | 256 | none | 33.83 | 0.0000 | 3204.4 | 0 |
| HHSTA-2m-12km | il2p | MODE_16FSK | 256 | none | 33.83 | 0.0000 | 4272.5 | 0 |
| HHSTA-2m-12km | il2p | MODE_4FSK | 256 | none | 33.83 | 0.0000 | 2136.2 | 0 |
| HHSTA-2m-12km | fx25 | MODE_BPSK | 256 | rayleigh | 33.83 | 0.9080 | 68.3 | 0 |
| HHSTA-2m-12km | fx25 | MODE_BPSK | 256 | rician3 | 33.83 | 0.4720 | 392.2 | 0 |
| HHSTA-2m-12km | il2p | MODE_8FSK | 256 | rician10 | 33.83 | 0.0000 | 3204.4 | 0 |
| HHSTA-2m-12km | il2p | MODE_8FSK | 256 | rician3 | 33.83 | 0.0460 | 3057.0 | 46 |
| HHSTA-2m-12km | il2p | MODE_8FSK | 256 | rayleigh | 33.83 | 0.1140 | 2839.1 | 515 |
| HHSTA-2m-12km | il2p | MODE_4FSK | 256 | rician10 | 33.83 | 0.0000 | 2136.2 | 0 |
| HHSTA-2m-12km | il2p | MODE_4FSK | 256 | rician3 | 33.83 | 0.0390 | 2052.9 | 39 |
| HHSTA-2m-12km | il2p | MODE_4FSK | 256 | rayleigh | 33.83 | 0.0840 | 1956.8 | 84 |
| HHSTA-2m-12km | il2p | MODE_2FSK | 256 | none | 33.83 | 0.0000 | 1068.1 | 0 |
| HHSTA-2m-12km | il2p | MODE_16FSK | 256 | rician10 | 33.83 | 0.0000 | 4272.5 | 0 |
| HHSTA-2m-12km | il2p | MODE_16FSK | 256 | rician3 | 33.83 | 0.2440 | 3230.0 | 244 |
| HHSTA-2m-12km | il2p | MODE_16FSK | 256 | rayleigh | 33.83 | 0.6870 | 1337.3 | 687 |
| HHSTA-2m-12km | il2p | MODE_2FSK | 256 | rician3 | 33.83 | 0.0050 | 1062.8 | 5 |
| HHSTA-2m-12km | il2p | MODE_2FSK | 256 | rayleigh | 33.83 | 0.0420 | 1023.3 | 42 |
| HHSTA-2m-12km | il2p | MODE_2FSK | 256 | rician10 | 33.83 | 0.0000 | 1068.1 | 0 |
| HHSTA-2m-12km | il2p | MODE_8PSK | 256 | none | 33.83 | 0.0000 | 2848.6 | 0 |
| HHSTA-2m-12km | il2p | MODE_QAM16 | 256 | none | 30.82 | 0.0000 | 7596.3 | 0 |
| HHSTA-2m-12km | il2p | MODE_QPSK | 256 | none | 33.83 | 0.0000 | 1899.1 | 0 |
| HHSTA-2m-12km | il2p | MODE_8PSK | 256 | rician10 | 33.83 | 0.0000 | 2848.6 | 0 |
| HHSTA-2m-12km | il2p | MODE_8PSK | 256 | rayleigh | 33.83 | 0.9840 | 45.6 | 993 |
| HHSTA-2m-12km | il2p | MODE_QAM64_6250 | 256 | none | 26.66 | 0.0000 | 29673.2 | 0 |
| HHSTA-2m-12km | il2p | MODE_8PSK | 256 | rician3 | 33.83 | 0.5200 | 1367.3 | 520 |
| HHSTA-2m-12km | il2p | MODE_QAM64_6250 | 256 | rician10 | 26.66 | 0.1270 | 25904.7 | 127 |
| HHSTA-2m-12km | il2p | MODE_QAM16 | 256 | rician10 | 30.82 | 0.0080 | 7535.6 | 8 |
| HHSTA-70cm-12km | ax25 | MODE_2FSK | 64 | none | 32.00 | 0.0000 | 896.0 | 0 |
| HHSTA-2m-12km | il2p | MODE_QPSK | 256 | rician10 | 33.83 | 0.0000 | 1899.1 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_2FSK | 64 | rician10 | 32.00 | 0.0000 | 895.9 | 0 |
| HHSTA-2m-12km | il2p | MODE_QPSK | 256 | rician3 | 33.83 | 0.3550 | 1224.9 | 355 |
| HHSTA-70cm-12km | ax25 | MODE_2FSK | 64 | rician3 | 32.00 | 0.0320 | 867.2 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_4FSK | 64 | none | 32.00 | 0.0000 | 1791.4 | 0 |
| HHSTA-2m-12km | il2p | MODE_QPSK | 256 | rayleigh | 33.83 | 0.9510 | 93.1 | 965 |
| HHSTA-2m-12km | il2p | MODE_QAM16 | 256 | rician3 | 30.82 | 0.4750 | 3988.1 | 475 |
| HHSTA-2m-12km | il2p | MODE_QAM64_6250 | 256 | rician3 | 26.66 | 0.6080 | 11631.9 | 846 |
| HHSTA-2m-12km | il2p | MODE_QAM16 | 256 | rayleigh | 30.82 | 0.9610 | 296.3 | 993 |
| HHSTA-70cm-12km | ax25 | MODE_8FSK | 64 | none | 32.00 | 0.0000 | 2687.9 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_4FSK | 64 | rician10 | 32.00 | 0.0000 | 1791.9 | 0 |
| HHSTA-2m-12km | il2p | MODE_QAM64_6250 | 256 | rayleigh | 26.66 | 0.9520 | 1424.3 | 990 |
| HHSTA-70cm-12km | ax25 | MODE_2FSK | 64 | rayleigh | 32.00 | 0.1540 | 757.9 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_8FSK | 64 | rician10 | 32.00 | 0.0000 | 2688.0 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_4FSK | 64 | rician3 | 32.00 | 0.0130 | 1768.9 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_8FSK | 64 | rician3 | 32.00 | 0.0210 | 2630.8 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_16FSK | 64 | none | 32.00 | 0.0000 | 3583.6 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_4FSK | 64 | rayleigh | 32.00 | 0.1590 | 1506.9 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_16FSK | 64 | rician10 | 32.00 | 0.0020 | 3576.7 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_16FSK | 64 | rician3 | 32.00 | 0.1070 | 3199.8 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_8FSK | 64 | rayleigh | 32.00 | 0.1230 | 2356.9 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_16FSK | 64 | rayleigh | 32.00 | 0.3490 | 2332.9 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_8PSK | 64 | none | 32.00 | 0.0000 | 2390.0 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_8PSK | 64 | rician3 | 32.00 | 0.1700 | 1983.8 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_8PSK | 64 | rician10 | 32.00 | 0.0010 | 2387.7 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_QPSK | 64 | none | 32.00 | 0.0000 | 1593.3 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_8PSK | 64 | rayleigh | 32.00 | 0.7770 | 532.9 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_QPSK | 64 | rayleigh | 32.00 | 0.5440 | 726.7 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_QPSK | 64 | rician3 | 32.00 | 0.0950 | 1442.0 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_QPSK | 64 | rician10 | 32.00 | 0.0000 | 1593.0 | 0 |
| HHSTA-2m-12km | il2p | MODE_BPSK | 256 | none | 33.83 | 0.0000 | 949.5 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_QAM16 | 64 | none | 28.99 | 0.0000 | 6372.7 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_QAM16 | 64 | rician3 | 28.99 | 0.2560 | 4742.0 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_QAM64_6250 | 64 | none | 24.83 | 0.0120 | 24596.4 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_QAM64_6250 | 64 | rician10 | 24.83 | 0.2680 | 18220.7 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_QAM16 | 64 | rician10 | 28.99 | 0.0030 | 6354.0 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_QAM64_6250 | 64 | rician3 | 24.83 | 0.6180 | 9510.8 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_QAM16 | 64 | rayleigh | 28.99 | 0.8100 | 1210.8 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_QAM64_6250 | 64 | rayleigh | 24.83 | 1.0000 | 0.0 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_QAM64_12500 | 64 | none | 21.82 | 0.5180 | 23997.6 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_QAM64_12500 | 64 | rician10 | 21.82 | 0.6380 | 18023.8 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_BPSK | 64 | none | 32.00 | 0.0000 | 796.5 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_QAM256 | 64 | none | 21.82 | 1.0000 | 0.0 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_QAM64_12500 | 64 | rician3 | 21.82 | 0.7040 | 14735.4 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_BPSK | 64 | rician3 | 32.00 | 0.0840 | 729.7 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_QAM256 | 64 | rician10 | 21.82 | 1.0000 | 0.0 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_QAM64_12500 | 64 | rayleigh | 21.82 | 0.9000 | 4979.4 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_QAM256 | 64 | rician3 | 21.82 | 0.9980 | 132.8 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_QAM256 | 64 | rayleigh | 21.82 | 1.0000 | 0.0 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_BPSK | 64 | rician10 | 32.00 | 0.0000 | 796.7 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_BPSK | 64 | rayleigh | 32.00 | 0.5280 | 376.0 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_QAM16_12500 | 64 | none | 21.82 | 0.0000 | 33195.5 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_8PSK_12500 | 64 | none | 21.82 | 0.0000 | 24895.7 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_8PSK_12500 | 64 | rician10 | 21.82 | 0.0030 | 24819.1 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_8PSK_12500 | 64 | rayleigh | 21.82 | 0.2890 | 17697.4 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_QPSK_12500 | 64 | none | 21.82 | 0.0000 | 16595.1 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_8PSK_12500 | 64 | rician3 | 21.82 | 0.0680 | 23201.9 | 0 |
| HHSTA-2m-12km | il2p | MODE_BPSK | 256 | rician3 | 33.83 | 0.3110 | 654.2 | 925 |
| HHSTA-2m-12km | il2p | MODE_BPSK | 256 | rician10 | 33.83 | 0.0000 | 949.5 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_QPSK_12500 | 64 | rician3 | 21.82 | 0.0380 | 15963.8 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_QPSK_12500 | 64 | rician10 | 21.82 | 0.0000 | 16596.7 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_QAM16_12500 | 64 | rician10 | 21.82 | 0.0310 | 32171.5 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_QPSK_12500 | 64 | rayleigh | 21.82 | 0.1400 | 14274.6 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_QAM16_12500 | 64 | rician3 | 21.82 | 0.1510 | 28181.8 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_QAM16_12500 | 64 | rayleigh | 21.82 | 0.3430 | 21809.6 | 0 |
| HHSTA-2m-12km | il2p | MODE_BPSK | 256 | rayleigh | 33.83 | 0.9360 | 60.8 | 957 |
| HHSTA-70cm-12km | ax25 | MODE_BPSK_12500 | 64 | none | 21.82 | 0.0000 | 8297.3 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_BPSK_12500 | 64 | rician3 | 21.82 | 0.0130 | 8190.5 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_BPSK_12500 | 64 | rician10 | 21.82 | 0.0000 | 8297.7 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_BPSK_12500 | 64 | rayleigh | 21.82 | 0.1000 | 7469.1 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_4FSK | 256 | none | 32.00 | 0.0000 | 2187.7 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_16FSK | 256 | none | 32.00 | 0.0000 | 4375.5 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_8FSK | 256 | none | 32.00 | 0.0000 | 3281.9 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_16FSK | 256 | rician3 | 32.00 | 0.2300 | 3368.9 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_16FSK | 256 | rayleigh | 32.00 | 0.6670 | 1457.2 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_16FSK | 256 | rician10 | 32.00 | 0.0060 | 4349.5 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_8FSK | 256 | rician10 | 32.00 | 0.0000 | 3281.9 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_4FSK | 256 | rician10 | 32.00 | 0.0000 | 2187.9 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_4FSK | 256 | rician3 | 32.00 | 0.0600 | 2056.7 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_8FSK | 256 | rayleigh | 32.00 | 0.3150 | 2248.0 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_8FSK | 256 | rician3 | 32.00 | 0.0540 | 3104.5 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_4FSK | 256 | rayleigh | 32.00 | 0.3940 | 1325.7 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_2FSK | 256 | none | 32.00 | 0.0000 | 1093.9 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_8PSK | 256 | none | 32.00 | 0.0000 | 2917.2 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_2FSK | 256 | rician10 | 32.00 | 0.0000 | 1093.9 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_QAM16 | 256 | none | 28.99 | 0.0000 | 7779.9 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_2FSK | 256 | rician3 | 32.00 | 0.0880 | 997.6 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_2FSK | 256 | rayleigh | 32.00 | 0.4340 | 619.2 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_8PSK | 256 | rician3 | 32.00 | 0.3310 | 1951.9 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_8PSK | 256 | rician10 | 32.00 | 0.0010 | 2914.7 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_QPSK | 256 | none | 32.00 | 0.0000 | 1945.1 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_8PSK | 256 | rayleigh | 32.00 | 0.9600 | 116.7 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_QAM64_6250 | 256 | none | 24.83 | 0.0150 | 29935.9 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_QAM16 | 256 | rician10 | 28.99 | 0.0070 | 7725.1 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_QAM16 | 256 | rician3 | 28.99 | 0.4200 | 4512.5 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_QAM64_6250 | 256 | rician10 | 24.83 | 0.4030 | 18141.0 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_QAM16 | 256 | rayleigh | 28.99 | 0.9660 | 264.5 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_QPSK | 256 | rayleigh | 32.00 | 0.8920 | 210.1 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_QPSK | 256 | rician10 | 32.00 | 0.0000 | 1944.9 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_QAM64_6250 | 256 | rician3 | 24.83 | 0.7610 | 7263.3 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_QPSK | 256 | rician3 | 32.00 | 0.2170 | 1522.9 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_QAM64_6250 | 256 | rayleigh | 24.83 | 0.9830 | 516.6 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_QAM64_12500 | 256 | none | 21.82 | 0.8980 | 6199.0 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_QAM64_12500 | 256 | rician10 | 21.82 | 0.8100 | 11549.4 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_QAM256 | 256 | none | 21.82 | 1.0000 | 0.0 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_QAM64_12500 | 256 | rician3 | 21.82 | 0.7850 | 13067.1 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_QAM256 | 256 | rician10 | 21.82 | 1.0000 | 0.0 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_QAM256 | 256 | rician3 | 21.82 | 1.0000 | 0.0 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_QAM256 | 256 | rayleigh | 21.82 | 1.0000 | 0.0 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_QAM64_12500 | 256 | rayleigh | 21.82 | 0.9520 | 2917.5 | 22 |
| HHSTA-70cm-12km | ax25 | MODE_BPSK | 256 | none | 32.00 | 0.0000 | 972.4 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_BPSK | 256 | rician3 | 32.00 | 0.1870 | 790.6 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_BPSK | 256 | rayleigh | 32.00 | 0.9120 | 85.6 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_BPSK | 256 | rician10 | 32.00 | 0.0000 | 972.5 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_QPSK_12500 | 256 | none | 21.82 | 0.0000 | 20258.0 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_QAM16_12500 | 256 | none | 21.82 | 0.0000 | 40520.6 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_8PSK_12500 | 256 | none | 21.82 | 0.0000 | 30389.3 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_8PSK_12500 | 256 | rician3 | 21.82 | 0.1660 | 25347.8 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_8PSK_12500 | 256 | rician10 | 21.82 | 0.0120 | 30022.8 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_8PSK_12500 | 256 | rayleigh | 21.82 | 0.4350 | 17169.6 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_QPSK_12500 | 256 | rician10 | 21.82 | 0.0000 | 20261.2 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_2FSK | 64 | none | 32.00 | 0.0000 | 455.5 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_QAM16_12500 | 256 | rician10 | 21.82 | 0.0430 | 38780.0 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_QAM16_12500 | 256 | rician3 | 21.82 | 0.2340 | 31035.4 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_2FSK | 64 | rician10 | 32.00 | 0.0000 | 455.5 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_4FSK | 64 | none | 32.00 | 0.0000 | 911.0 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_2FSK | 64 | rician3 | 32.00 | 0.0000 | 455.5 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_QAM16_12500 | 256 | rayleigh | 21.82 | 0.6370 | 14709.8 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_QPSK_12500 | 256 | rician3 | 21.82 | 0.0700 | 18840.0 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_4FSK | 64 | rician3 | 32.00 | 0.0000 | 911.0 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_4FSK | 64 | rician10 | 32.00 | 0.0000 | 911.0 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_QPSK_12500 | 256 | rayleigh | 21.82 | 0.2480 | 15235.8 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_8FSK | 64 | none | 32.00 | 0.0000 | 1366.5 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_4FSK | 64 | rayleigh | 32.00 | 0.0000 | 911.0 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_8FSK | 64 | rician10 | 32.00 | 0.0000 | 1366.5 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_2FSK | 64 | rayleigh | 32.00 | 0.0000 | 455.5 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_16FSK | 64 | none | 32.00 | 0.0000 | 1822.0 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_8FSK | 64 | rayleigh | 32.00 | 0.0000 | 1366.5 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_8FSK | 64 | rician3 | 32.00 | 0.0000 | 1366.5 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_16FSK | 64 | rician10 | 32.00 | 0.0000 | 1822.0 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_16FSK | 64 | rician3 | 32.00 | 0.0220 | 1781.9 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_16FSK | 64 | rayleigh | 32.00 | 0.0250 | 1776.4 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_BPSK_12500 | 256 | none | 21.82 | 0.0000 | 10129.6 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_8PSK | 64 | none | 32.00 | 0.0000 | 1214.9 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_QPSK | 64 | none | 32.00 | 0.0000 | 809.9 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_8PSK | 64 | rician10 | 32.00 | 0.0000 | 1214.9 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_8PSK | 64 | rician3 | 32.00 | 0.1760 | 1001.1 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_8PSK | 64 | rayleigh | 32.00 | 0.8080 | 233.3 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_QPSK | 64 | rician10 | 32.00 | 0.0000 | 809.9 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_QPSK | 64 | rician3 | 32.00 | 0.0830 | 742.7 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_QAM16 | 64 | none | 28.99 | 0.0000 | 3239.7 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_BPSK_12500 | 256 | rayleigh | 21.82 | 0.2850 | 7243.2 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_BPSK_12500 | 256 | rician10 | 21.82 | 0.0000 | 10130.1 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_QPSK | 64 | rayleigh | 32.00 | 1.0000 | 0.0 | 0 |
| HHSTA-70cm-12km | ax25 | MODE_BPSK_12500 | 256 | rician3 | 21.82 | 0.0570 | 9552.2 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_QAM64_6250 | 64 | none | 24.83 | 0.0000 | 12654.9 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_QAM16 | 64 | rician10 | 28.99 | 0.0010 | 3236.4 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_QAM64_6250 | 64 | rician10 | 24.83 | 0.0280 | 12300.6 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_QAM64_6250 | 64 | rician3 | 24.83 | 0.3290 | 8491.5 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_BPSK | 64 | none | 32.00 | 0.0000 | 405.0 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_QAM16 | 64 | rician3 | 28.99 | 0.1530 | 2744.0 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_QAM64_12500 | 64 | none | 21.82 | 0.0000 | 25309.8 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_QAM64_6250 | 64 | rayleigh | 24.83 | 0.7670 | 2948.6 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_QAM16 | 64 | rayleigh | 28.99 | 0.7560 | 790.5 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_QAM256 | 64 | rician3 | 21.82 | 0.9000 | 3374.6 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_QAM256 | 64 | none | 21.82 | 1.0000 | 0.0 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_QAM256 | 64 | rician10 | 21.82 | 0.9310 | 2328.5 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_QAM64_12500 | 64 | rician3 | 21.82 | 0.3540 | 16350.2 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_QAM64_12500 | 64 | rician10 | 21.82 | 0.1130 | 22449.8 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_QAM64_12500 | 64 | rayleigh | 21.82 | 1.0000 | 0.0 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_BPSK | 64 | rician10 | 32.00 | 0.0000 | 405.0 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_QAM256 | 64 | rayleigh | 21.82 | 1.0000 | 0.0 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_BPSK | 64 | rician3 | 32.00 | 0.0390 | 389.2 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_BPSK | 64 | rayleigh | 32.00 | 0.4640 | 217.1 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_8PSK_12500 | 64 | none | 21.82 | 0.0000 | 12654.9 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_QAM16_12500 | 64 | none | 21.82 | 0.0000 | 16873.2 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_QAM16_12500 | 64 | rician10 | 21.82 | 0.0010 | 16856.3 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_8PSK_12500 | 64 | rician10 | 21.82 | 0.0000 | 12654.9 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_QPSK_12500 | 64 | none | 21.82 | 0.0000 | 8436.6 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_8PSK_12500 | 64 | rician3 | 21.82 | 0.0470 | 12060.1 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_QAM16_12500 | 64 | rician3 | 21.82 | 0.0710 | 15675.2 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_8PSK_12500 | 64 | rayleigh | 21.82 | 0.2210 | 9858.2 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_QAM16_12500 | 64 | rayleigh | 21.82 | 0.2210 | 13144.2 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_QPSK_12500 | 64 | rayleigh | 21.82 | 0.1200 | 7424.2 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_QPSK_12500 | 64 | rician3 | 21.82 | 0.0130 | 8326.9 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_QPSK_12500 | 64 | rician10 | 21.82 | 0.0000 | 8436.6 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_4FSK | 256 | none | 32.00 | 0.0000 | 1671.3 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_BPSK_12500 | 64 | none | 21.82 | 0.0000 | 4218.3 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_8FSK | 256 | none | 32.00 | 0.0000 | 2507.0 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_BPSK_12500 | 64 | rician10 | 21.82 | 0.0000 | 4218.3 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_BPSK_12500 | 64 | rician3 | 21.82 | 0.0150 | 4155.0 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_BPSK_12500 | 64 | rayleigh | 21.82 | 0.0730 | 3910.4 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_4FSK | 256 | rician10 | 32.00 | 0.0000 | 1671.3 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_16FSK | 256 | none | 32.00 | 0.0000 | 3342.7 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_8FSK | 256 | rician10 | 32.00 | 0.0000 | 2507.0 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_8FSK | 256 | rician3 | 32.00 | 0.0080 | 2487.0 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_8FSK | 256 | rayleigh | 32.00 | 0.0000 | 2507.0 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_4FSK | 256 | rician3 | 32.00 | 0.0000 | 1671.3 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_4FSK | 256 | rayleigh | 32.00 | 0.0000 | 1671.3 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_2FSK | 256 | none | 32.00 | 0.0000 | 835.7 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_16FSK | 256 | rician3 | 32.00 | 0.2420 | 2533.8 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_16FSK | 256 | rician10 | 32.00 | 0.0000 | 3342.7 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_16FSK | 256 | rayleigh | 32.00 | 0.4470 | 1848.5 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_2FSK | 256 | rician10 | 32.00 | 0.0000 | 835.7 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_2FSK | 256 | rayleigh | 32.00 | 0.0000 | 835.7 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_2FSK | 256 | rician3 | 32.00 | 0.0000 | 835.7 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_QAM16 | 256 | none | 28.99 | 0.0000 | 5943.0 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_8PSK | 256 | none | 32.00 | 0.0000 | 2228.6 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_8PSK | 256 | rician3 | 32.00 | 0.7100 | 646.3 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_8PSK | 256 | rician10 | 32.00 | 0.0080 | 2210.8 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_8PSK | 256 | rayleigh | 32.00 | 0.9800 | 44.6 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_QAM64_6250 | 256 | none | 24.83 | 0.0000 | 23215.0 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_QPSK | 256 | none | 32.00 | 0.0000 | 1485.8 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_QAM16 | 256 | rician10 | 28.99 | 0.0080 | 5895.5 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_QAM64_6250 | 256 | rician10 | 24.83 | 0.1370 | 20034.5 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_QAM16 | 256 | rician3 | 28.99 | 0.6220 | 2246.5 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_QAM16 | 256 | rayleigh | 28.99 | 0.9530 | 279.3 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_QPSK | 256 | rayleigh | 32.00 | 0.9220 | 115.9 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_QPSK | 256 | rician3 | 32.00 | 0.6510 | 518.5 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_QPSK | 256 | rician10 | 32.00 | 0.0000 | 1485.8 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_QAM64_6250 | 256 | rician3 | 24.83 | 0.7150 | 6616.3 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_QAM64_12500 | 256 | none | 21.82 | 0.0000 | 46430.0 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_QAM64_6250 | 256 | rayleigh | 24.83 | 1.0000 | 0.0 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_QAM64_12500 | 256 | rician3 | 21.82 | 0.6420 | 16621.9 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_QAM64_12500 | 256 | rician10 | 21.82 | 0.3600 | 29715.2 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_QAM256 | 256 | rician10 | 21.82 | 1.0000 | 0.0 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_QAM64_12500 | 256 | rayleigh | 21.82 | 0.9480 | 2414.4 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_QAM256 | 256 | none | 21.82 | 1.0000 | 0.0 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_QAM256 | 256 | rician3 | 21.82 | 1.0000 | 0.0 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_QAM256 | 256 | rayleigh | 21.82 | 1.0000 | 0.0 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_BPSK | 256 | none | 32.00 | 0.0000 | 742.9 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_BPSK | 256 | rician10 | 32.00 | 0.0000 | 742.9 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_BPSK | 256 | rayleigh | 32.00 | 0.9140 | 63.9 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_BPSK | 256 | rician3 | 32.00 | 0.4770 | 388.5 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_8PSK_12500 | 256 | none | 21.82 | 0.0000 | 23215.0 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_QAM16_12500 | 256 | none | 21.82 | 0.0000 | 30953.3 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_QPSK_12500 | 256 | none | 21.82 | 0.0000 | 15476.7 | 0 |
| HHSTA-70cm-12km | il2p | MODE_2FSK | 64 | none | 32.00 | 0.0000 | 876.6 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_8PSK_12500 | 256 | rician10 | 21.82 | 0.0100 | 22982.8 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_8PSK_12500 | 256 | rician3 | 21.82 | 0.2400 | 17643.4 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_8PSK_12500 | 256 | rayleigh | 21.82 | 0.7220 | 6453.8 | 0 |
| HHSTA-70cm-12km | il2p | MODE_2FSK | 64 | rician10 | 32.00 | 0.0000 | 876.6 | 0 |
| HHSTA-70cm-12km | il2p | MODE_4FSK | 64 | none | 32.00 | 0.0000 | 1753.3 | 0 |
| HHSTA-70cm-12km | il2p | MODE_2FSK | 64 | rician3 | 32.00 | 0.0930 | 795.1 | 93 |
| HHSTA-70cm-12km | il2p | MODE_4FSK | 64 | rician10 | 32.00 | 0.0000 | 1753.3 | 0 |
| HHSTA-70cm-12km | il2p | MODE_4FSK | 64 | rician3 | 32.00 | 0.0290 | 1702.4 | 750 |
| HHSTA-70cm-12km | il2p | MODE_2FSK | 64 | rayleigh | 32.00 | 0.0790 | 807.4 | 79 |
| HHSTA-70cm-12km | il2p | MODE_4FSK | 64 | rayleigh | 32.00 | 0.1710 | 1453.5 | 975 |
| HHSTA-70cm-12km | il2p | MODE_8FSK | 64 | none | 32.00 | 0.0000 | 2629.9 | 0 |
| HHSTA-70cm-12km | il2p | MODE_8FSK | 64 | rician10 | 32.00 | 0.0000 | 2629.9 | 0 |
| HHSTA-70cm-12km | il2p | MODE_16FSK | 64 | none | 32.00 | 0.0000 | 3506.5 | 0 |
| HHSTA-70cm-12km | il2p | MODE_8FSK | 64 | rician3 | 32.00 | 0.0710 | 2443.2 | 647 |
| HHSTA-70cm-12km | il2p | MODE_8FSK | 64 | rayleigh | 32.00 | 0.2470 | 1980.3 | 247 |
| HHSTA-70cm-12km | il2p | MODE_16FSK | 64 | rician10 | 32.00 | 0.0130 | 3460.9 | 13 |
| HHSTA-70cm-12km | il2p | MODE_16FSK | 64 | rayleigh | 32.00 | 0.5910 | 1434.2 | 875 |
| HHSTA-70cm-12km | il2p | MODE_16FSK | 64 | rician3 | 32.00 | 0.2430 | 2654.4 | 801 |
| HHSTA-70cm-12km | fx25 | MODE_QAM16_12500 | 256 | rician10 | 21.82 | 0.0160 | 30458.1 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_QAM16_12500 | 256 | rician3 | 21.82 | 0.2540 | 23091.2 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_QPSK_12500 | 256 | rician10 | 21.82 | 0.0000 | 15476.7 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_QAM16_12500 | 256 | rayleigh | 21.82 | 0.7410 | 8016.9 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_QPSK_12500 | 256 | rician3 | 21.82 | 0.1850 | 12613.5 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_QPSK_12500 | 256 | rayleigh | 21.82 | 0.6090 | 6051.4 | 0 |
| HHSTA-70cm-12km | il2p | MODE_QPSK | 64 | none | 32.00 | 0.0000 | 1559.0 | 0 |
| HHSTA-70cm-12km | il2p | MODE_8PSK | 64 | rician10 | 32.00 | 0.0000 | 2338.6 | 0 |
| HHSTA-70cm-12km | il2p | MODE_8PSK | 64 | none | 32.00 | 0.0000 | 2338.6 | 0 |
| HHSTA-70cm-12km | il2p | MODE_QPSK | 64 | rician10 | 32.00 | 0.0000 | 1559.0 | 0 |
| HHSTA-70cm-12km | il2p | MODE_8PSK | 64 | rician3 | 32.00 | 0.4430 | 1302.6 | 778 |
| HHSTA-70cm-12km | il2p | MODE_QPSK | 64 | rayleigh | 32.00 | 0.8520 | 230.7 | 979 |
| HHSTA-70cm-12km | il2p | MODE_QPSK | 64 | rician3 | 32.00 | 0.2610 | 1152.1 | 955 |
| HHSTA-70cm-12km | il2p | MODE_8PSK | 64 | rayleigh | 32.00 | 0.9200 | 187.1 | 981 |
| HHSTA-70cm-12km | il2p | MODE_BPSK | 64 | none | 32.00 | 0.0000 | 779.5 | 0 |
| HHSTA-70cm-12km | il2p | MODE_QAM16 | 64 | none | 28.99 | 0.0000 | 6236.2 | 0 |
| HHSTA-70cm-12km | il2p | MODE_QAM64_6250 | 64 | none | 24.83 | 0.0000 | 24360.2 | 0 |
| HHSTA-70cm-12km | il2p | MODE_QAM16 | 64 | rician3 | 28.99 | 0.3860 | 3829.0 | 989 |
| HHSTA-70cm-12km | il2p | MODE_QAM16 | 64 | rician10 | 28.99 | 0.0000 | 6236.2 | 0 |
| HHSTA-70cm-12km | il2p | MODE_QAM16 | 64 | rayleigh | 28.99 | 0.8990 | 629.9 | 933 |
| HHSTA-70cm-12km | il2p | MODE_QAM64_6250 | 64 | rician3 | 24.83 | 0.5200 | 11692.9 | 831 |
| HHSTA-70cm-12km | il2p | MODE_QAM64_6250 | 64 | rician10 | 24.83 | 0.2290 | 18781.7 | 592 |
| HHSTA-70cm-12km | il2p | MODE_BPSK | 64 | rician10 | 32.00 | 0.0000 | 779.5 | 0 |
| HHSTA-70cm-12km | il2p | MODE_BPSK | 64 | rician3 | 32.00 | 0.2570 | 579.2 | 257 |
| HHSTA-70cm-12km | il2p | MODE_QAM64_6250 | 64 | rayleigh | 24.83 | 0.9690 | 755.2 | 993 |
| HHSTA-70cm-12km | il2p | MODE_QAM64_12500 | 64 | none | 21.82 | 0.2010 | 38927.5 | 515 |
| HHSTA-70cm-12km | il2p | MODE_QAM64_12500 | 64 | rician3 | 21.82 | 0.6730 | 15931.5 | 999 |
| HHSTA-70cm-12km | il2p | MODE_QAM64_12500 | 64 | rayleigh | 21.82 | 0.8690 | 6382.4 | 994 |
| HHSTA-70cm-12km | il2p | MODE_QAM64_12500 | 64 | rician10 | 21.82 | 0.5330 | 22752.4 | 996 |
| HHSTA-70cm-12km | il2p | MODE_QAM256 | 64 | none | 21.82 | 1.0000 | 0.0 | 1000 |
| HHSTA-70cm-12km | il2p | MODE_QAM256 | 64 | rician3 | 21.82 | 0.9900 | 649.6 | 1000 |
| HHSTA-70cm-12km | il2p | MODE_QAM256 | 64 | rician10 | 21.82 | 1.0000 | 0.0 | 1000 |
| HHSTA-70cm-12km | il2p | MODE_QAM256 | 64 | rayleigh | 21.82 | 1.0000 | 0.0 | 1000 |
| HHSTA-70cm-12km | fx25 | MODE_BPSK_12500 | 256 | none | 21.82 | 0.0000 | 7738.3 | 0 |
| HHSTA-70cm-12km | il2p | MODE_BPSK | 64 | rayleigh | 32.00 | 0.8020 | 154.3 | 983 |
| HHSTA-70cm-12km | il2p | MODE_8PSK_12500 | 64 | none | 21.82 | 0.0000 | 24360.1 | 0 |
| HHSTA-70cm-12km | il2p | MODE_QAM16_12500 | 64 | none | 21.82 | 0.0000 | 32480.1 | 0 |
| HHSTA-70cm-12km | il2p | MODE_QPSK_12500 | 64 | none | 21.82 | 0.0000 | 16240.0 | 0 |
| HHSTA-70cm-12km | il2p | MODE_8PSK_12500 | 64 | rician3 | 21.82 | 0.1340 | 21095.8 | 894 |
| HHSTA-70cm-12km | il2p | MODE_8PSK_12500 | 64 | rician10 | 21.82 | 0.0000 | 24360.1 | 0 |
| HHSTA-70cm-12km | il2p | MODE_QPSK_12500 | 64 | rician10 | 21.82 | 0.0000 | 16240.0 | 0 |
| HHSTA-70cm-12km | il2p | MODE_QPSK_12500 | 64 | rician3 | 21.82 | 0.1290 | 14145.1 | 129 |
| HHSTA-70cm-12km | il2p | MODE_8PSK_12500 | 64 | rayleigh | 21.82 | 0.4230 | 14055.8 | 986 |
| HHSTA-70cm-12km | il2p | MODE_QPSK_12500 | 64 | rayleigh | 21.82 | 0.3230 | 10994.5 | 959 |
| HHSTA-70cm-12km | il2p | MODE_QAM16_12500 | 64 | rician10 | 21.82 | 0.0150 | 31992.9 | 15 |
| HHSTA-70cm-12km | il2p | MODE_QAM16_12500 | 64 | rician3 | 21.82 | 0.2130 | 25561.8 | 312 |
| HHSTA-70cm-12km | il2p | MODE_QAM16_12500 | 64 | rayleigh | 21.82 | 0.5240 | 15460.5 | 642 |
| HHSTA-70cm-12km | il2p | MODE_BPSK_12500 | 64 | none | 21.82 | 0.0000 | 8120.0 | 0 |
| HHSTA-70cm-12km | il2p | MODE_BPSK_12500 | 64 | rayleigh | 21.82 | 0.3280 | 5456.6 | 970 |
| HHSTA-70cm-12km | il2p | MODE_BPSK_12500 | 64 | rician3 | 21.82 | 0.0980 | 7324.3 | 765 |
| HHSTA-70cm-12km | il2p | MODE_BPSK_12500 | 64 | rician10 | 21.82 | 0.0000 | 8120.0 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_BPSK_12500 | 256 | rician3 | 21.82 | 0.1600 | 6500.2 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_BPSK_12500 | 256 | rician10 | 21.82 | 0.0000 | 7738.3 | 0 |
| HHSTA-70cm-12km | il2p | MODE_4FSK | 256 | none | 32.00 | 0.0000 | 2136.2 | 0 |
| HHSTA-70cm-12km | fx25 | MODE_BPSK_12500 | 256 | rayleigh | 21.82 | 0.6420 | 2770.3 | 0 |
| HHSTA-70cm-12km | il2p | MODE_16FSK | 256 | none | 32.00 | 0.0000 | 4272.5 | 0 |
| HHSTA-70cm-12km | il2p | MODE_8FSK | 256 | none | 32.00 | 0.0000 | 3204.4 | 0 |
| HHSTA-70cm-12km | il2p | MODE_16FSK | 256 | rician10 | 32.00 | 0.0040 | 4255.4 | 4 |
| HHSTA-70cm-12km | il2p | MODE_8FSK | 256 | rician10 | 32.00 | 0.0000 | 3204.4 | 0 |
| HHSTA-70cm-12km | il2p | MODE_4FSK | 256 | rician3 | 32.00 | 0.0640 | 1999.5 | 64 |
| HHSTA-70cm-12km | il2p | MODE_8FSK | 256 | rician3 | 32.00 | 0.0430 | 3066.6 | 43 |
| HHSTA-70cm-12km | il2p | MODE_4FSK | 256 | rician10 | 32.00 | 0.0000 | 2136.2 | 0 |
| HHSTA-70cm-12km | il2p | MODE_2FSK | 256 | none | 32.00 | 0.0000 | 1068.1 | 0 |
| HHSTA-70cm-12km | il2p | MODE_8FSK | 256 | rayleigh | 32.00 | 0.1740 | 2646.8 | 597 |
| HHSTA-70cm-12km | il2p | MODE_16FSK | 256 | rician3 | 32.00 | 0.2880 | 3042.0 | 288 |
| HHSTA-70cm-12km | il2p | MODE_16FSK | 256 | rayleigh | 32.00 | 0.7050 | 1260.4 | 705 |
| HHSTA-70cm-12km | il2p | MODE_4FSK | 256 | rayleigh | 32.00 | 0.1420 | 1832.9 | 142 |
| HHSTA-70cm-12km | il2p | MODE_2FSK | 256 | rician3 | 32.00 | 0.0140 | 1053.2 | 14 |
| HHSTA-70cm-12km | il2p | MODE_2FSK | 256 | rayleigh | 32.00 | 0.0380 | 1027.5 | 38 |
| HHSTA-70cm-12km | il2p | MODE_2FSK | 256 | rician10 | 32.00 | 0.0000 | 1068.1 | 0 |
| HHSTA-70cm-12km | il2p | MODE_8PSK | 256 | none | 32.00 | 0.0000 | 2848.6 | 0 |
| HHSTA-70cm-12km | il2p | MODE_QAM16 | 256 | none | 28.99 | 0.0000 | 7596.3 | 0 |
| HHSTA-70cm-12km | il2p | MODE_8PSK | 256 | rician10 | 32.00 | 0.0000 | 2848.6 | 0 |
| HHSTA-70cm-12km | il2p | MODE_8PSK | 256 | rician3 | 32.00 | 0.5740 | 1213.5 | 574 |
| HHSTA-70cm-12km | il2p | MODE_QPSK | 256 | none | 32.00 | 0.0000 | 1899.1 | 0 |
| HHSTA-70cm-12km | il2p | MODE_8PSK | 256 | rayleigh | 32.00 | 0.9790 | 59.8 | 991 |
| HHSTA-70cm-12km | il2p | MODE_QAM64_6250 | 256 | none | 24.83 | 0.0000 | 29673.2 | 0 |
| HHSTA-70cm-12km | il2p | MODE_QAM16 | 256 | rician10 | 28.99 | 0.0170 | 7467.2 | 17 |
| HHSTA-70cm-12km | il2p | MODE_QAM64_6250 | 256 | rician10 | 24.83 | 0.1930 | 23946.3 | 548 |
| HHSTA-70cm-12km | il2p | MODE_QAM16 | 256 | rician3 | 28.99 | 0.4820 | 3934.9 | 482 |
| HHSTA-70cm-12km | il2p | MODE_QAM16 | 256 | rayleigh | 28.99 | 0.9680 | 243.1 | 992 |
| HHSTA-70cm-12km | il2p | MODE_QPSK | 256 | rician3 | 32.00 | 0.3940 | 1150.8 | 410 |
| HHSTA-70cm-12km | il2p | MODE_QPSK | 256 | rayleigh | 32.00 | 1.0000 | 0.0 | 1000 |
| HHSTA-70cm-12km | il2p | MODE_QPSK | 256 | rician10 | 32.00 | 0.0000 | 1899.1 | 0 |
| HHSTA-70cm-12km | il2p | MODE_QAM64_6250 | 256 | rician3 | 24.83 | 0.6290 | 11008.8 | 907 |
| HHSTA-70cm-12km | il2p | MODE_QAM64_12500 | 256 | none | 21.82 | 0.1480 | 50563.2 | 148 |
| HHSTA-70cm-12km | il2p | MODE_QAM64_6250 | 256 | rayleigh | 24.83 | 0.9780 | 652.8 | 998 |
| HHSTA-70cm-12km | il2p | MODE_QAM64_12500 | 256 | rician3 | 21.82 | 0.7110 | 17151.1 | 980 |
| HHSTA-70cm-12km | il2p | MODE_QAM256 | 256 | rician10 | 21.82 | 1.0000 | 0.0 | 1000 |
| HHSTA-70cm-12km | il2p | MODE_QAM64_12500 | 256 | rayleigh | 21.82 | 1.0000 | 0.0 | 1000 |
| HHSTA-70cm-12km | il2p | MODE_QAM64_12500 | 256 | rician10 | 21.82 | 0.5300 | 27892.9 | 697 |
| HHSTA-70cm-12km | il2p | MODE_BPSK | 256 | none | 32.00 | 0.0000 | 949.5 | 0 |
| HHSTA-70cm-12km | il2p | MODE_QAM256 | 256 | none | 21.82 | 1.0000 | 0.0 | 1000 |
| HHSTA-70cm-12km | il2p | MODE_QAM256 | 256 | rician3 | 21.82 | 0.9980 | 158.3 | 999 |
| HHSTA-70cm-12km | il2p | MODE_QAM256 | 256 | rayleigh | 21.82 | 1.0000 | 0.0 | 1000 |
| HHSTA-70cm-12km | il2p | MODE_8PSK_12500 | 256 | none | 21.82 | 0.0000 | 29673.2 | 0 |
| HHSTA-70cm-12km | il2p | MODE_BPSK | 256 | rician3 | 32.00 | 0.3060 | 659.0 | 306 |
| HHSTA-70cm-12km | il2p | MODE_BPSK | 256 | rician10 | 32.00 | 0.0040 | 945.7 | 4 |
| HHSTA-70cm-12km | il2p | MODE_BPSK | 256 | rayleigh | 32.00 | 0.9300 | 66.5 | 993 |
| HHSTA-70cm-12km | il2p | MODE_QAM16_12500 | 256 | none | 21.82 | 0.0000 | 39564.3 | 0 |
| HHSTA-70cm-12km | il2p | MODE_8PSK_12500 | 256 | rician3 | 21.82 | 0.1580 | 24984.9 | 158 |
| HHSTA-70cm-12km | il2p | MODE_8PSK_12500 | 256 | rayleigh | 21.82 | 0.4480 | 16379.6 | 922 |
| HHSTA-70cm-12km | il2p | MODE_8PSK_12500 | 256 | rician10 | 21.82 | 0.0040 | 29554.6 | 4 |
| BB-2m | ax25 | MODE_2FSK | 64 | none | 61.70 | 0.0000 | 895.9 | 0 |
| BB-2m | ax25 | MODE_2FSK | 64 | rician10 | 61.70 | 0.0000 | 895.7 | 0 |
| BB-2m | ax25 | MODE_4FSK | 64 | none | 61.70 | 0.0000 | 1791.8 | 0 |
| HHSTA-70cm-12km | il2p | MODE_QPSK_12500 | 256 | none | 21.82 | 0.0000 | 19782.1 | 0 |
| BB-2m | ax25 | MODE_2FSK | 64 | rayleigh | 61.70 | 0.0650 | 837.8 | 0 |
| BB-2m | ax25 | MODE_4FSK | 64 | rician10 | 61.70 | 0.0000 | 1792.0 | 0 |
| BB-2m | ax25 | MODE_4FSK | 64 | rician3 | 61.70 | 0.0140 | 1766.9 | 0 |
| BB-2m | ax25 | MODE_2FSK | 64 | rician3 | 61.70 | 0.0040 | 892.4 | 0 |
| BB-2m | ax25 | MODE_8FSK | 64 | none | 61.70 | 0.0000 | 2687.4 | 0 |
| HHSTA-70cm-12km | il2p | MODE_QAM16_12500 | 256 | rician10 | 21.82 | 0.0160 | 38931.3 | 16 |
| BB-2m | ax25 | MODE_4FSK | 64 | rayleigh | 61.70 | 0.0810 | 1646.4 | 0 |
| BB-2m | ax25 | MODE_8FSK | 64 | rician10 | 61.70 | 0.0000 | 2687.6 | 0 |
| BB-2m | ax25 | MODE_8FSK | 64 | rician3 | 61.70 | 0.0030 | 2679.8 | 0 |
| BB-2m | ax25 | MODE_16FSK | 64 | none | 61.70 | 0.0000 | 3583.4 | 0 |
| BB-2m | ax25 | MODE_16FSK | 64 | rician10 | 61.70 | 0.0000 | 3582.9 | 0 |
| BB-2m | ax25 | MODE_16FSK | 64 | rician3 | 61.70 | 0.0220 | 3505.0 | 0 |
| HHSTA-70cm-12km | il2p | MODE_QPSK_12500 | 256 | rayleigh | 21.82 | 0.4320 | 11236.3 | 432 |
| BB-2m | ax25 | MODE_8FSK | 64 | rayleigh | 61.70 | 0.0740 | 2488.5 | 0 |
| HHSTA-70cm-12km | il2p | MODE_QPSK_12500 | 256 | rician3 | 21.82 | 0.0870 | 18061.1 | 87 |
| HHSTA-70cm-12km | il2p | MODE_QAM16_12500 | 256 | rayleigh | 21.82 | 0.6260 | 14797.0 | 626 |
| HHSTA-70cm-12km | il2p | MODE_QPSK_12500 | 256 | rician10 | 21.82 | 0.0000 | 19782.1 | 0 |
| BB-2m | ax25 | MODE_16FSK | 64 | rayleigh | 61.70 | 0.1650 | 2992.2 | 0 |
| HHSTA-70cm-12km | il2p | MODE_QAM16_12500 | 256 | rician3 | 21.82 | 0.1820 | 32363.6 | 182 |
| BB-2m | ax25 | MODE_8PSK | 64 | none | 61.70 | 0.0000 | 2389.7 | 0 |
| BB-2m | ax25 | MODE_8PSK | 64 | rician3 | 61.70 | 0.1480 | 2036.2 | 0 |
| BB-2m | ax25 | MODE_8PSK | 64 | rician10 | 61.70 | 0.0020 | 2384.9 | 0 |
| BB-2m | ax25 | MODE_8PSK | 64 | rayleigh | 61.70 | 0.7860 | 511.5 | 0 |
| BB-2m | ax25 | MODE_QPSK | 64 | none | 61.70 | 0.0000 | 1593.6 | 0 |
| BB-2m | ax25 | MODE_QPSK | 64 | rician3 | 61.70 | 0.0610 | 1496.2 | 0 |
| BB-2m | ax25 | MODE_QPSK | 64 | rician10 | 61.70 | 0.0000 | 1593.3 | 0 |
| BB-2m | ax25 | MODE_QPSK | 64 | rayleigh | 61.70 | 0.5580 | 704.3 | 0 |
| BB-2m | ax25 | MODE_QAM16 | 64 | none | 58.69 | 0.0000 | 6372.6 | 0 |
| BB-2m | ax25 | MODE_QAM64_6250 | 64 | none | 54.54 | 0.0000 | 24894.4 | 0 |
| BB-2m | ax25 | MODE_QAM16 | 64 | rician3 | 58.69 | 0.2330 | 4887.4 | 0 |
| BB-2m | ax25 | MODE_QAM64_6250 | 64 | rician10 | 54.54 | 0.0030 | 24819.7 | 0 |
| BB-2m | ax25 | MODE_QAM16 | 64 | rayleigh | 58.69 | 0.8120 | 1198.2 | 0 |
| BB-2m | ax25 | MODE_QAM16 | 64 | rician10 | 58.69 | 0.0020 | 6360.2 | 0 |
| BB-2m | ax25 | MODE_QAM64_6250 | 64 | rician3 | 54.54 | 0.2590 | 18447.2 | 0 |
| BB-2m | ax25 | MODE_QAM64_6250 | 64 | rayleigh | 54.54 | 0.9050 | 2364.6 | 0 |
| BB-2m | ax25 | MODE_BPSK | 64 | none | 61.70 | 0.0000 | 796.6 | 0 |
| HHSTA-70cm-12km | il2p | MODE_BPSK_12500 | 256 | none | 21.82 | 0.0000 | 9891.1 | 0 |
| BB-2m | ax25 | MODE_BPSK | 64 | rician10 | 61.70 | 0.0000 | 796.6 | 0 |
| BB-2m | ax25 | MODE_BPSK | 64 | rician3 | 61.70 | 0.0520 | 755.1 | 0 |
| BB-2m | ax25 | MODE_BPSK | 64 | rayleigh | 61.70 | 0.5100 | 390.4 | 0 |
| BB-2m | ax25 | MODE_8FSK | 256 | none | 61.70 | 0.0000 | 3281.6 | 0 |
| HHSTA-70cm-12km | il2p | MODE_BPSK_12500 | 256 | rician10 | 21.82 | 0.0000 | 9891.1 | 0 |
| BB-2m | ax25 | MODE_16FSK | 256 | none | 61.70 | 0.0000 | 4376.1 | 0 |
| BB-2m | ax25 | MODE_4FSK | 256 | none | 61.70 | 0.0000 | 2187.9 | 0 |
| HHSTA-70cm-12km | il2p | MODE_BPSK_12500 | 256 | rayleigh | 21.82 | 0.4770 | 5173.0 | 477 |
| BB-2m | ax25 | MODE_8FSK | 256 | rician10 | 61.70 | 0.0000 | 3281.8 | 0 |
| BB-2m | ax25 | MODE_8FSK | 256 | rician3 | 61.70 | 0.0200 | 3216.3 | 0 |
| BB-2m | ax25 | MODE_8FSK | 256 | rayleigh | 61.70 | 0.2200 | 2559.5 | 0 |
| BB-2m | ax25 | MODE_4FSK | 256 | rayleigh | 61.70 | 0.2420 | 1658.5 | 0 |
| BB-2m | ax25 | MODE_4FSK | 256 | rician3 | 61.70 | 0.0230 | 2137.3 | 0 |
| BB-2m | ax25 | MODE_4FSK | 256 | rician10 | 61.70 | 0.0000 | 2187.8 | 0 |
| HHSTA-70cm-12km | il2p | MODE_BPSK_12500 | 256 | rician3 | 21.82 | 0.1040 | 8862.4 | 104 |
| BB-2m | ax25 | MODE_16FSK | 256 | rician10 | 61.70 | 0.0000 | 4375.8 | 0 |
| BB-2m | ax25 | MODE_16FSK | 256 | rayleigh | 61.70 | 0.4090 | 2586.1 | 0 |
| BB-2m | ax25 | MODE_16FSK | 256 | rician3 | 61.70 | 0.0500 | 4156.9 | 0 |
| BB-2m | ax25 | MODE_2FSK | 256 | none | 61.70 | 0.0000 | 1094.0 | 0 |
| BB-2m | ax25 | MODE_2FSK | 256 | rician10 | 61.70 | 0.0000 | 1093.8 | 0 |
| BB-2m | ax25 | MODE_2FSK | 256 | rician3 | 61.70 | 0.0260 | 1065.5 | 0 |
| BB-2m | ax25 | MODE_2FSK | 256 | rayleigh | 61.70 | 0.2280 | 844.4 | 0 |
| BB-2m | ax25 | MODE_QAM16 | 256 | none | 58.69 | 0.0000 | 7779.1 | 0 |
| BB-2m | ax25 | MODE_8PSK | 256 | none | 61.70 | 0.0000 | 2917.7 | 0 |
| BB-2m | ax25 | MODE_QPSK | 256 | none | 61.70 | 0.0000 | 1944.8 | 0 |
| BB-2m | ax25 | MODE_8PSK | 256 | rician10 | 61.70 | 0.0000 | 2917.3 | 0 |
| BB-2m | ax25 | MODE_QAM16 | 256 | rician3 | 58.69 | 0.3340 | 5181.6 | 0 |
| BB-2m | ax25 | MODE_8PSK | 256 | rayleigh | 61.70 | 0.9700 | 87.5 | 0 |
| BB-2m | ax25 | MODE_8PSK | 256 | rician3 | 61.70 | 0.2760 | 2112.2 | 0 |
| BB-2m | ax25 | MODE_QAM16 | 256 | rician10 | 58.69 | 0.0030 | 7757.2 | 0 |
| BB-2m | ax25 | MODE_QAM64_6250 | 256 | none | 54.54 | 0.0000 | 30391.6 | 0 |
| BB-2m | ax25 | MODE_QPSK | 256 | rician10 | 61.70 | 0.0000 | 1945.0 | 0 |
| BB-2m | ax25 | MODE_QAM16 | 256 | rayleigh | 58.69 | 0.9430 | 443.4 | 0 |
| BB-2m | ax25 | MODE_QAM64_6250 | 256 | rician10 | 54.54 | 0.0080 | 30146.7 | 0 |
| BB-2m | fx25 | MODE_4FSK | 64 | none | 61.70 | 0.0000 | 911.0 | 0 |
| BB-2m | ax25 | MODE_QPSK | 256 | rayleigh | 61.70 | 0.8980 | 198.4 | 0 |
| BB-2m | ax25 | MODE_QAM64_6250 | 256 | rayleigh | 54.54 | 0.9640 | 1093.9 | 0 |
| BB-2m | ax25 | MODE_QAM64_6250 | 256 | rician3 | 54.54 | 0.4770 | 15894.6 | 0 |
| BB-2m | fx25 | MODE_4FSK | 64 | rician10 | 61.70 | 0.0000 | 911.0 | 0 |
| BB-2m | fx25 | MODE_4FSK | 64 | rician3 | 61.70 | 0.0000 | 911.0 | 0 |
| BB-2m | ax25 | MODE_QPSK | 256 | rician3 | 61.70 | 0.1880 | 1579.2 | 0 |
| BB-2m | fx25 | MODE_2FSK | 64 | none | 61.70 | 0.0000 | 455.5 | 0 |
| BB-2m | fx25 | MODE_8FSK | 64 | none | 61.70 | 0.0000 | 1366.5 | 0 |
| BB-2m | fx25 | MODE_16FSK | 64 | none | 61.70 | 0.0000 | 1822.0 | 0 |
| BB-2m | fx25 | MODE_2FSK | 64 | rician3 | 61.70 | 0.0000 | 455.5 | 0 |
| BB-2m | fx25 | MODE_16FSK | 64 | rician3 | 61.70 | 0.0000 | 1822.0 | 0 |
| BB-2m | fx25 | MODE_2FSK | 64 | rayleigh | 61.70 | 0.0000 | 455.5 | 0 |
| BB-2m | fx25 | MODE_2FSK | 64 | rician10 | 61.70 | 0.0000 | 455.5 | 0 |
| BB-2m | fx25 | MODE_8FSK | 64 | rician10 | 61.70 | 0.0000 | 1366.5 | 0 |
| BB-2m | fx25 | MODE_16FSK | 64 | rician10 | 61.70 | 0.0000 | 1822.0 | 0 |
| BB-2m | fx25 | MODE_8FSK | 64 | rician3 | 61.70 | 0.0000 | 1366.5 | 0 |
| BB-2m | fx25 | MODE_4FSK | 64 | rayleigh | 61.70 | 0.0000 | 911.0 | 0 |
| BB-2m | fx25 | MODE_8FSK | 64 | rayleigh | 61.70 | 0.0000 | 1366.5 | 0 |
| BB-2m | fx25 | MODE_16FSK | 64 | rayleigh | 61.70 | 0.0010 | 1820.2 | 0 |
| BB-2m | ax25 | MODE_BPSK | 256 | none | 61.70 | 0.0000 | 972.5 | 0 |
| BB-2m | fx25 | MODE_8PSK | 64 | none | 61.70 | 0.0000 | 1214.9 | 0 |
| BB-2m | fx25 | MODE_8PSK | 64 | rician3 | 61.70 | 0.1580 | 1022.9 | 0 |
| BB-2m | fx25 | MODE_8PSK | 64 | rician10 | 61.70 | 0.0000 | 1214.9 | 0 |
| BB-2m | ax25 | MODE_BPSK | 256 | rician3 | 61.70 | 0.1710 | 806.1 | 0 |
| BB-2m | fx25 | MODE_QPSK | 64 | none | 61.70 | 0.0000 | 809.9 | 0 |
| BB-2m | fx25 | MODE_8PSK | 64 | rayleigh | 61.70 | 0.8270 | 210.2 | 0 |
| BB-2m | ax25 | MODE_BPSK | 256 | rician10 | 61.70 | 0.0000 | 972.5 | 0 |
| BB-2m | ax25 | MODE_BPSK | 256 | rayleigh | 61.70 | 0.8790 | 117.7 | 0 |
| BB-2m | fx25 | MODE_QAM16 | 64 | none | 58.69 | 0.0000 | 3239.7 | 0 |
| BB-2m | fx25 | MODE_QPSK | 64 | rayleigh | 61.70 | 0.5800 | 340.2 | 0 |
| BB-2m | fx25 | MODE_QPSK | 64 | rician10 | 61.70 | 0.0000 | 809.9 | 0 |
| BB-2m | fx25 | MODE_QPSK | 64 | rician3 | 61.70 | 0.0830 | 742.7 | 0 |
| BB-2m | fx25 | MODE_QAM64_6250 | 64 | none | 54.54 | 0.0000 | 12654.9 | 0 |
| BB-2m | fx25 | MODE_QAM16 | 64 | rician10 | 58.69 | 0.0000 | 3239.7 | 0 |
| BB-2m | fx25 | MODE_QAM64_6250 | 64 | rician10 | 54.54 | 0.0000 | 12654.9 | 0 |
| BB-2m | fx25 | MODE_QAM64_6250 | 64 | rician3 | 54.54 | 0.2140 | 9946.8 | 0 |
| BB-2m | fx25 | MODE_QAM64_6250 | 64 | rayleigh | 54.54 | 0.7750 | 2847.4 | 0 |
| BB-2m | fx25 | MODE_QAM16 | 64 | rician3 | 58.69 | 0.1480 | 2760.2 | 0 |
| BB-2m | fx25 | MODE_QAM16 | 64 | rayleigh | 58.69 | 0.7350 | 858.5 | 0 |
| BB-2m | fx25 | MODE_BPSK | 64 | none | 61.70 | 0.0000 | 405.0 | 0 |
| BB-2m | fx25 | MODE_BPSK | 64 | rician3 | 61.70 | 0.0530 | 383.5 | 0 |
| BB-2m | fx25 | MODE_BPSK | 64 | rician10 | 61.70 | 0.0000 | 405.0 | 0 |
| BB-2m | fx25 | MODE_BPSK | 64 | rayleigh | 61.70 | 0.4790 | 211.0 | 0 |
| BB-2m | fx25 | MODE_4FSK | 256 | none | 61.70 | 0.0000 | 1671.3 | 0 |
| BB-2m | fx25 | MODE_8FSK | 256 | none | 61.70 | 0.0000 | 2507.0 | 0 |
| BB-2m | fx25 | MODE_16FSK | 256 | none | 61.70 | 0.0000 | 3342.7 | 0 |
| BB-2m | fx25 | MODE_8FSK | 256 | rician10 | 61.70 | 0.0000 | 2507.0 | 0 |
| BB-2m | fx25 | MODE_8FSK | 256 | rayleigh | 61.70 | 0.0000 | 2507.0 | 0 |
| BB-2m | fx25 | MODE_8FSK | 256 | rician3 | 61.70 | 0.0000 | 2507.0 | 0 |
| BB-2m | fx25 | MODE_4FSK | 256 | rician10 | 61.70 | 0.0000 | 1671.3 | 0 |
| BB-2m | fx25 | MODE_16FSK | 256 | rician10 | 61.70 | 0.0000 | 3342.7 | 0 |
| BB-2m | fx25 | MODE_2FSK | 256 | none | 61.70 | 0.0000 | 835.7 | 0 |
| BB-2m | fx25 | MODE_16FSK | 256 | rayleigh | 61.70 | 0.0160 | 3289.2 | 0 |
| BB-2m | fx25 | MODE_4FSK | 256 | rayleigh | 61.70 | 0.0000 | 1671.3 | 0 |
| BB-2m | fx25 | MODE_16FSK | 256 | rician3 | 61.70 | 0.0000 | 3342.7 | 0 |
| BB-2m | fx25 | MODE_4FSK | 256 | rician3 | 61.70 | 0.0000 | 1671.3 | 0 |
| BB-2m | fx25 | MODE_2FSK | 256 | rician10 | 61.70 | 0.0000 | 835.7 | 0 |
| BB-2m | fx25 | MODE_2FSK | 256 | rician3 | 61.70 | 0.0000 | 835.7 | 0 |
| BB-2m | fx25 | MODE_2FSK | 256 | rayleigh | 61.70 | 0.0000 | 835.7 | 0 |
| BB-2m | fx25 | MODE_QAM16 | 256 | none | 58.69 | 0.0000 | 5943.0 | 0 |
| BB-2m | fx25 | MODE_8PSK | 256 | none | 61.70 | 0.0000 | 2228.6 | 0 |
| BB-2m | fx25 | MODE_8PSK | 256 | rician3 | 61.70 | 0.7740 | 503.7 | 0 |
| BB-2m | fx25 | MODE_8PSK | 256 | rician10 | 61.70 | 0.0150 | 2195.2 | 0 |
| BB-2m | fx25 | MODE_8PSK | 256 | rayleigh | 61.70 | 0.9730 | 60.2 | 0 |
| BB-2m | fx25 | MODE_QAM16 | 256 | rician10 | 58.69 | 0.0090 | 5889.5 | 0 |
| BB-2m | fx25 | MODE_QPSK | 256 | none | 61.70 | 0.0000 | 1485.8 | 0 |
| BB-2m | fx25 | MODE_QAM64_6250 | 256 | none | 54.54 | 0.0000 | 23215.0 | 0 |
| BB-2m | fx25 | MODE_QAM16 | 256 | rician3 | 58.69 | 0.6230 | 2240.5 | 0 |
| BB-2m | fx25 | MODE_QAM16 | 256 | rayleigh | 58.69 | 0.9480 | 309.0 | 0 |
| BB-2m | il2p | MODE_2FSK | 64 | none | 61.70 | 0.0000 | 876.6 | 0 |
| BB-2m | fx25 | MODE_QAM64_6250 | 256 | rician10 | 54.54 | 0.0080 | 23029.3 | 0 |
| BB-2m | fx25 | MODE_QPSK | 256 | rician10 | 61.70 | 0.0000 | 1485.8 | 0 |
| BB-2m | il2p | MODE_4FSK | 64 | none | 61.70 | 0.0000 | 1753.3 | 0 |
| BB-2m | il2p | MODE_2FSK | 64 | rician10 | 61.70 | 0.0000 | 876.6 | 0 |
| BB-2m | il2p | MODE_2FSK | 64 | rician3 | 61.70 | 0.0000 | 876.6 | 0 |
| BB-2m | il2p | MODE_4FSK | 64 | rician10 | 61.70 | 0.0000 | 1753.3 | 0 |
| BB-2m | il2p | MODE_4FSK | 64 | rician3 | 61.70 | 0.0000 | 1753.3 | 0 |
| BB-2m | il2p | MODE_4FSK | 64 | rayleigh | 61.70 | 0.0300 | 1700.7 | 30 |
| BB-2m | il2p | MODE_8FSK | 64 | none | 61.70 | 0.0000 | 2629.9 | 0 |
| BB-2m | il2p | MODE_2FSK | 64 | rayleigh | 61.70 | 0.0020 | 874.9 | 2 |
| BB-2m | fx25 | MODE_QPSK | 256 | rician3 | 61.70 | 0.6350 | 542.3 | 0 |
| BB-2m | il2p | MODE_8FSK | 64 | rician10 | 61.70 | 0.0000 | 2629.9 | 0 |
| BB-2m | il2p | MODE_8FSK | 64 | rician3 | 61.70 | 0.0010 | 2627.3 | 1 |
| BB-2m | il2p | MODE_16FSK | 64 | none | 61.70 | 0.0000 | 3506.5 | 0 |
| BB-2m | il2p | MODE_16FSK | 64 | rician3 | 61.70 | 0.0400 | 3366.3 | 40 |
| BB-2m | il2p | MODE_16FSK | 64 | rician10 | 61.70 | 0.0000 | 3506.5 | 0 |
| BB-2m | il2p | MODE_8FSK | 64 | rayleigh | 61.70 | 0.0950 | 2380.1 | 95 |
| BB-2m | fx25 | MODE_QPSK | 256 | rayleigh | 61.70 | 0.9410 | 87.7 | 0 |
| BB-2m | fx25 | MODE_BPSK | 256 | none | 61.70 | 0.0000 | 742.9 | 0 |
| BB-2m | il2p | MODE_16FSK | 64 | rayleigh | 61.70 | 0.3100 | 2419.5 | 818 |
| BB-2m | fx25 | MODE_QAM64_6250 | 256 | rician3 | 54.54 | 0.5970 | 9355.6 | 0 |
| BB-2m | fx25 | MODE_QAM64_6250 | 256 | rayleigh | 54.54 | 0.9540 | 1067.9 | 0 |
| BB-2m | il2p | MODE_8PSK | 64 | none | 61.70 | 0.0000 | 2338.6 | 0 |
| BB-2m | il2p | MODE_8PSK | 64 | rician10 | 61.70 | 0.0000 | 2338.6 | 0 |
| BB-2m | il2p | MODE_8PSK | 64 | rician3 | 61.70 | 0.4130 | 1372.7 | 413 |
| BB-2m | il2p | MODE_QAM16 | 64 | none | 58.69 | 0.0000 | 6236.2 | 0 |
| BB-2m | il2p | MODE_QPSK | 64 | none | 61.70 | 0.0000 | 1559.0 | 0 |
| BB-2m | il2p | MODE_QPSK | 64 | rayleigh | 61.70 | 0.8700 | 202.7 | 963 |
| BB-2m | il2p | MODE_8PSK | 64 | rayleigh | 61.70 | 0.9270 | 170.7 | 1000 |
| BB-2m | il2p | MODE_QPSK | 64 | rician3 | 61.70 | 0.2410 | 1183.3 | 270 |
| BB-2m | il2p | MODE_QPSK | 64 | rician10 | 61.70 | 0.0000 | 1559.0 | 0 |
| BB-2m | il2p | MODE_QAM16 | 64 | rician10 | 58.69 | 0.0000 | 6236.2 | 0 |
| BB-2m | il2p | MODE_QAM16 | 64 | rician3 | 58.69 | 0.4000 | 3741.7 | 403 |
| BB-2m | il2p | MODE_QAM64_6250 | 64 | none | 54.54 | 0.0000 | 24360.2 | 0 |
| BB-2m | il2p | MODE_QAM16 | 64 | rayleigh | 58.69 | 0.8720 | 798.2 | 887 |
| BB-2m | il2p | MODE_QAM64_6250 | 64 | rician10 | 54.54 | 0.0130 | 24043.5 | 13 |
| BB-2m | il2p | MODE_QAM64_6250 | 64 | rician3 | 54.54 | 0.2710 | 17758.6 | 271 |
| BB-2m | il2p | MODE_QAM64_6250 | 64 | rayleigh | 54.54 | 0.9670 | 803.9 | 998 |
| BB-2m | il2p | MODE_BPSK | 64 | none | 61.70 | 0.0000 | 779.5 | 0 |
| BB-2m | il2p | MODE_BPSK | 64 | rayleigh | 61.70 | 0.8520 | 115.4 | 990 |
| BB-2m | il2p | MODE_BPSK | 64 | rician10 | 61.70 | 0.0000 | 779.5 | 0 |
| BB-2m | il2p | MODE_BPSK | 64 | rician3 | 61.70 | 0.2270 | 602.6 | 227 |
| BB-2m | il2p | MODE_8FSK | 256 | none | 61.70 | 0.0000 | 3204.4 | 0 |
| BB-2m | il2p | MODE_4FSK | 256 | none | 61.70 | 0.0000 | 2136.2 | 0 |
| BB-2m | il2p | MODE_16FSK | 256 | none | 61.70 | 0.0000 | 4272.5 | 0 |
| BB-2m | il2p | MODE_8FSK | 256 | rician10 | 61.70 | 0.0000 | 3204.4 | 0 |
| BB-2m | il2p | MODE_4FSK | 256 | rician10 | 61.70 | 0.0000 | 2136.2 | 0 |
| BB-2m | il2p | MODE_4FSK | 256 | rician3 | 61.70 | 0.0050 | 2125.6 | 5 |
| BB-2m | il2p | MODE_8FSK | 256 | rician3 | 61.70 | 0.0000 | 3204.4 | 0 |
| BB-2m | il2p | MODE_8FSK | 256 | rayleigh | 61.70 | 0.0380 | 3082.6 | 947 |
| BB-2m | il2p | MODE_4FSK | 256 | rayleigh | 61.70 | 0.0370 | 2057.2 | 37 |
| BB-2m | fx25 | MODE_BPSK | 256 | rician10 | 61.70 | 0.0000 | 742.9 | 0 |
| BB-2m | il2p | MODE_16FSK | 256 | rician10 | 61.70 | 0.0000 | 4272.5 | 0 |
| BB-2m | fx25 | MODE_BPSK | 256 | rayleigh | 61.70 | 0.9090 | 67.6 | 0 |
| BB-2m | fx25 | MODE_BPSK | 256 | rician3 | 61.70 | 0.5280 | 350.6 | 0 |
| BB-2m | il2p | MODE_2FSK | 256 | none | 61.70 | 0.0000 | 1068.1 | 0 |
| BB-2m | il2p | MODE_16FSK | 256 | rician3 | 61.70 | 0.0390 | 4105.9 | 39 |
| BB-2m | il2p | MODE_16FSK | 256 | rayleigh | 61.70 | 0.3450 | 2798.5 | 345 |
| BB-2m | il2p | MODE_2FSK | 256 | rician3 | 61.70 | 0.0000 | 1068.1 | 0 |
| BB-2m | il2p | MODE_2FSK | 256 | rician10 | 61.70 | 0.0000 | 1068.1 | 0 |
| BB-2m | il2p | MODE_2FSK | 256 | rayleigh | 61.70 | 0.0020 | 1066.0 | 2 |
| BB-2m | il2p | MODE_QAM16 | 256 | none | 58.69 | 0.0000 | 7596.3 | 0 |
| BB-2m | il2p | MODE_QPSK | 256 | none | 61.70 | 0.0000 | 1899.1 | 0 |
| BB-2m | il2p | MODE_8PSK | 256 | none | 61.70 | 0.0000 | 2848.6 | 0 |
| BB-2m | il2p | MODE_8PSK | 256 | rician3 | 61.70 | 0.5770 | 1205.0 | 577 |
| BB-2m | il2p | MODE_8PSK | 256 | rician10 | 61.70 | 0.0000 | 2848.6 | 0 |
| BB-2m | il2p | MODE_8PSK | 256 | rayleigh | 61.70 | 0.9770 | 65.5 | 991 |
| BB-2m | il2p | MODE_QAM64_6250 | 256 | none | 54.54 | 0.0000 | 29673.2 | 0 |
| BB-2m | il2p | MODE_QAM16 | 256 | rician10 | 58.69 | 0.0120 | 7505.2 | 12 |
| BB-70cm | ax25 | MODE_2FSK | 64 | none | 56.21 | 0.0000 | 895.9 | 0 |
| BB-2m | il2p | MODE_QAM64_6250 | 256 | rician10 | 54.54 | 0.0210 | 29050.1 | 21 |
| BB-2m | il2p | MODE_QAM16 | 256 | rayleigh | 58.69 | 0.9640 | 273.5 | 986 |
| BB-2m | il2p | MODE_QAM16 | 256 | rician3 | 58.69 | 0.4900 | 3874.1 | 490 |
| BB-2m | il2p | MODE_QAM64_6250 | 256 | rician3 | 54.54 | 0.4290 | 16943.4 | 728 |
| BB-70cm | ax25 | MODE_2FSK | 64 | rician10 | 56.21 | 0.0000 | 895.7 | 0 |
| BB-2m | il2p | MODE_QPSK | 256 | rician10 | 61.70 | 0.0000 | 1899.1 | 0 |
| BB-70cm | ax25 | MODE_4FSK | 64 | none | 56.21 | 0.0000 | 1791.7 | 0 |
| BB-70cm | ax25 | MODE_8FSK | 64 | none | 56.21 | 0.0000 | 2688.3 | 0 |
| BB-70cm | ax25 | MODE_4FSK | 64 | rician10 | 56.21 | 0.0000 | 1791.7 | 0 |
| BB-70cm | ax25 | MODE_4FSK | 64 | rayleigh | 56.21 | 0.0830 | 1643.3 | 0 |
| BB-70cm | ax25 | MODE_4FSK | 64 | rician3 | 56.21 | 0.0080 | 1777.1 | 0 |
| BB-70cm | ax25 | MODE_2FSK | 64 | rician3 | 56.21 | 0.0050 | 891.5 | 0 |
| BB-2m | il2p | MODE_QAM64_6250 | 256 | rayleigh | 54.54 | 0.9680 | 949.5 | 989 |
| BB-70cm | ax25 | MODE_2FSK | 64 | rayleigh | 56.21 | 0.0680 | 835.0 | 0 |
| BB-70cm | ax25 | MODE_8FSK | 64 | rician3 | 56.21 | 0.0070 | 2669.1 | 0 |
| BB-70cm | ax25 | MODE_8FSK | 64 | rayleigh | 56.21 | 0.0660 | 2510.7 | 0 |
| BB-70cm | ax25 | MODE_8FSK | 64 | rician10 | 56.21 | 0.0000 | 2687.7 | 0 |
| BB-70cm | ax25 | MODE_16FSK | 64 | none | 56.21 | 0.0000 | 3583.2 | 0 |
| BB-70cm | ax25 | MODE_16FSK | 64 | rician10 | 56.21 | 0.0000 | 3583.2 | 0 |
| BB-70cm | ax25 | MODE_16FSK | 64 | rician3 | 56.21 | 0.0300 | 3475.9 | 0 |
| BB-70cm | ax25 | MODE_16FSK | 64 | rayleigh | 56.21 | 0.1510 | 3042.7 | 0 |
| BB-2m | il2p | MODE_QPSK | 256 | rician3 | 61.70 | 0.4080 | 1124.3 | 475 |
| BB-2m | il2p | MODE_QPSK | 256 | rayleigh | 61.70 | 0.9340 | 125.3 | 980 |
| BB-70cm | ax25 | MODE_8PSK | 64 | none | 56.21 | 0.0000 | 2390.2 | 0 |
| BB-70cm | ax25 | MODE_8PSK | 64 | rician10 | 56.21 | 0.0010 | 2388.0 | 0 |
| BB-70cm | ax25 | MODE_8PSK | 64 | rician3 | 56.21 | 0.1420 | 2050.6 | 0 |
| BB-70cm | ax25 | MODE_8PSK | 64 | rayleigh | 56.21 | 0.7750 | 537.8 | 0 |
| BB-70cm | ax25 | MODE_QPSK | 64 | none | 56.21 | 0.0000 | 1593.3 | 0 |
| BB-70cm | ax25 | MODE_QPSK | 64 | rician10 | 56.21 | 0.0000 | 1593.2 | 0 |
| BB-70cm | ax25 | MODE_QPSK | 64 | rician3 | 56.21 | 0.0700 | 1481.7 | 0 |
| BB-70cm | ax25 | MODE_QPSK | 64 | rayleigh | 56.21 | 0.5850 | 661.1 | 0 |
| BB-70cm | ax25 | MODE_QAM16 | 64 | none | 53.20 | 0.0000 | 6374.0 | 0 |
| BB-70cm | ax25 | MODE_QAM16 | 64 | rician10 | 53.20 | 0.0020 | 6359.7 | 0 |
| BB-70cm | ax25 | MODE_QAM64_6250 | 64 | none | 49.04 | 0.0000 | 24896.9 | 0 |
| BB-70cm | ax25 | MODE_QAM16 | 64 | rician3 | 53.20 | 0.2500 | 4779.4 | 0 |
| BB-70cm | ax25 | MODE_QAM16 | 64 | rayleigh | 53.20 | 0.7880 | 1351.1 | 0 |
| BB-70cm | ax25 | MODE_QAM64_6250 | 64 | rician3 | 49.04 | 0.2620 | 18372.5 | 0 |
| BB-70cm | ax25 | MODE_QAM64_6250 | 64 | rician10 | 49.04 | 0.0040 | 24793.1 | 0 |
| BB-2m | il2p | MODE_BPSK | 256 | none | 61.70 | 0.0000 | 949.5 | 0 |
| BB-70cm | ax25 | MODE_QAM64_6250 | 64 | rayleigh | 49.04 | 1.0000 | 0.0 | 0 |
| BB-70cm | ax25 | MODE_BPSK | 64 | none | 56.21 | 0.0000 | 796.6 | 0 |
| BB-70cm | ax25 | MODE_QAM64_12500 | 64 | none | 46.03 | 0.0000 | 49792.3 | 0 |
| BB-70cm | ax25 | MODE_QAM64_12500 | 64 | rician10 | 46.03 | 0.0000 | 49789.6 | 0 |
| BB-70cm | ax25 | MODE_QAM256 | 64 | none | 46.03 | 0.0000 | 66374.9 | 0 |
| BB-70cm | ax25 | MODE_QAM64_12500 | 64 | rayleigh | 46.03 | 1.0000 | 0.0 | 0 |
| BB-70cm | ax25 | MODE_BPSK | 64 | rician10 | 56.21 | 0.0000 | 796.6 | 0 |
| BB-70cm | ax25 | MODE_QAM64_12500 | 64 | rician3 | 46.03 | 0.2590 | 36893.8 | 0 |
| BB-70cm | ax25 | MODE_QAM256 | 64 | rician10 | 46.03 | 0.0410 | 63672.0 | 0 |
| BB-70cm | ax25 | MODE_QAM256 | 64 | rician3 | 46.03 | 0.4350 | 37516.2 | 0 |
| BB-70cm | ax25 | MODE_QAM256 | 64 | rayleigh | 46.03 | 0.9890 | 730.3 | 0 |
| BB-70cm | ax25 | MODE_BPSK | 64 | rician3 | 56.21 | 0.0700 | 740.7 | 0 |
| BB-70cm | ax25 | MODE_BPSK | 64 | rayleigh | 56.21 | 0.5270 | 376.8 | 0 |
| BB-70cm | ax25 | MODE_8PSK_12500 | 64 | none | 46.03 | 0.0000 | 24890.4 | 0 |
| BB-70cm | ax25 | MODE_8PSK_12500 | 64 | rician3 | 46.03 | 0.0070 | 24720.8 | 0 |
| BB-70cm | ax25 | MODE_8PSK_12500 | 64 | rayleigh | 46.03 | 0.1150 | 22031.7 | 0 |
| BB-70cm | ax25 | MODE_QAM16_12500 | 64 | none | 46.03 | 0.0000 | 33192.8 | 0 |
| BB-70cm | ax25 | MODE_QPSK_12500 | 64 | none | 46.03 | 0.0000 | 16596.2 | 0 |
| BB-70cm | ax25 | MODE_8PSK_12500 | 64 | rician10 | 46.03 | 0.0000 | 24895.9 | 0 |
| BB-70cm | ax25 | MODE_QPSK_12500 | 64 | rician3 | 46.03 | 0.0060 | 16495.6 | 0 |
| BB-70cm | ax25 | MODE_QPSK_12500 | 64 | rician10 | 46.03 | 0.0000 | 16597.8 | 0 |
| BB-70cm | ax25 | MODE_QPSK_12500 | 64 | rayleigh | 46.03 | 0.0590 | 15617.4 | 0 |
| BB-70cm | ax25 | MODE_QAM16_12500 | 64 | rician10 | 46.03 | 0.0000 | 33186.9 | 0 |
| BB-2m | il2p | MODE_BPSK | 256 | rician3 | 61.70 | 0.2680 | 695.1 | 268 |
| BB-70cm | ax25 | MODE_QAM16_12500 | 64 | rician3 | 46.03 | 0.0150 | 32699.0 | 0 |
| BB-2m | il2p | MODE_BPSK | 256 | rician10 | 61.70 | 0.0000 | 949.5 | 0 |
| BB-2m | il2p | MODE_BPSK | 256 | rayleigh | 61.70 | 0.9470 | 50.3 | 947 |
| BB-70cm | ax25 | MODE_QAM16_12500 | 64 | rayleigh | 46.03 | 0.2620 | 24501.6 | 0 |
| BB-70cm | ax25 | MODE_BPSK_12500 | 64 | none | 46.03 | 0.0000 | 8299.1 | 0 |
| BB-70cm | ax25 | MODE_BPSK_12500 | 64 | rayleigh | 46.03 | 0.0540 | 7849.5 | 0 |
| BB-70cm | ax25 | MODE_BPSK_12500 | 64 | rician10 | 46.03 | 0.0000 | 8299.4 | 0 |
| BB-70cm | ax25 | MODE_BPSK_12500 | 64 | rician3 | 46.03 | 0.0020 | 8280.8 | 0 |
| BB-70cm | ax25 | MODE_4FSK | 256 | none | 56.21 | 0.0000 | 2187.6 | 0 |
| BB-70cm | ax25 | MODE_8FSK | 256 | none | 56.21 | 0.0000 | 3281.9 | 0 |
| BB-70cm | ax25 | MODE_16FSK | 256 | none | 56.21 | 0.0000 | 4375.5 | 0 |
| BB-70cm | ax25 | MODE_4FSK | 256 | rician10 | 56.21 | 0.0000 | 2188.0 | 0 |
| BB-70cm | ax25 | MODE_8FSK | 256 | rician3 | 56.21 | 0.0220 | 3209.9 | 0 |
| BB-70cm | ax25 | MODE_16FSK | 256 | rician3 | 56.21 | 0.0420 | 4191.8 | 0 |
| BB-70cm | ax25 | MODE_8FSK | 256 | rician10 | 56.21 | 0.0000 | 3281.5 | 0 |
| BB-70cm | ax25 | MODE_16FSK | 256 | rayleigh | 56.21 | 0.3920 | 2660.5 | 0 |
| BB-70cm | ax25 | MODE_16FSK | 256 | rician10 | 56.21 | 0.0000 | 4375.7 | 0 |
| BB-70cm | ax25 | MODE_8FSK | 256 | rayleigh | 56.21 | 0.2040 | 2612.4 | 0 |
| BB-70cm | ax25 | MODE_2FSK | 256 | none | 56.21 | 0.0000 | 1094.0 | 0 |
| BB-70cm | ax25 | MODE_4FSK | 256 | rician3 | 56.21 | 0.0180 | 2148.4 | 0 |
| BB-70cm | ax25 | MODE_4FSK | 256 | rayleigh | 56.21 | 0.2450 | 1651.8 | 0 |
| BB-70cm | ax25 | MODE_2FSK | 256 | rician10 | 56.21 | 0.0000 | 1093.8 | 0 |
| BB-70cm | ax25 | MODE_2FSK | 256 | rician3 | 56.21 | 0.0260 | 1065.5 | 0 |
| BB-70cm | ax25 | MODE_8PSK | 256 | none | 56.21 | 0.0000 | 2917.4 | 0 |
| BB-70cm | ax25 | MODE_2FSK | 256 | rayleigh | 56.21 | 0.1810 | 895.9 | 0 |
| BB-70cm | ax25 | MODE_QAM16 | 256 | none | 53.20 | 0.0000 | 7780.2 | 0 |
| BB-70cm | ax25 | MODE_8PSK | 256 | rician10 | 56.21 | 0.0000 | 2917.6 | 0 |
| BB-70cm | ax25 | MODE_8PSK | 256 | rician3 | 56.21 | 0.2860 | 2082.9 | 0 |
| BB-70cm | ax25 | MODE_8PSK | 256 | rayleigh | 56.21 | 0.9570 | 125.5 | 0 |
| BB-70cm | ax25 | MODE_QPSK | 256 | none | 56.21 | 0.0000 | 1944.9 | 0 |
| BB-70cm | ax25 | MODE_QAM64_6250 | 256 | none | 49.04 | 0.0000 | 30391.4 | 0 |
| BB-70cm | ax25 | MODE_QAM64_6250 | 256 | rician10 | 49.04 | 0.0080 | 30143.7 | 0 |
| BB-70cm | ax25 | MODE_QAM16 | 256 | rician10 | 53.20 | 0.0010 | 7771.7 | 0 |
| BB-70cm | ax25 | MODE_QPSK | 256 | rayleigh | 56.21 | 0.8880 | 217.8 | 0 |
| BB-70cm | ax25 | MODE_QPSK | 256 | rician3 | 56.21 | 0.1780 | 1598.9 | 0 |
| BB-70cm | ax25 | MODE_QAM16 | 256 | rician3 | 53.20 | 0.3760 | 4854.6 | 0 |
| BB-70cm | ax25 | MODE_QAM16 | 256 | rayleigh | 53.20 | 0.9340 | 513.5 | 0 |
| BB-70cm | ax25 | MODE_QPSK | 256 | rician10 | 56.21 | 0.0000 | 1944.8 | 0 |
| BB-70cm | ax25 | MODE_QAM64_6250 | 256 | rician3 | 49.04 | 0.4570 | 16502.7 | 0 |
| BB-70cm | ax25 | MODE_QAM64_12500 | 256 | none | 46.03 | 0.0000 | 60783.1 | 0 |
| BB-70cm | ax25 | MODE_QAM64_6250 | 256 | rayleigh | 49.04 | 0.9780 | 668.5 | 0 |
| BB-70cm | ax25 | MODE_QAM64_12500 | 256 | rician10 | 46.03 | 0.0020 | 60656.6 | 0 |
| BB-70cm | ax25 | MODE_QAM64_12500 | 256 | rician3 | 46.03 | 0.1620 | 50928.2 | 0 |
| BB-70cm | ax25 | MODE_QAM256 | 256 | rician10 | 46.03 | 0.0720 | 75205.0 | 0 |
| BB-70cm | ax25 | MODE_QAM256 | 256 | none | 46.03 | 0.0000 | 81037.3 | 0 |
| BB-70cm | ax25 | MODE_QAM256 | 256 | rician3 | 46.03 | 0.7120 | 23340.7 | 0 |
| BB-70cm | ax25 | MODE_QAM64_12500 | 256 | rayleigh | 46.03 | 0.8590 | 8570.7 | 0 |
| BB-70cm | ax25 | MODE_QAM256 | 256 | rayleigh | 46.03 | 0.9990 | 81.0 | 0 |
| BB-70cm | ax25 | MODE_BPSK | 256 | none | 56.21 | 0.0000 | 972.4 | 0 |
| BB-70cm | ax25 | MODE_BPSK | 256 | rician10 | 56.21 | 0.0000 | 972.5 | 0 |
| BB-70cm | ax25 | MODE_BPSK | 256 | rayleigh | 56.21 | 0.8790 | 117.7 | 0 |
| BB-70cm | ax25 | MODE_BPSK | 256 | rician3 | 56.21 | 0.1760 | 801.2 | 0 |
| BB-70cm | ax25 | MODE_8PSK_12500 | 256 | none | 46.03 | 0.0000 | 30386.9 | 0 |
| BB-70cm | ax25 | MODE_QPSK_12500 | 256 | none | 46.03 | 0.0000 | 20259.7 | 0 |
| BB-70cm | ax25 | MODE_QAM16_12500 | 256 | none | 46.03 | 0.0000 | 40523.3 | 0 |
| BB-70cm | ax25 | MODE_8PSK_12500 | 256 | rayleigh | 46.03 | 0.2190 | 23732.1 | 0 |
| BB-70cm | ax25 | MODE_8PSK_12500 | 256 | rician10 | 46.03 | 0.0000 | 30391.4 | 0 |
| BB-70cm | ax25 | MODE_8PSK_12500 | 256 | rician3 | 46.03 | 0.0230 | 29690.1 | 0 |
| BB-70cm | fx25 | MODE_4FSK | 64 | none | 56.21 | 0.0000 | 911.0 | 0 |
| BB-70cm | fx25 | MODE_2FSK | 64 | none | 56.21 | 0.0000 | 455.5 | 0 |
| BB-70cm | ax25 | MODE_QPSK_12500 | 256 | rician10 | 46.03 | 0.0000 | 20260.9 | 0 |
| BB-70cm | ax25 | MODE_QAM16_12500 | 256 | rayleigh | 46.03 | 1.0000 | 0.0 | 0 |
| BB-70cm | ax25 | MODE_QPSK_12500 | 256 | rayleigh | 46.03 | 0.1690 | 16837.0 | 0 |
| BB-70cm | fx25 | MODE_4FSK | 64 | rician10 | 56.21 | 0.0000 | 911.0 | 0 |
| BB-70cm | ax25 | MODE_QAM16_12500 | 256 | rician10 | 46.03 | 0.0000 | 40518.6 | 0 |
| BB-70cm | ax25 | MODE_QAM16_12500 | 256 | rician3 | 46.03 | 0.0500 | 38493.7 | 0 |
| BB-70cm | fx25 | MODE_2FSK | 64 | rician3 | 56.21 | 0.0000 | 455.5 | 0 |
| BB-70cm | ax25 | MODE_QPSK_12500 | 256 | rician3 | 46.03 | 0.0150 | 19953.9 | 0 |
| BB-70cm | fx25 | MODE_2FSK | 64 | rician10 | 56.21 | 0.0000 | 455.5 | 0 |
| BB-70cm | fx25 | MODE_2FSK | 64 | rayleigh | 56.21 | 0.0000 | 455.5 | 0 |
| BB-70cm | fx25 | MODE_16FSK | 64 | none | 56.21 | 0.0000 | 1822.0 | 0 |
| BB-70cm | fx25 | MODE_8FSK | 64 | none | 56.21 | 0.0000 | 1366.5 | 0 |
| BB-70cm | fx25 | MODE_8FSK | 64 | rician10 | 56.21 | 0.0000 | 1366.5 | 0 |
| BB-70cm | fx25 | MODE_8FSK | 64 | rayleigh | 56.21 | 0.0000 | 1366.5 | 0 |
| BB-70cm | fx25 | MODE_8FSK | 64 | rician3 | 56.21 | 0.0000 | 1366.5 | 0 |
| BB-70cm | fx25 | MODE_16FSK | 64 | rician10 | 56.21 | 0.0000 | 1822.0 | 0 |
| BB-70cm | fx25 | MODE_4FSK | 64 | rayleigh | 56.21 | 0.0000 | 911.0 | 0 |
| BB-70cm | fx25 | MODE_4FSK | 64 | rician3 | 56.21 | 0.0000 | 911.0 | 0 |
| BB-70cm | fx25 | MODE_16FSK | 64 | rician3 | 56.21 | 0.0000 | 1822.0 | 0 |
| BB-70cm | fx25 | MODE_16FSK | 64 | rayleigh | 56.21 | 0.0000 | 1822.0 | 0 |
| BB-70cm | ax25 | MODE_BPSK_12500 | 256 | none | 46.03 | 0.0000 | 10131.1 | 0 |
| BB-70cm | fx25 | MODE_8PSK | 64 | none | 56.21 | 0.0000 | 1214.9 | 0 |
| BB-70cm | fx25 | MODE_8PSK | 64 | rician10 | 56.21 | 0.0000 | 1214.9 | 0 |
| BB-70cm | fx25 | MODE_QPSK | 64 | none | 56.21 | 0.0000 | 809.9 | 0 |
| BB-70cm | fx25 | MODE_8PSK | 64 | rician3 | 56.21 | 0.1670 | 1012.0 | 0 |
| BB-70cm | fx25 | MODE_8PSK | 64 | rayleigh | 56.21 | 0.8250 | 212.6 | 0 |
| BB-70cm | fx25 | MODE_QAM16 | 64 | none | 53.20 | 0.0000 | 3239.7 | 0 |
| BB-70cm | fx25 | MODE_QPSK | 64 | rician3 | 56.21 | 0.0810 | 744.3 | 0 |
| BB-70cm | ax25 | MODE_BPSK_12500 | 256 | rician10 | 46.03 | 0.0000 | 10130.4 | 0 |
| BB-70cm | fx25 | MODE_QAM16 | 64 | rician10 | 53.20 | 0.0000 | 3239.7 | 0 |
| BB-70cm | fx25 | MODE_QPSK | 64 | rayleigh | 56.21 | 1.0000 | 0.0 | 0 |
| BB-70cm | fx25 | MODE_QPSK | 64 | rician10 | 56.21 | 0.0000 | 809.9 | 0 |
| BB-70cm | fx25 | MODE_QAM64_6250 | 64 | none | 49.04 | 0.0000 | 12654.9 | 0 |
| BB-70cm | ax25 | MODE_BPSK_12500 | 256 | rayleigh | 46.03 | 0.1620 | 8488.9 | 0 |
| BB-70cm | ax25 | MODE_BPSK_12500 | 256 | rician3 | 46.03 | 0.0100 | 10028.2 | 0 |
| BB-70cm | fx25 | MODE_QAM64_6250 | 64 | rician10 | 49.04 | 0.0010 | 12642.3 | 0 |
| BB-70cm | fx25 | MODE_QAM16 | 64 | rician3 | 53.20 | 0.1170 | 2860.6 | 0 |
| BB-70cm | fx25 | MODE_QAM64_6250 | 64 | rician3 | 49.04 | 0.2110 | 9984.7 | 0 |
| BB-70cm | fx25 | MODE_QAM64_6250 | 64 | rayleigh | 49.04 | 0.7490 | 3176.4 | 0 |
| BB-70cm | fx25 | MODE_QAM16 | 64 | rayleigh | 53.20 | 0.7370 | 852.0 | 0 |
| BB-70cm | fx25 | MODE_QAM256 | 64 | rician10 | 46.03 | 0.0080 | 33476.4 | 0 |
| BB-70cm | fx25 | MODE_QAM64_12500 | 64 | rician10 | 46.03 | 0.0000 | 25309.8 | 0 |
| BB-70cm | fx25 | MODE_QAM256 | 64 | none | 46.03 | 0.0000 | 33746.4 | 0 |
| BB-70cm | fx25 | MODE_QAM64_12500 | 64 | none | 46.03 | 0.0000 | 25309.8 | 0 |
| BB-70cm | fx25 | MODE_QAM64_12500 | 64 | rician3 | 46.03 | 0.0520 | 23993.7 | 0 |
| BB-70cm | fx25 | MODE_QAM256 | 64 | rician3 | 46.03 | 0.5810 | 14139.7 | 0 |
| BB-70cm | fx25 | MODE_QAM256 | 64 | rayleigh | 46.03 | 0.9940 | 202.5 | 0 |
| BB-70cm | fx25 | MODE_QAM64_12500 | 64 | rayleigh | 46.03 | 1.0000 | 0.0 | 0 |
| BB-70cm | fx25 | MODE_BPSK | 64 | none | 56.21 | 0.0000 | 405.0 | 0 |
| BB-70cm | fx25 | MODE_BPSK | 64 | rician3 | 56.21 | 0.0560 | 382.3 | 0 |
| BB-70cm | fx25 | MODE_BPSK | 64 | rician10 | 56.21 | 0.0000 | 405.0 | 0 |
| BB-70cm | fx25 | MODE_BPSK | 64 | rayleigh | 56.21 | 0.4800 | 210.6 | 0 |
| BB-70cm | fx25 | MODE_8PSK_12500 | 64 | none | 46.03 | 0.0000 | 12654.9 | 0 |
| BB-70cm | fx25 | MODE_QAM16_12500 | 64 | none | 46.03 | 0.0000 | 16873.2 | 0 |
| BB-70cm | fx25 | MODE_QAM16_12500 | 64 | rician10 | 46.03 | 0.0000 | 16873.2 | 0 |
| BB-70cm | fx25 | MODE_QPSK_12500 | 64 | none | 46.03 | 0.0000 | 8436.6 | 0 |
| BB-70cm | fx25 | MODE_8PSK_12500 | 64 | rician10 | 46.03 | 0.0000 | 12654.9 | 0 |
| BB-70cm | fx25 | MODE_8PSK_12500 | 64 | rayleigh | 46.03 | 0.1210 | 11123.7 | 0 |
| BB-70cm | fx25 | MODE_QAM16_12500 | 64 | rician3 | 46.03 | 0.0290 | 16383.9 | 0 |
| BB-70cm | fx25 | MODE_8PSK_12500 | 64 | rician3 | 46.03 | 0.0270 | 12313.2 | 0 |
| BB-70cm | fx25 | MODE_QAM16_12500 | 64 | rayleigh | 46.03 | 0.2480 | 12688.6 | 0 |
| BB-70cm | fx25 | MODE_QPSK_12500 | 64 | rician10 | 46.03 | 0.0000 | 8436.6 | 0 |
| BB-70cm | fx25 | MODE_QPSK_12500 | 64 | rician3 | 46.03 | 0.0020 | 8419.7 | 0 |
| BB-70cm | fx25 | MODE_QPSK_12500 | 64 | rayleigh | 46.03 | 0.0840 | 7727.9 | 0 |
| BB-70cm | fx25 | MODE_BPSK_12500 | 64 | none | 46.03 | 0.0000 | 4218.3 | 0 |
| BB-70cm | fx25 | MODE_8FSK | 256 | none | 56.21 | 0.0000 | 2507.0 | 0 |
| BB-70cm | fx25 | MODE_BPSK_12500 | 64 | rician10 | 46.03 | 0.0000 | 4218.3 | 0 |
| BB-70cm | fx25 | MODE_BPSK_12500 | 64 | rayleigh | 46.03 | 0.0470 | 4020.0 | 0 |
| BB-70cm | fx25 | MODE_BPSK_12500 | 64 | rician3 | 46.03 | 0.0070 | 4188.8 | 0 |
| BB-70cm | fx25 | MODE_4FSK | 256 | none | 56.21 | 0.0000 | 1671.3 | 0 |
| BB-70cm | fx25 | MODE_16FSK | 256 | none | 56.21 | 0.0000 | 3342.7 | 0 |
| BB-70cm | fx25 | MODE_8FSK | 256 | rician10 | 56.21 | 0.0000 | 2507.0 | 0 |
| BB-70cm | fx25 | MODE_8FSK | 256 | rayleigh | 56.21 | 0.0000 | 2507.0 | 0 |
| BB-70cm | fx25 | MODE_8FSK | 256 | rician3 | 56.21 | 0.0000 | 2507.0 | 0 |
| BB-70cm | fx25 | MODE_4FSK | 256 | rician10 | 56.21 | 0.0000 | 1671.3 | 0 |
| BB-70cm | fx25 | MODE_4FSK | 256 | rician3 | 56.21 | 0.0000 | 1671.3 | 0 |
| BB-70cm | fx25 | MODE_16FSK | 256 | rician3 | 56.21 | 0.0000 | 3342.7 | 0 |
| BB-70cm | fx25 | MODE_4FSK | 256 | rayleigh | 56.21 | 0.0000 | 1671.3 | 0 |
| BB-70cm | fx25 | MODE_16FSK | 256 | rician10 | 56.21 | 0.0000 | 3342.7 | 0 |
| BB-70cm | fx25 | MODE_2FSK | 256 | none | 56.21 | 0.0000 | 835.7 | 0 |
| BB-70cm | fx25 | MODE_16FSK | 256 | rayleigh | 56.21 | 0.0000 | 3342.7 | 0 |
| BB-70cm | fx25 | MODE_2FSK | 256 | rician10 | 56.21 | 0.0000 | 835.7 | 0 |
| BB-70cm | fx25 | MODE_2FSK | 256 | rayleigh | 56.21 | 0.0000 | 835.7 | 0 |
| BB-70cm | fx25 | MODE_QAM16 | 256 | none | 53.20 | 0.0000 | 5943.0 | 0 |
| BB-70cm | fx25 | MODE_8PSK | 256 | none | 56.21 | 0.0000 | 2228.6 | 0 |
| BB-70cm | fx25 | MODE_2FSK | 256 | rician3 | 56.21 | 0.0000 | 835.7 | 0 |
| BB-70cm | fx25 | MODE_8PSK | 256 | rician10 | 56.21 | 0.0090 | 2208.6 | 0 |
| BB-70cm | fx25 | MODE_8PSK | 256 | rician3 | 56.21 | 0.7940 | 459.1 | 0 |
| BB-70cm | fx25 | MODE_QPSK | 256 | none | 56.21 | 0.0000 | 1485.8 | 0 |
| BB-70cm | fx25 | MODE_8PSK | 256 | rayleigh | 56.21 | 0.9750 | 55.7 | 0 |
| BB-70cm | fx25 | MODE_QAM16 | 256 | rician10 | 53.20 | 0.0000 | 5943.0 | 0 |
| BB-70cm | fx25 | MODE_QAM16 | 256 | rician3 | 53.20 | 0.6510 | 2074.1 | 0 |
| BB-70cm | fx25 | MODE_QAM64_6250 | 256 | none | 49.04 | 0.0000 | 23215.0 | 0 |
| BB-70cm | fx25 | MODE_QAM64_6250 | 256 | rician10 | 49.04 | 0.0100 | 22982.8 | 0 |
| BB-70cm | fx25 | MODE_QPSK | 256 | rician10 | 56.21 | 0.0000 | 1485.8 | 0 |
| BB-70cm | fx25 | MODE_QAM16 | 256 | rayleigh | 53.20 | 0.9420 | 344.7 | 0 |
| BB-70cm | fx25 | MODE_QPSK | 256 | rayleigh | 56.21 | 0.9280 | 107.0 | 0 |
| BB-70cm | fx25 | MODE_QAM64_6250 | 256 | rician3 | 49.04 | 0.5360 | 10771.8 | 0 |
| BB-70cm | fx25 | MODE_QAM64_6250 | 256 | rayleigh | 49.04 | 0.9680 | 742.9 | 0 |
| BB-70cm | fx25 | MODE_QPSK | 256 | rician3 | 56.21 | 1.0000 | 0.0 | 0 |
| BB-70cm | fx25 | MODE_QAM64_12500 | 256 | none | 46.03 | 0.0000 | 46430.0 | 0 |
| BB-70cm | fx25 | MODE_QAM64_12500 | 256 | rician10 | 46.03 | 0.0000 | 46430.0 | 0 |
| BB-70cm | fx25 | MODE_QAM256 | 256 | none | 46.03 | 0.0000 | 61906.6 | 0 |
| BB-70cm | fx25 | MODE_QAM64_12500 | 256 | rician3 | 46.03 | 0.2680 | 33986.7 | 0 |
| BB-70cm | fx25 | MODE_QAM256 | 256 | rician10 | 46.03 | 0.0860 | 56582.7 | 0 |
| BB-70cm | fx25 | MODE_QAM64_12500 | 256 | rayleigh | 46.03 | 0.8700 | 6035.9 | 0 |
| BB-70cm | fx25 | MODE_QAM256 | 256 | rician3 | 46.03 | 0.7510 | 15414.8 | 0 |
| BB-70cm | fx25 | MODE_QAM256 | 256 | rayleigh | 46.03 | 0.9920 | 495.3 | 0 |
| BB-70cm | fx25 | MODE_BPSK | 256 | none | 56.21 | 0.0000 | 742.9 | 0 |
| BB-70cm | fx25 | MODE_8PSK_12500 | 256 | none | 46.03 | 0.0000 | 23215.0 | 0 |
| BB-70cm | fx25 | MODE_BPSK | 256 | rician3 | 56.21 | 0.4890 | 379.6 | 0 |
| BB-70cm | fx25 | MODE_BPSK | 256 | rayleigh | 56.21 | 0.8900 | 81.7 | 0 |
| BB-70cm | fx25 | MODE_BPSK | 256 | rician10 | 56.21 | 0.0000 | 742.9 | 0 |
| BB-70cm | fx25 | MODE_QPSK_12500 | 256 | none | 46.03 | 0.0000 | 15476.7 | 0 |
| BB-70cm | fx25 | MODE_QAM16_12500 | 256 | none | 46.03 | 0.0000 | 30953.3 | 0 |
| BB-70cm | fx25 | MODE_8PSK_12500 | 256 | rician10 | 46.03 | 0.0000 | 23215.0 | 0 |
| BB-70cm | fx25 | MODE_8PSK_12500 | 256 | rician3 | 46.03 | 0.1440 | 19872.0 | 0 |
| BB-70cm | fx25 | MODE_8PSK_12500 | 256 | rayleigh | 46.03 | 0.5680 | 10028.9 | 0 |
| BB-70cm | il2p | MODE_2FSK | 64 | none | 56.21 | 0.0000 | 876.6 | 0 |
| BB-70cm | il2p | MODE_2FSK | 64 | rician10 | 56.21 | 0.0000 | 876.6 | 0 |
| BB-70cm | il2p | MODE_4FSK | 64 | none | 56.21 | 0.0000 | 1753.3 | 0 |
| BB-70cm | fx25 | MODE_QPSK_12500 | 256 | rician10 | 46.03 | 0.0000 | 15476.7 | 0 |
| BB-70cm | il2p | MODE_2FSK | 64 | rician3 | 56.21 | 0.0000 | 876.6 | 0 |
| BB-70cm | il2p | MODE_4FSK | 64 | rician10 | 56.21 | 0.0000 | 1753.3 | 0 |
| BB-70cm | il2p | MODE_4FSK | 64 | rician3 | 56.21 | 0.0140 | 1728.7 | 230 |
| BB-70cm | il2p | MODE_4FSK | 64 | rayleigh | 56.21 | 0.0860 | 1602.5 | 86 |
| BB-70cm | il2p | MODE_2FSK | 64 | rayleigh | 56.21 | 0.0020 | 874.9 | 2 |
| BB-70cm | il2p | MODE_8FSK | 64 | none | 56.21 | 0.0000 | 2629.9 | 0 |
| BB-70cm | il2p | MODE_8FSK | 64 | rayleigh | 56.21 | 0.0180 | 2582.6 | 686 |
| BB-70cm | il2p | MODE_8FSK | 64 | rician3 | 56.21 | 0.0130 | 2595.7 | 541 |
| BB-70cm | il2p | MODE_8FSK | 64 | rician10 | 56.21 | 0.0000 | 2629.9 | 0 |
| BB-70cm | il2p | MODE_16FSK | 64 | none | 56.21 | 0.0000 | 3506.5 | 0 |
| BB-70cm | il2p | MODE_16FSK | 64 | rician10 | 56.21 | 0.0000 | 3506.5 | 0 |
| BB-70cm | il2p | MODE_16FSK | 64 | rayleigh | 56.21 | 0.2500 | 2629.9 | 272 |
| BB-70cm | il2p | MODE_16FSK | 64 | rician3 | 56.21 | 0.0640 | 3282.1 | 941 |
| BB-70cm | fx25 | MODE_QAM16_12500 | 256 | rician10 | 46.03 | 0.0000 | 30953.3 | 0 |
| BB-70cm | fx25 | MODE_QPSK_12500 | 256 | rician3 | 46.03 | 0.0630 | 14501.6 | 0 |
| BB-70cm | fx25 | MODE_QPSK_12500 | 256 | rayleigh | 46.03 | 0.5380 | 7150.2 | 0 |
| BB-70cm | fx25 | MODE_QAM16_12500 | 256 | rayleigh | 46.03 | 0.6210 | 11731.3 | 0 |
| BB-70cm | fx25 | MODE_QAM16_12500 | 256 | rician3 | 46.03 | 0.1070 | 27641.3 | 0 |
| BB-70cm | il2p | MODE_8PSK | 64 | none | 56.21 | 0.0000 | 2338.6 | 0 |
| BB-70cm | il2p | MODE_QPSK | 64 | none | 56.21 | 0.0000 | 1559.0 | 0 |
| BB-70cm | il2p | MODE_8PSK | 64 | rician10 | 56.21 | 0.0130 | 2308.2 | 13 |
| BB-70cm | il2p | MODE_QPSK | 64 | rician10 | 56.21 | 0.0000 | 1559.0 | 0 |
| BB-70cm | il2p | MODE_QPSK | 64 | rician3 | 56.21 | 0.3630 | 993.1 | 859 |
| BB-70cm | il2p | MODE_8PSK | 64 | rician3 | 56.21 | 0.4020 | 1398.5 | 820 |
| BB-70cm | il2p | MODE_QPSK | 64 | rayleigh | 56.21 | 0.8570 | 222.9 | 978 |
| BB-70cm | il2p | MODE_8PSK | 64 | rayleigh | 56.21 | 0.9050 | 222.2 | 989 |
| BB-70cm | il2p | MODE_QAM16 | 64 | none | 53.20 | 0.0000 | 6236.2 | 0 |
| BB-70cm | il2p | MODE_QAM64_6250 | 64 | none | 49.04 | 0.0000 | 24360.2 | 0 |
| BB-70cm | il2p | MODE_QAM16 | 64 | rician10 | 53.20 | 0.0000 | 6236.2 | 0 |
| BB-70cm | il2p | MODE_QAM16 | 64 | rician3 | 53.20 | 0.3700 | 3928.8 | 776 |
| BB-70cm | il2p | MODE_BPSK | 64 | none | 56.21 | 0.0000 | 779.5 | 0 |
| BB-70cm | il2p | MODE_QAM64_6250 | 64 | rician10 | 49.04 | 0.0000 | 24360.2 | 0 |
| BB-70cm | il2p | MODE_QAM16 | 64 | rayleigh | 53.20 | 0.9170 | 517.6 | 990 |
| BB-70cm | il2p | MODE_QAM64_6250 | 64 | rician3 | 49.04 | 0.4270 | 13958.4 | 796 |
| BB-70cm | il2p | MODE_QAM64_6250 | 64 | rayleigh | 49.04 | 0.9360 | 1559.1 | 995 |
| BB-70cm | il2p | MODE_QAM64_12500 | 64 | none | 46.03 | 0.0000 | 48720.3 | 0 |
| BB-70cm | il2p | MODE_BPSK | 64 | rician3 | 56.21 | 0.2220 | 606.5 | 275 |
| BB-70cm | il2p | MODE_BPSK | 64 | rician10 | 56.21 | 0.0000 | 779.5 | 0 |
| BB-70cm | il2p | MODE_QAM64_12500 | 64 | rician10 | 46.03 | 0.0000 | 48720.3 | 0 |
| BB-70cm | il2p | MODE_QAM64_12500 | 64 | rician3 | 46.03 | 0.1780 | 40048.1 | 277 |
| BB-70cm | il2p | MODE_BPSK | 64 | rayleigh | 56.21 | 0.7800 | 171.5 | 951 |
| BB-70cm | il2p | MODE_QAM256 | 64 | none | 46.03 | 0.0000 | 64960.1 | 0 |
| BB-70cm | il2p | MODE_QAM256 | 64 | rician10 | 46.03 | 0.1200 | 57164.9 | 120 |
| BB-70cm | il2p | MODE_QAM64_12500 | 64 | rayleigh | 46.03 | 0.8010 | 9695.3 | 996 |
| BB-70cm | il2p | MODE_QAM256 | 64 | rician3 | 46.03 | 0.8270 | 11238.1 | 1000 |
| BB-70cm | il2p | MODE_QAM256 | 64 | rayleigh | 46.03 | 0.9950 | 324.8 | 996 |
| BB-70cm | fx25 | MODE_BPSK_12500 | 256 | none | 46.03 | 0.0000 | 7738.3 | 0 |
| BB-70cm | il2p | MODE_8PSK_12500 | 64 | none | 46.03 | 0.0000 | 24360.1 | 0 |
| BB-70cm | il2p | MODE_8PSK_12500 | 64 | rician10 | 46.03 | 0.0000 | 24360.1 | 0 |
| BB-70cm | il2p | MODE_8PSK_12500 | 64 | rayleigh | 46.03 | 0.3000 | 17052.1 | 508 |
| BB-70cm | il2p | MODE_8PSK_12500 | 64 | rician3 | 46.03 | 0.0310 | 23604.9 | 31 |
| BB-70cm | il2p | MODE_QAM16_12500 | 64 | none | 46.03 | 0.0000 | 32480.1 | 0 |
| BB-70cm | il2p | MODE_QPSK_12500 | 64 | none | 46.03 | 0.0000 | 16240.0 | 0 |
| BB-70cm | il2p | MODE_QPSK_12500 | 64 | rician3 | 46.03 | 0.0160 | 15980.2 | 16 |
| BB-70cm | il2p | MODE_QPSK_12500 | 64 | rayleigh | 46.03 | 0.1470 | 13852.7 | 147 |
| BB-70cm | il2p | MODE_QPSK_12500 | 64 | rician10 | 46.03 | 0.0000 | 16240.0 | 0 |
| BB-70cm | il2p | MODE_QAM16_12500 | 64 | rician3 | 46.03 | 0.0130 | 32057.8 | 13 |
| BB-70cm | il2p | MODE_QAM16_12500 | 64 | rayleigh | 46.03 | 0.4060 | 19293.2 | 750 |
| BB-70cm | il2p | MODE_QAM16_12500 | 64 | rician10 | 46.03 | 0.0000 | 32480.1 | 0 |
| BB-70cm | il2p | MODE_BPSK_12500 | 64 | none | 46.03 | 0.0000 | 8120.0 | 0 |
| BB-70cm | il2p | MODE_BPSK_12500 | 64 | rayleigh | 46.03 | 0.2020 | 6479.8 | 900 |
| BB-70cm | il2p | MODE_BPSK_12500 | 64 | rician10 | 46.03 | 0.0000 | 8120.0 | 0 |
| BB-70cm | il2p | MODE_BPSK_12500 | 64 | rician3 | 46.03 | 0.0150 | 7998.2 | 585 |
| BB-70cm | fx25 | MODE_BPSK_12500 | 256 | rician10 | 46.03 | 0.0000 | 7738.3 | 0 |
| BB-70cm | fx25 | MODE_BPSK_12500 | 256 | rician3 | 46.03 | 0.0620 | 7258.6 | 0 |
| BB-70cm | fx25 | MODE_BPSK_12500 | 256 | rayleigh | 46.03 | 0.5280 | 3652.5 | 0 |
| BB-70cm | il2p | MODE_4FSK | 256 | none | 56.21 | 0.0000 | 2136.2 | 0 |
| BB-70cm | il2p | MODE_8FSK | 256 | none | 56.21 | 0.0000 | 3204.4 | 0 |
| BB-70cm | il2p | MODE_16FSK | 256 | none | 56.21 | 0.0000 | 4272.5 | 0 |
| BB-70cm | il2p | MODE_4FSK | 256 | rician10 | 56.21 | 0.0000 | 2136.2 | 0 |
| BB-70cm | il2p | MODE_8FSK | 256 | rician10 | 56.21 | 0.0000 | 3204.4 | 0 |
| BB-70cm | il2p | MODE_16FSK | 256 | rician10 | 56.21 | 0.0000 | 4272.5 | 0 |
| BB-70cm | il2p | MODE_8FSK | 256 | rician3 | 56.21 | 0.0050 | 3188.3 | 5 |
| BB-70cm | il2p | MODE_8FSK | 256 | rayleigh | 56.21 | 0.0110 | 3169.1 | 11 |
| BB-70cm | il2p | MODE_16FSK | 256 | rician3 | 56.21 | 0.0480 | 4067.4 | 48 |
| BB-70cm | il2p | MODE_16FSK | 256 | rayleigh | 56.21 | 0.2870 | 3046.3 | 287 |
| BB-70cm | il2p | MODE_4FSK | 256 | rician3 | 56.21 | 0.0080 | 2119.2 | 8 |
| BB-70cm | il2p | MODE_2FSK | 256 | none | 56.21 | 0.0000 | 1068.1 | 0 |
| BB-70cm | il2p | MODE_4FSK | 256 | rayleigh | 56.21 | 0.0350 | 2061.5 | 891 |
| BB-70cm | il2p | MODE_2FSK | 256 | rician10 | 56.21 | 0.0000 | 1068.1 | 0 |
| BB-70cm | il2p | MODE_2FSK | 256 | rician3 | 56.21 | 0.0000 | 1068.1 | 0 |
| BB-70cm | il2p | MODE_2FSK | 256 | rayleigh | 56.21 | 0.0040 | 1063.8 | 549 |
| BB-70cm | il2p | MODE_QAM16 | 256 | none | 53.20 | 0.0000 | 7596.3 | 0 |
| BB-70cm | il2p | MODE_8PSK | 256 | none | 56.21 | 0.0000 | 2848.6 | 0 |
| BB-70cm | il2p | MODE_QPSK | 256 | none | 56.21 | 0.0000 | 1899.1 | 0 |
| BB-70cm | il2p | MODE_8PSK | 256 | rician10 | 56.21 | 0.0050 | 2834.4 | 5 |
| BB-70cm | il2p | MODE_8PSK | 256 | rician3 | 56.21 | 0.5460 | 1293.3 | 688 |
| BB-70cm | il2p | MODE_8PSK | 256 | rayleigh | 56.21 | 0.9810 | 54.1 | 997 |
| BB-70cm | il2p | MODE_QAM64_6250 | 256 | none | 49.04 | 0.0000 | 29673.2 | 0 |
| BB-70cm | il2p | MODE_QAM64_6250 | 256 | rician10 | 49.04 | 0.0040 | 29554.6 | 4 |
| BB-70cm | il2p | MODE_QAM16 | 256 | rician10 | 53.20 | 0.0040 | 7566.0 | 4 |
| BB-70cm | il2p | MODE_QAM16 | 256 | rician3 | 53.20 | 0.4170 | 4428.7 | 417 |
| BB-70cm | il2p | MODE_QAM16 | 256 | rayleigh | 53.20 | 0.9580 | 319.0 | 958 |
| BB-70cm | il2p | MODE_QPSK | 256 | rayleigh | 56.21 | 1.0000 | 0.0 | 1000 |
| BB-70cm | il2p | MODE_QAM64_6250 | 256 | rician3 | 49.04 | 0.4200 | 17210.5 | 813 |
| BB-70cm | il2p | MODE_QPSK | 256 | rician10 | 56.21 | 0.0000 | 1899.1 | 0 |
| BB-70cm | il2p | MODE_QAM64_6250 | 256 | rayleigh | 49.04 | 0.9730 | 801.2 | 984 |
| BB-70cm | il2p | MODE_QPSK | 256 | rician3 | 56.21 | 0.3950 | 1148.9 | 395 |
| BB-70cm | il2p | MODE_QAM64_12500 | 256 | none | 46.03 | 0.0000 | 59346.5 | 0 |
| BB-70cm | il2p | MODE_QAM64_12500 | 256 | rician10 | 46.03 | 0.0040 | 59109.1 | 4 |
| BB-70cm | il2p | MODE_QAM256 | 256 | none | 46.03 | 0.0000 | 79128.6 | 0 |
| BB-70cm | il2p | MODE_QAM64_12500 | 256 | rician3 | 46.03 | 0.2350 | 45400.1 | 235 |
| BB-70cm | il2p | MODE_QAM256 | 256 | rician10 | 46.03 | 0.0470 | 75409.6 | 47 |
| BB-70cm | il2p | MODE_QAM64_12500 | 256 | rayleigh | 46.03 | 0.8100 | 11275.8 | 819 |
| BB-70cm | il2p | MODE_QAM256 | 256 | rician3 | 46.03 | 0.6820 | 25162.9 | 722 |
| BB-70cm | il2p | MODE_BPSK | 256 | none | 56.21 | 0.0000 | 949.5 | 0 |
| BB-70cm | il2p | MODE_QAM256 | 256 | rayleigh | 46.03 | 1.0000 | 0.0 | 1000 |
| BB-70cm | il2p | MODE_BPSK | 256 | rician10 | 56.21 | 0.0000 | 949.5 | 0 |
| BB-70cm | il2p | MODE_BPSK | 256 | rician3 | 56.21 | 0.3250 | 640.9 | 991 |
| BB-70cm | il2p | MODE_QAM16_12500 | 256 | none | 46.03 | 0.0000 | 39564.3 | 0 |
| BB-70cm | il2p | MODE_BPSK | 256 | rayleigh | 56.21 | 0.9220 | 74.1 | 922 |
| BB-70cm | il2p | MODE_8PSK_12500 | 256 | none | 46.03 | 0.0000 | 29673.2 | 0 |
| BB-70cm | il2p | MODE_QPSK_12500 | 256 | none | 46.03 | 0.0000 | 19782.1 | 0 |
| BB-70cm | il2p | MODE_8PSK_12500 | 256 | rician3 | 46.03 | 0.0670 | 27685.1 | 67 |
| BB-70cm | il2p | MODE_8PSK_12500 | 256 | rician10 | 46.03 | 0.0000 | 29673.2 | 0 |
| BB-3cm-AB | ax25 | MODE_2FSK | 64 | none | 47.90 | 0.0000 | 895.9 | 0 |
| BB-70cm | il2p | MODE_8PSK_12500 | 256 | rayleigh | 46.03 | 0.3510 | 19257.9 | 972 |
| BB-3cm-AB | ax25 | MODE_2FSK | 64 | rician10 | 47.90 | 0.0000 | 895.8 | 0 |
| BB-3cm-AB | ax25 | MODE_2FSK | 64 | rician3 | 47.90 | 0.0060 | 890.5 | 0 |
| BB-3cm-AB | ax25 | MODE_4FSK | 64 | none | 47.90 | 0.0000 | 1792.0 | 0 |
| BB-3cm-AB | ax25 | MODE_4FSK | 64 | rician10 | 47.90 | 0.0000 | 1792.2 | 0 |
| BB-3cm-AB | ax25 | MODE_8FSK | 64 | none | 47.90 | 0.0000 | 2688.1 | 0 |
| BB-3cm-AB | ax25 | MODE_4FSK | 64 | rician3 | 47.90 | 0.0050 | 1782.8 | 0 |
| BB-3cm-AB | ax25 | MODE_4FSK | 64 | rayleigh | 47.90 | 0.0960 | 1619.9 | 0 |
| BB-70cm | il2p | MODE_QPSK_12500 | 256 | rician10 | 46.03 | 0.0000 | 19782.1 | 0 |
| BB-3cm-AB | ax25 | MODE_8FSK | 64 | rician10 | 47.90 | 0.0000 | 2687.4 | 0 |
| BB-3cm-AB | ax25 | MODE_2FSK | 64 | rayleigh | 47.90 | 0.0760 | 827.6 | 0 |
| BB-3cm-AB | ax25 | MODE_8FSK | 64 | rician3 | 47.90 | 0.0050 | 2673.9 | 0 |
| BB-70cm | il2p | MODE_QPSK_12500 | 256 | rician3 | 46.03 | 0.0280 | 19228.2 | 28 |
| BB-3cm-AB | ax25 | MODE_8FSK | 64 | rayleigh | 47.90 | 0.0760 | 2483.4 | 0 |
| BB-3cm-AB | ax25 | MODE_16FSK | 64 | none | 47.90 | 0.0000 | 3583.8 | 0 |
| BB-3cm-AB | ax25 | MODE_16FSK | 64 | rician10 | 47.90 | 0.0000 | 3583.3 | 0 |
| BB-70cm | il2p | MODE_QAM16_12500 | 256 | rician10 | 46.03 | 0.0000 | 39564.3 | 0 |
| BB-3cm-AB | ax25 | MODE_16FSK | 64 | rician3 | 47.90 | 0.0280 | 3483.2 | 0 |
| BB-70cm | il2p | MODE_QAM16_12500 | 256 | rician3 | 46.03 | 0.0830 | 36280.5 | 83 |
| BB-70cm | il2p | MODE_QPSK_12500 | 256 | rayleigh | 46.03 | 0.2930 | 13986.0 | 293 |
| BB-3cm-AB | ax25 | MODE_16FSK | 64 | rayleigh | 47.90 | 0.1910 | 2898.3 | 0 |
| BB-70cm | il2p | MODE_QAM16_12500 | 256 | rayleigh | 46.03 | 0.5740 | 16854.4 | 835 |
| BB-3cm-AB | ax25 | MODE_8PSK | 64 | none | 47.90 | 0.0000 | 2390.1 | 0 |
| BB-3cm-AB | ax25 | MODE_QPSK | 64 | none | 47.90 | 0.0000 | 1593.0 | 0 |
| BB-3cm-AB | ax25 | MODE_8PSK | 64 | rician10 | 47.90 | 0.0000 | 2390.2 | 0 |
| BB-3cm-AB | ax25 | MODE_8PSK | 64 | rician3 | 47.90 | 0.1500 | 2031.2 | 0 |
| BB-3cm-AB | ax25 | MODE_8PSK | 64 | rayleigh | 47.90 | 0.7760 | 535.3 | 0 |
| BB-3cm-AB | ax25 | MODE_QPSK | 64 | rayleigh | 47.90 | 0.5640 | 694.7 | 0 |
| BB-3cm-AB | ax25 | MODE_QPSK | 64 | rician3 | 47.90 | 0.0560 | 1504.4 | 0 |
| BB-3cm-AB | ax25 | MODE_QPSK | 64 | rician10 | 47.90 | 0.0000 | 1593.5 | 0 |
| BB-3cm-AB | ax25 | MODE_QAM16 | 64 | none | 44.89 | 0.0000 | 6373.0 | 0 |
| BB-3cm-AB | ax25 | MODE_QAM64_6250 | 64 | none | 40.73 | 0.0000 | 24887.2 | 0 |
| BB-3cm-AB | ax25 | MODE_QAM16 | 64 | rician3 | 44.89 | 0.1990 | 5104.5 | 0 |
| BB-3cm-AB | ax25 | MODE_QAM16 | 64 | rician10 | 44.89 | 0.0020 | 6360.8 | 0 |
| BB-3cm-AB | ax25 | MODE_QAM16 | 64 | rayleigh | 44.89 | 0.7910 | 1332.0 | 0 |
| BB-3cm-AB | ax25 | MODE_QAM64_6250 | 64 | rician10 | 40.73 | 0.0040 | 24796.2 | 0 |
| BB-3cm-AB | ax25 | MODE_QAM64_6250 | 64 | rician3 | 40.73 | 0.3390 | 16455.8 | 0 |
| BB-3cm-AB | ax25 | MODE_QAM64_6250 | 64 | rayleigh | 40.73 | 0.8690 | 3261.1 | 0 |
| BB-3cm-AB | ax25 | MODE_BPSK | 64 | none | 47.90 | 0.0000 | 796.7 | 0 |
| BB-3cm-AB | ax25 | MODE_QAM64_12500 | 64 | none | 37.72 | 0.0000 | 49788.4 | 0 |
| BB-3cm-AB | ax25 | MODE_QAM256 | 64 | none | 37.72 | 0.0000 | 66386.6 | 0 |
| BB-3cm-AB | ax25 | MODE_QAM256 | 64 | rician10 | 37.72 | 0.0260 | 64666.6 | 0 |
| BB-3cm-AB | ax25 | MODE_QAM64_12500 | 64 | rician10 | 37.72 | 0.0010 | 49732.0 | 0 |
| BB-3cm-AB | ax25 | MODE_QAM64_12500 | 64 | rayleigh | 37.72 | 0.7390 | 12997.8 | 0 |
| BB-3cm-AB | ax25 | MODE_QAM64_12500 | 64 | rician3 | 37.72 | 0.1480 | 42426.6 | 0 |
| BB-3cm-AB | ax25 | MODE_BPSK | 64 | rician3 | 47.90 | 0.0580 | 750.4 | 0 |
| BB-3cm-AB | ax25 | MODE_QAM256 | 64 | rician3 | 37.72 | 0.5540 | 29612.1 | 0 |
| BB-3cm-AB | ax25 | MODE_QAM256 | 64 | rayleigh | 37.72 | 0.9820 | 1194.8 | 0 |
| BB-3cm-AB | ax25 | MODE_BPSK | 64 | rician10 | 47.90 | 0.0000 | 796.6 | 0 |
| BB-70cm | il2p | MODE_BPSK_12500 | 256 | none | 46.03 | 0.0000 | 9891.1 | 0 |
| BB-3cm-AB | ax25 | MODE_BPSK | 64 | rayleigh | 47.90 | 0.5540 | 355.3 | 0 |
| BB-3cm-AB | ax25 | MODE_QAM16_12500 | 64 | none | 37.72 | 0.0000 | 33200.4 | 0 |
| BB-3cm-AB | ax25 | MODE_8PSK_12500 | 64 | none | 37.72 | 0.0000 | 24893.8 | 0 |
| BB-3cm-AB | ax25 | MODE_8PSK_12500 | 64 | rician10 | 37.72 | 0.0000 | 24894.1 | 0 |
| BB-3cm-AB | ax25 | MODE_8PSK_12500 | 64 | rician3 | 37.72 | 0.0030 | 24816.0 | 0 |
| BB-3cm-AB | ax25 | MODE_8PSK_12500 | 64 | rayleigh | 37.72 | 0.1460 | 21263.0 | 0 |
| BB-3cm-AB | ax25 | MODE_QPSK_12500 | 64 | none | 37.72 | 0.0000 | 16596.5 | 0 |
| BB-3cm-AB | ax25 | MODE_QPSK_12500 | 64 | rician10 | 37.72 | 0.0000 | 16591.5 | 0 |
| BB-3cm-AB | ax25 | MODE_QPSK_12500 | 64 | rician3 | 37.72 | 0.0100 | 16431.2 | 0 |
| BB-3cm-AB | ax25 | MODE_QPSK_12500 | 64 | rayleigh | 37.72 | 0.0770 | 15318.9 | 0 |
| BB-3cm-AB | ax25 | MODE_QAM16_12500 | 64 | rician10 | 37.72 | 0.0000 | 33193.3 | 0 |
| BB-3cm-AB | ax25 | MODE_QAM16_12500 | 64 | rayleigh | 37.72 | 0.2230 | 25794.1 | 0 |
| BB-3cm-AB | ax25 | MODE_QAM16_12500 | 64 | rician3 | 37.72 | 0.0300 | 32200.2 | 0 |
| BB-70cm | il2p | MODE_BPSK_12500 | 256 | rayleigh | 46.03 | 0.3380 | 6547.9 | 775 |
| BB-70cm | il2p | MODE_BPSK_12500 | 256 | rician10 | 46.03 | 0.0000 | 9891.1 | 0 |
| BB-70cm | il2p | MODE_BPSK_12500 | 256 | rician3 | 46.03 | 0.0250 | 9643.8 | 25 |
| BB-3cm-AB | ax25 | MODE_BPSK_12500 | 64 | none | 37.72 | 0.0000 | 8297.6 | 0 |
| BB-3cm-AB | ax25 | MODE_BPSK_12500 | 64 | rician10 | 37.72 | 0.0000 | 8298.2 | 0 |
| BB-3cm-AB | ax25 | MODE_BPSK_12500 | 64 | rayleigh | 37.72 | 0.0750 | 7675.4 | 0 |
| BB-3cm-AB | ax25 | MODE_BPSK_12500 | 64 | rician3 | 37.72 | 0.0030 | 8273.9 | 0 |
| BB-3cm-AB | ax25 | MODE_4FSK | 256 | none | 47.90 | 0.0000 | 2187.8 | 0 |
| BB-3cm-AB | ax25 | MODE_16FSK | 256 | none | 47.90 | 0.0000 | 4375.8 | 0 |
| BB-3cm-AB | ax25 | MODE_8FSK | 256 | none | 47.90 | 0.0000 | 3281.8 | 0 |
| BB-3cm-AB | ax25 | MODE_16FSK | 256 | rician10 | 47.90 | 0.0000 | 4375.1 | 0 |
| BB-3cm-AB | ax25 | MODE_8FSK | 256 | rician3 | 47.90 | 0.0140 | 3235.9 | 0 |
| BB-3cm-AB | ax25 | MODE_8FSK | 256 | rician10 | 47.90 | 0.0000 | 3281.6 | 0 |
| BB-3cm-AB | ax25 | MODE_16FSK | 256 | rician3 | 47.90 | 0.0460 | 4174.6 | 0 |
| BB-3cm-AB | ax25 | MODE_16FSK | 256 | rayleigh | 47.90 | 0.3970 | 2638.2 | 0 |
| BB-3cm-AB | ax25 | MODE_4FSK | 256 | rician10 | 47.90 | 0.0000 | 2187.9 | 0 |
| BB-3cm-AB | ax25 | MODE_8FSK | 256 | rayleigh | 47.90 | 0.1820 | 2684.4 | 0 |
| BB-3cm-AB | ax25 | MODE_4FSK | 256 | rician3 | 47.90 | 0.0240 | 2135.1 | 0 |
| BB-3cm-AB | ax25 | MODE_4FSK | 256 | rayleigh | 47.90 | 0.2440 | 1654.2 | 0 |
| BB-3cm-AB | ax25 | MODE_2FSK | 256 | none | 47.90 | 0.0000 | 1093.9 | 0 |
| BB-3cm-AB | ax25 | MODE_2FSK | 256 | rician10 | 47.90 | 0.0000 | 1093.8 | 0 |
| BB-3cm-AB | ax25 | MODE_QAM16 | 256 | none | 44.89 | 0.0000 | 7779.7 | 0 |
| BB-3cm-AB | ax25 | MODE_2FSK | 256 | rician3 | 47.90 | 0.0200 | 1072.1 | 0 |
| BB-3cm-AB | ax25 | MODE_8PSK | 256 | none | 47.90 | 0.0000 | 2917.8 | 0 |
| BB-3cm-AB | ax25 | MODE_2FSK | 256 | rayleigh | 47.90 | 0.1980 | 877.3 | 0 |
| BB-3cm-AB | ax25 | MODE_8PSK | 256 | rician3 | 47.90 | 0.3090 | 2015.9 | 0 |
| BB-3cm-AB | ax25 | MODE_8PSK | 256 | rician10 | 47.90 | 0.0000 | 2917.5 | 0 |
| BB-3cm-AB | ax25 | MODE_8PSK | 256 | rayleigh | 47.90 | 0.9630 | 107.9 | 0 |
| BB-3cm-AB | ax25 | MODE_QPSK | 256 | none | 47.90 | 0.0000 | 1944.9 | 0 |
| BB-3cm-AB | ax25 | MODE_QAM64_6250 | 256 | none | 40.73 | 0.0000 | 30386.5 | 0 |
| BB-3cm-AB | ax25 | MODE_QAM64_6250 | 256 | rician10 | 40.73 | 0.0080 | 30148.0 | 0 |
| BB-3cm-AB | ax25 | MODE_QAM16 | 256 | rician10 | 44.89 | 0.0010 | 7772.4 | 0 |
| BB-3cm-AB | ax25 | MODE_QPSK | 256 | rician3 | 47.90 | 0.1750 | 1604.7 | 0 |
| BB-3cm-AB | ax25 | MODE_QPSK | 256 | rayleigh | 47.90 | 0.8890 | 215.9 | 0 |
| BB-3cm-AB | ax25 | MODE_QPSK | 256 | rician10 | 47.90 | 0.0000 | 1944.9 | 0 |
| BB-3cm-AB | ax25 | MODE_QAM64_6250 | 256 | rician3 | 40.73 | 0.5000 | 15194.6 | 0 |
| BB-3cm-AB | ax25 | MODE_QAM16 | 256 | rayleigh | 44.89 | 0.9630 | 287.9 | 0 |
| BB-3cm-AB | ax25 | MODE_QAM64_6250 | 256 | rayleigh | 40.73 | 0.9680 | 972.4 | 29 |
| BB-3cm-AB | ax25 | MODE_QAM16 | 256 | rician3 | 44.89 | 0.3200 | 5289.6 | 0 |
| BB-3cm-AB | ax25 | MODE_QAM64_12500 | 256 | none | 37.72 | 0.0000 | 60783.5 | 0 |
| BB-3cm-AB | ax25 | MODE_QAM64_12500 | 256 | rician10 | 37.72 | 0.0000 | 60778.2 | 0 |
| BB-3cm-AB | ax25 | MODE_QAM256 | 256 | none | 37.72 | 0.0000 | 81032.9 | 0 |
| BB-3cm-AB | ax25 | MODE_QAM64_12500 | 256 | rician3 | 37.72 | 0.2090 | 48075.6 | 0 |
| BB-3cm-AB | ax25 | MODE_QAM256 | 256 | rician10 | 37.72 | 0.2180 | 63381.0 | 0 |
| BB-3cm-AB | ax25 | MODE_QAM64_12500 | 256 | rayleigh | 37.72 | 0.7900 | 12764.5 | 0 |
| BB-3cm-AB | ax25 | MODE_QAM256 | 256 | rician3 | 37.72 | 0.8560 | 11670.3 | 0 |
| BB-3cm-AB | ax25 | MODE_QAM256 | 256 | rayleigh | 37.72 | 1.0000 | 0.0 | 0 |
| BB-3cm-AB | ax25 | MODE_BPSK | 256 | none | 47.90 | 0.0000 | 972.5 | 0 |
| BB-3cm-AB | ax25 | MODE_BPSK | 256 | rician10 | 47.90 | 0.0000 | 972.5 | 0 |
| BB-3cm-AB | ax25 | MODE_QPSK_12500 | 256 | none | 37.72 | 0.0000 | 20261.1 | 0 |
| BB-3cm-AB | ax25 | MODE_BPSK | 256 | rayleigh | 47.90 | 0.8810 | 115.7 | 0 |
| BB-3cm-AB | ax25 | MODE_BPSK | 256 | rician3 | 47.90 | 0.1920 | 785.7 | 0 |
| BB-3cm-AB | ax25 | MODE_8PSK_12500 | 256 | none | 37.72 | 0.0000 | 30386.9 | 0 |
| BB-3cm-AB | ax25 | MODE_QAM16_12500 | 256 | none | 37.72 | 0.0000 | 40521.9 | 0 |
| BB-3cm-AB | ax25 | MODE_8PSK_12500 | 256 | rician10 | 37.72 | 0.0000 | 30391.7 | 0 |
| BB-3cm-AB | ax25 | MODE_8PSK_12500 | 256 | rayleigh | 37.72 | 0.2550 | 22640.0 | 0 |
| BB-3cm-AB | ax25 | MODE_8PSK_12500 | 256 | rician3 | 37.72 | 0.0300 | 29477.4 | 0 |
| BB-3cm-AB | fx25 | MODE_2FSK | 64 | none | 47.90 | 0.0000 | 455.5 | 0 |
| BB-3cm-AB | fx25 | MODE_4FSK | 64 | none | 47.90 | 0.0000 | 911.0 | 0 |
| BB-3cm-AB | ax25 | MODE_QPSK_12500 | 256 | rician10 | 37.72 | 0.0000 | 20257.7 | 0 |
| BB-3cm-AB | fx25 | MODE_4FSK | 64 | rician10 | 47.90 | 0.0000 | 911.0 | 0 |
| BB-3cm-AB | ax25 | MODE_QAM16_12500 | 256 | rician3 | 37.72 | 0.0520 | 38417.4 | 0 |
| BB-3cm-AB | ax25 | MODE_QAM16_12500 | 256 | rician10 | 37.72 | 0.0000 | 40516.3 | 0 |
| BB-3cm-AB | ax25 | MODE_QAM16_12500 | 256 | rayleigh | 37.72 | 0.4520 | 22205.9 | 0 |
| BB-3cm-AB | ax25 | MODE_QPSK_12500 | 256 | rician3 | 37.72 | 0.0060 | 20138.8 | 0 |
| BB-3cm-AB | ax25 | MODE_QPSK_12500 | 256 | rayleigh | 37.72 | 0.1600 | 17017.8 | 0 |
| BB-3cm-AB | fx25 | MODE_2FSK | 64 | rician10 | 47.90 | 0.0000 | 455.5 | 0 |
| BB-3cm-AB | fx25 | MODE_2FSK | 64 | rician3 | 47.90 | 0.0000 | 455.5 | 0 |
| BB-3cm-AB | fx25 | MODE_8FSK | 64 | none | 47.90 | 0.0000 | 1366.5 | 0 |
| BB-3cm-AB | fx25 | MODE_4FSK | 64 | rician3 | 47.90 | 0.0000 | 911.0 | 0 |
| BB-3cm-AB | fx25 | MODE_2FSK | 64 | rayleigh | 47.90 | 0.0000 | 455.5 | 0 |
| BB-3cm-AB | fx25 | MODE_16FSK | 64 | none | 47.90 | 0.0000 | 1822.0 | 0 |
| BB-3cm-AB | fx25 | MODE_16FSK | 64 | rician3 | 47.90 | 0.0000 | 1822.0 | 0 |
| BB-3cm-AB | fx25 | MODE_16FSK | 64 | rician10 | 47.90 | 0.0000 | 1822.0 | 0 |
| BB-3cm-AB | fx25 | MODE_8FSK | 64 | rayleigh | 47.90 | 0.0000 | 1366.5 | 0 |
| BB-3cm-AB | fx25 | MODE_8FSK | 64 | rician10 | 47.90 | 0.0000 | 1366.5 | 0 |
| BB-3cm-AB | fx25 | MODE_8FSK | 64 | rician3 | 47.90 | 0.0000 | 1366.5 | 0 |
| BB-3cm-AB | fx25 | MODE_16FSK | 64 | rayleigh | 47.90 | 0.0010 | 1820.2 | 0 |
| BB-3cm-AB | fx25 | MODE_4FSK | 64 | rayleigh | 47.90 | 0.0000 | 911.0 | 0 |
| BB-3cm-AB | ax25 | MODE_BPSK_12500 | 256 | none | 37.72 | 0.0000 | 10130.4 | 0 |
| BB-3cm-AB | fx25 | MODE_8PSK | 64 | none | 47.90 | 0.0000 | 1214.9 | 0 |
| BB-3cm-AB | fx25 | MODE_8PSK | 64 | rician10 | 47.90 | 0.0000 | 1214.9 | 0 |
| BB-3cm-AB | fx25 | MODE_8PSK | 64 | rician3 | 47.90 | 0.1510 | 1031.4 | 0 |
| BB-3cm-AB | fx25 | MODE_QPSK | 64 | none | 47.90 | 0.0000 | 809.9 | 0 |
| BB-3cm-AB | fx25 | MODE_QAM16 | 64 | none | 44.89 | 0.0000 | 3239.7 | 0 |
| BB-3cm-AB | fx25 | MODE_8PSK | 64 | rayleigh | 47.90 | 0.8230 | 215.0 | 0 |
| BB-3cm-AB | ax25 | MODE_BPSK_12500 | 256 | rician3 | 37.72 | 0.0230 | 9897.4 | 0 |
| BB-3cm-AB | fx25 | MODE_QPSK | 64 | rician3 | 47.90 | 0.0760 | 748.4 | 0 |
| BB-3cm-AB | fx25 | MODE_QPSK | 64 | rician10 | 47.90 | 0.0000 | 809.9 | 0 |
| BB-3cm-AB | fx25 | MODE_QAM16 | 64 | rician10 | 44.89 | 0.0000 | 3239.7 | 0 |
| BB-3cm-AB | fx25 | MODE_QAM64_6250 | 64 | none | 40.73 | 0.0000 | 12654.9 | 0 |
| BB-3cm-AB | ax25 | MODE_BPSK_12500 | 256 | rayleigh | 37.72 | 0.1820 | 8285.3 | 0 |
| BB-3cm-AB | ax25 | MODE_BPSK_12500 | 256 | rician10 | 37.72 | 0.0000 | 10129.8 | 0 |
| BB-3cm-AB | fx25 | MODE_QPSK | 64 | rayleigh | 47.90 | 0.5740 | 345.0 | 0 |
| BB-3cm-AB | fx25 | MODE_QAM64_6250 | 64 | rician10 | 40.73 | 0.0000 | 12654.9 | 0 |
| BB-3cm-AB | fx25 | MODE_QAM16 | 64 | rician3 | 44.89 | 0.1160 | 2863.9 | 0 |
| BB-3cm-AB | fx25 | MODE_QAM64_6250 | 64 | rician3 | 40.73 | 0.1580 | 10655.4 | 0 |
| BB-3cm-AB | fx25 | MODE_QAM16 | 64 | rayleigh | 44.89 | 0.7200 | 907.1 | 0 |
| BB-3cm-AB | fx25 | MODE_BPSK | 64 | none | 47.90 | 0.0000 | 405.0 | 0 |
| BB-3cm-AB | fx25 | MODE_QAM64_6250 | 64 | rayleigh | 40.73 | 0.7660 | 2961.3 | 0 |
| BB-3cm-AB | fx25 | MODE_QAM64_12500 | 64 | none | 37.72 | 0.0000 | 25309.8 | 0 |
| BB-3cm-AB | fx25 | MODE_QAM256 | 64 | none | 37.72 | 0.0000 | 33746.4 | 0 |
| BB-3cm-AB | fx25 | MODE_QAM64_12500 | 64 | rician10 | 37.72 | 0.0000 | 25309.8 | 0 |
| BB-3cm-AB | fx25 | MODE_QAM64_12500 | 64 | rician3 | 37.72 | 0.0600 | 23791.3 | 0 |
| BB-3cm-AB | fx25 | MODE_QAM256 | 64 | rician10 | 37.72 | 0.0120 | 33341.4 | 0 |
| BB-3cm-AB | fx25 | MODE_QAM64_12500 | 64 | rayleigh | 37.72 | 0.5130 | 12325.9 | 0 |
| BB-3cm-AB | fx25 | MODE_QAM256 | 64 | rician3 | 37.72 | 0.4630 | 18121.8 | 0 |
| BB-3cm-AB | fx25 | MODE_QAM256 | 64 | rayleigh | 37.72 | 0.9090 | 3070.9 | 0 |
| BB-3cm-AB | fx25 | MODE_BPSK | 64 | rician3 | 47.90 | 0.0390 | 389.2 | 0 |
| BB-3cm-AB | fx25 | MODE_BPSK | 64 | rician10 | 47.90 | 0.0000 | 405.0 | 0 |
| BB-3cm-AB | fx25 | MODE_QAM16_12500 | 64 | none | 37.72 | 0.0000 | 16873.2 | 0 |
| BB-3cm-AB | fx25 | MODE_BPSK | 64 | rayleigh | 47.90 | 0.8530 | 59.5 | 0 |
| BB-3cm-AB | fx25 | MODE_8PSK_12500 | 64 | none | 37.72 | 0.0000 | 12654.9 | 0 |
| BB-3cm-AB | fx25 | MODE_QPSK_12500 | 64 | none | 37.72 | 0.0000 | 8436.6 | 0 |
| BB-3cm-AB | fx25 | MODE_8PSK_12500 | 64 | rician10 | 37.72 | 0.0000 | 12654.9 | 0 |
| BB-3cm-AB | fx25 | MODE_8PSK_12500 | 64 | rayleigh | 37.72 | 0.1430 | 10845.2 | 0 |
| BB-3cm-AB | fx25 | MODE_8PSK_12500 | 64 | rician3 | 37.72 | 0.0120 | 12503.0 | 0 |
| BB-3cm-AB | fx25 | MODE_QAM16_12500 | 64 | rician10 | 37.72 | 0.0000 | 16873.2 | 0 |
| BB-3cm-AB | fx25 | MODE_QAM16_12500 | 64 | rician3 | 37.72 | 0.0200 | 16535.7 | 0 |
| BB-3cm-AB | fx25 | MODE_QPSK_12500 | 64 | rician3 | 37.72 | 0.0020 | 8419.7 | 0 |
| BB-3cm-AB | fx25 | MODE_QPSK_12500 | 64 | rician10 | 37.72 | 0.0000 | 8436.6 | 0 |
| BB-3cm-AB | fx25 | MODE_QAM16_12500 | 64 | rayleigh | 37.72 | 0.2120 | 13296.1 | 0 |
| BB-3cm-AB | fx25 | MODE_QPSK_12500 | 64 | rayleigh | 37.72 | 0.0780 | 7778.5 | 0 |
| BB-3cm-AB | fx25 | MODE_BPSK_12500 | 64 | none | 37.72 | 0.0000 | 4218.3 | 0 |
| BB-3cm-AB | fx25 | MODE_BPSK_12500 | 64 | rician10 | 37.72 | 0.0000 | 4218.3 | 0 |
| BB-3cm-AB | fx25 | MODE_BPSK_12500 | 64 | rician3 | 37.72 | 0.0040 | 4201.4 | 0 |
| BB-3cm-AB | fx25 | MODE_BPSK_12500 | 64 | rayleigh | 37.72 | 0.0600 | 3965.2 | 0 |
| BB-3cm-AB | fx25 | MODE_8FSK | 256 | none | 47.90 | 0.0000 | 2507.0 | 0 |
| BB-3cm-AB | fx25 | MODE_4FSK | 256 | none | 47.90 | 0.0000 | 1671.3 | 0 |
| BB-3cm-AB | fx25 | MODE_16FSK | 256 | none | 47.90 | 0.0000 | 3342.7 | 0 |
| BB-3cm-AB | fx25 | MODE_8FSK | 256 | rician10 | 47.90 | 0.0000 | 2507.0 | 0 |
| BB-3cm-AB | fx25 | MODE_8FSK | 256 | rician3 | 47.90 | 0.0000 | 2507.0 | 0 |
| BB-3cm-AB | fx25 | MODE_8FSK | 256 | rayleigh | 47.90 | 0.0000 | 2507.0 | 0 |
| BB-3cm-AB | fx25 | MODE_2FSK | 256 | none | 47.90 | 0.0000 | 835.7 | 0 |
| BB-3cm-AB | fx25 | MODE_4FSK | 256 | rician10 | 47.90 | 0.0000 | 1671.3 | 0 |
| BB-3cm-AB | fx25 | MODE_16FSK | 256 | rayleigh | 47.90 | 0.0000 | 3342.7 | 0 |
| BB-3cm-AB | fx25 | MODE_16FSK | 256 | rician10 | 47.90 | 0.0000 | 3342.7 | 0 |
| BB-3cm-AB | fx25 | MODE_4FSK | 256 | rician3 | 47.90 | 0.0000 | 1671.3 | 0 |
| BB-3cm-AB | fx25 | MODE_16FSK | 256 | rician3 | 47.90 | 0.0000 | 3342.7 | 0 |
| BB-3cm-AB | fx25 | MODE_4FSK | 256 | rayleigh | 47.90 | 0.0000 | 1671.3 | 0 |
| BB-3cm-AB | fx25 | MODE_2FSK | 256 | rician3 | 47.90 | 0.0000 | 835.7 | 0 |
| BB-3cm-AB | fx25 | MODE_2FSK | 256 | rician10 | 47.90 | 0.0000 | 835.7 | 0 |
| BB-3cm-AB | fx25 | MODE_2FSK | 256 | rayleigh | 47.90 | 0.0000 | 835.7 | 0 |
| BB-3cm-AB | fx25 | MODE_QAM16 | 256 | none | 44.89 | 0.0000 | 5943.0 | 0 |
| BB-3cm-AB | fx25 | MODE_8PSK | 256 | none | 47.90 | 0.0000 | 2228.6 | 0 |
| BB-3cm-AB | fx25 | MODE_8PSK | 256 | rayleigh | 47.90 | 0.9740 | 57.9 | 0 |
| BB-3cm-AB | fx25 | MODE_QPSK | 256 | none | 47.90 | 0.0000 | 1485.8 | 0 |
| BB-3cm-AB | fx25 | MODE_8PSK | 256 | rician3 | 47.90 | 0.7650 | 523.7 | 0 |
| BB-3cm-AB | fx25 | MODE_8PSK | 256 | rician10 | 47.90 | 0.0080 | 2210.8 | 0 |
| BB-3cm-AB | fx25 | MODE_QAM64_6250 | 256 | none | 40.73 | 0.0000 | 23215.0 | 0 |
| BB-3cm-AB | fx25 | MODE_QAM16 | 256 | rician10 | 44.89 | 0.0000 | 5943.0 | 0 |
| BB-3cm-AB | fx25 | MODE_QAM64_6250 | 256 | rician10 | 40.73 | 0.0200 | 22750.7 | 0 |
| BB-3cm-AB | fx25 | MODE_QAM16 | 256 | rician3 | 44.89 | 0.5850 | 2466.4 | 0 |
| BB-3cm-AB | fx25 | MODE_QAM16 | 256 | rayleigh | 44.89 | 0.9540 | 273.4 | 0 |
| BB-3cm-AB | fx25 | MODE_QAM64_12500 | 256 | none | 37.72 | 0.0000 | 46430.0 | 0 |
| BB-3cm-AB | fx25 | MODE_QAM64_6250 | 256 | rician3 | 40.73 | 0.5360 | 10771.8 | 0 |
| BB-3cm-AB | fx25 | MODE_QAM64_12500 | 256 | rician10 | 37.72 | 0.0010 | 46383.5 | 0 |
| BB-3cm-AB | fx25 | MODE_QAM64_6250 | 256 | rayleigh | 40.73 | 0.9430 | 1323.3 | 0 |
| BB-3cm-AB | fx25 | MODE_QPSK | 256 | rician3 | 47.90 | 0.5640 | 647.8 | 0 |
| BB-3cm-AB | fx25 | MODE_QPSK | 256 | rayleigh | 47.90 | 0.9170 | 123.3 | 0 |
| BB-3cm-AB | fx25 | MODE_QPSK | 256 | rician10 | 47.90 | 0.0000 | 1485.8 | 0 |
| BB-3cm-AB | fx25 | MODE_QAM64_12500 | 256 | rician3 | 37.72 | 0.1580 | 39094.0 | 0 |
| BB-3cm-AB | fx25 | MODE_QAM256 | 256 | none | 37.72 | 0.0000 | 61906.6 | 0 |
| BB-3cm-AB | fx25 | MODE_QAM256 | 256 | rician10 | 37.72 | 0.0760 | 57201.7 | 0 |
| BB-3cm-AB | fx25 | MODE_QAM64_12500 | 256 | rayleigh | 37.72 | 0.8870 | 5246.6 | 0 |
| BB-3cm-AB | fx25 | MODE_QAM256 | 256 | rayleigh | 37.72 | 0.9970 | 185.7 | 0 |
| BB-3cm-AB | fx25 | MODE_QAM256 | 256 | rician3 | 37.72 | 0.7870 | 13186.1 | 0 |
| BB-3cm-AB | fx25 | MODE_BPSK | 256 | none | 47.90 | 0.0000 | 742.9 | 0 |
| BB-3cm-AB | fx25 | MODE_QAM16_12500 | 256 | none | 37.72 | 0.0000 | 30953.3 | 0 |
| BB-3cm-AB | fx25 | MODE_BPSK | 256 | rician3 | 47.90 | 0.3480 | 484.4 | 0 |
| BB-3cm-AB | fx25 | MODE_QPSK_12500 | 256 | none | 37.72 | 0.0000 | 15476.7 | 0 |
| BB-3cm-AB | fx25 | MODE_BPSK | 256 | rayleigh | 47.90 | 0.9210 | 58.7 | 0 |
| BB-3cm-AB | fx25 | MODE_BPSK | 256 | rician10 | 47.90 | 0.0000 | 742.9 | 0 |
| BB-3cm-AB | fx25 | MODE_8PSK_12500 | 256 | none | 37.72 | 0.0000 | 23215.0 | 0 |
| BB-3cm-AB | fx25 | MODE_8PSK_12500 | 256 | rician10 | 37.72 | 0.0000 | 23215.0 | 0 |
| BB-3cm-AB | fx25 | MODE_8PSK_12500 | 256 | rician3 | 37.72 | 0.0890 | 21148.9 | 0 |
| BB-3cm-AB | il2p | MODE_2FSK | 64 | none | 47.90 | 0.0000 | 876.6 | 0 |
| BB-3cm-AB | fx25 | MODE_8PSK_12500 | 256 | rayleigh | 37.72 | 0.6190 | 8844.9 | 0 |
| BB-3cm-AB | il2p | MODE_4FSK | 64 | none | 47.90 | 0.0000 | 1753.3 | 0 |
| BB-3cm-AB | il2p | MODE_2FSK | 64 | rician10 | 47.90 | 0.0000 | 876.6 | 0 |
| BB-3cm-AB | il2p | MODE_4FSK | 64 | rician10 | 47.90 | 0.0000 | 1753.3 | 0 |
| BB-3cm-AB | il2p | MODE_2FSK | 64 | rician3 | 47.90 | 0.0000 | 876.6 | 0 |
| BB-3cm-AB | il2p | MODE_4FSK | 64 | rician3 | 47.90 | 0.0150 | 1727.0 | 15 |
| BB-3cm-AB | il2p | MODE_2FSK | 64 | rayleigh | 47.90 | 0.0040 | 873.1 | 4 |
| BB-3cm-AB | fx25 | MODE_QPSK_12500 | 256 | rician10 | 37.72 | 0.0000 | 15476.7 | 0 |
| BB-3cm-AB | il2p | MODE_8FSK | 64 | none | 47.90 | 0.0000 | 2629.9 | 0 |
| BB-3cm-AB | il2p | MODE_8FSK | 64 | rician10 | 47.90 | 0.0000 | 2629.9 | 0 |
| BB-3cm-AB | il2p | MODE_8FSK | 64 | rician3 | 47.90 | 0.0020 | 2624.6 | 2 |
| BB-3cm-AB | fx25 | MODE_QPSK_12500 | 256 | rician3 | 37.72 | 0.0690 | 14408.8 | 0 |
| BB-3cm-AB | il2p | MODE_4FSK | 64 | rayleigh | 47.90 | 0.0600 | 1648.1 | 710 |
| BB-3cm-AB | il2p | MODE_8FSK | 64 | rayleigh | 47.90 | 0.0060 | 2614.1 | 631 |
| BB-3cm-AB | il2p | MODE_16FSK | 64 | none | 47.90 | 0.0000 | 3506.5 | 0 |
| BB-3cm-AB | il2p | MODE_16FSK | 64 | rician10 | 47.90 | 0.0000 | 3506.5 | 0 |
| BB-3cm-AB | il2p | MODE_16FSK | 64 | rician3 | 47.90 | 0.0840 | 3212.0 | 84 |
| BB-3cm-AB | il2p | MODE_16FSK | 64 | rayleigh | 47.90 | 0.3650 | 2226.6 | 864 |
| BB-3cm-AB | fx25 | MODE_QPSK_12500 | 256 | rayleigh | 37.72 | 0.5020 | 7707.4 | 0 |
| BB-3cm-AB | fx25 | MODE_QAM16_12500 | 256 | rician10 | 37.72 | 0.0000 | 30953.3 | 0 |
| BB-3cm-AB | fx25 | MODE_QAM16_12500 | 256 | rician3 | 37.72 | 0.1350 | 26774.6 | 0 |
| BB-3cm-AB | fx25 | MODE_QAM16_12500 | 256 | rayleigh | 37.72 | 0.6830 | 9812.2 | 0 |
| BB-3cm-AB | il2p | MODE_QPSK | 64 | none | 47.90 | 0.0000 | 1559.0 | 0 |
| BB-3cm-AB | il2p | MODE_QPSK | 64 | rician10 | 47.90 | 0.0000 | 1559.0 | 0 |
| BB-3cm-AB | il2p | MODE_8PSK | 64 | none | 47.90 | 0.0000 | 2338.6 | 0 |
| BB-3cm-AB | il2p | MODE_QPSK | 64 | rician3 | 47.90 | 0.3560 | 1004.0 | 977 |
| BB-3cm-AB | il2p | MODE_QPSK | 64 | rayleigh | 47.90 | 0.8560 | 224.5 | 949 |
| BB-3cm-AB | il2p | MODE_8PSK | 64 | rician10 | 47.90 | 0.0000 | 2338.6 | 0 |
| BB-3cm-AB | il2p | MODE_8PSK | 64 | rician3 | 47.90 | 0.3790 | 1452.3 | 912 |
| BB-3cm-AB | il2p | MODE_QAM16 | 64 | none | 44.89 | 0.0000 | 6236.2 | 0 |
| BB-3cm-AB | il2p | MODE_8PSK | 64 | rayleigh | 47.90 | 0.9320 | 159.0 | 991 |
| BB-3cm-AB | il2p | MODE_QAM16 | 64 | rician10 | 44.89 | 0.0010 | 6229.9 | 1 |
| BB-3cm-AB | il2p | MODE_BPSK | 64 | none | 47.90 | 0.0000 | 779.5 | 0 |
| BB-3cm-AB | il2p | MODE_QAM64_6250 | 64 | none | 40.73 | 0.0000 | 24360.2 | 0 |
| BB-3cm-AB | il2p | MODE_BPSK | 64 | rician3 | 47.90 | 0.2890 | 554.2 | 900 |
| BB-3cm-AB | il2p | MODE_QAM16 | 64 | rician3 | 44.89 | 0.4490 | 3436.1 | 983 |
| BB-3cm-AB | il2p | MODE_QAM64_6250 | 64 | rician10 | 40.73 | 0.0270 | 23702.4 | 27 |
| BB-3cm-AB | il2p | MODE_QAM16 | 64 | rayleigh | 44.89 | 0.8730 | 792.0 | 984 |
| BB-3cm-AB | il2p | MODE_BPSK | 64 | rayleigh | 47.90 | 0.8620 | 107.6 | 969 |
| BB-3cm-AB | il2p | MODE_QAM64_6250 | 64 | rician3 | 40.73 | 0.3590 | 15614.9 | 977 |
| BB-3cm-AB | il2p | MODE_QAM64_6250 | 64 | rayleigh | 40.73 | 0.9070 | 2265.5 | 975 |
| BB-3cm-AB | il2p | MODE_BPSK | 64 | rician10 | 47.90 | 0.0000 | 779.5 | 0 |
| BB-3cm-AB | il2p | MODE_QAM64_12500 | 64 | none | 37.72 | 0.0000 | 48720.3 | 0 |
| BB-3cm-AB | il2p | MODE_QAM256 | 64 | none | 37.72 | 0.0000 | 64960.1 | 0 |
| BB-3cm-AB | il2p | MODE_QAM64_12500 | 64 | rician10 | 37.72 | 0.0000 | 48720.3 | 0 |
| BB-3cm-AB | il2p | MODE_QAM256 | 64 | rician10 | 37.72 | 0.1330 | 56320.4 | 133 |
| BB-3cm-AB | il2p | MODE_QAM64_12500 | 64 | rayleigh | 37.72 | 1.0000 | 0.0 | 1000 |
| BB-3cm-AB | il2p | MODE_QAM64_12500 | 64 | rician3 | 37.72 | 0.1350 | 42143.1 | 135 |
| BB-3cm-AB | il2p | MODE_QAM256 | 64 | rician3 | 37.72 | 0.9110 | 5781.4 | 1000 |
| BB-3cm-AB | il2p | MODE_QAM256 | 64 | rayleigh | 37.72 | 0.9660 | 2208.6 | 995 |
| BB-3cm-AB | fx25 | MODE_BPSK_12500 | 256 | none | 37.72 | 0.0000 | 7738.3 | 0 |
| BB-3cm-AB | il2p | MODE_QPSK_12500 | 64 | none | 37.72 | 0.0000 | 16240.0 | 0 |
| BB-3cm-AB | il2p | MODE_8PSK_12500 | 64 | none | 37.72 | 0.0000 | 24360.1 | 0 |
| BB-3cm-AB | il2p | MODE_8PSK_12500 | 64 | rician3 | 37.72 | 0.0340 | 23531.8 | 34 |
| BB-3cm-AB | il2p | MODE_8PSK_12500 | 64 | rayleigh | 37.72 | 0.2690 | 17807.2 | 977 |
| BB-3cm-AB | il2p | MODE_8PSK_12500 | 64 | rician10 | 37.72 | 0.0000 | 24360.1 | 0 |
| BB-3cm-AB | il2p | MODE_QAM16_12500 | 64 | none | 37.72 | 0.0000 | 32480.1 | 0 |
| BB-3cm-AB | il2p | MODE_QAM16_12500 | 64 | rician10 | 37.72 | 0.0000 | 32480.1 | 0 |
| BB-3cm-AB | il2p | MODE_QPSK_12500 | 64 | rician10 | 37.72 | 0.0000 | 16240.0 | 0 |
| BB-3cm-AB | il2p | MODE_QPSK_12500 | 64 | rician3 | 37.72 | 0.0550 | 15346.8 | 885 |
| BB-3cm-AB | il2p | MODE_QAM16_12500 | 64 | rician3 | 37.72 | 0.0840 | 29751.7 | 84 |
| BB-3cm-AB | il2p | MODE_QPSK_12500 | 64 | rayleigh | 37.72 | 0.2720 | 11822.7 | 752 |
| BB-3cm-AB | il2p | MODE_BPSK_12500 | 64 | none | 37.72 | 0.0000 | 8120.0 | 0 |
| BB-3cm-AB | il2p | MODE_QAM16_12500 | 64 | rayleigh | 37.72 | 0.3470 | 21209.5 | 488 |
| BB-3cm-AB | il2p | MODE_BPSK_12500 | 64 | rician3 | 37.72 | 0.0410 | 7787.1 | 41 |
| BB-3cm-AB | il2p | MODE_BPSK_12500 | 64 | rician10 | 37.72 | 0.0000 | 8120.0 | 0 |
| BB-3cm-AB | il2p | MODE_BPSK_12500 | 64 | rayleigh | 37.72 | 0.2540 | 6057.5 | 254 |
| BB-3cm-AB | fx25 | MODE_BPSK_12500 | 256 | rayleigh | 37.72 | 0.4080 | 4581.1 | 0 |
| BB-3cm-AB | fx25 | MODE_BPSK_12500 | 256 | rician3 | 37.72 | 0.0250 | 7544.9 | 0 |
| BB-3cm-AB | fx25 | MODE_BPSK_12500 | 256 | rician10 | 37.72 | 0.0000 | 7738.3 | 0 |
| BB-3cm-AB | il2p | MODE_4FSK | 256 | none | 47.90 | 0.0000 | 2136.2 | 0 |
| BB-3cm-AB | il2p | MODE_8FSK | 256 | none | 47.90 | 0.0000 | 3204.4 | 0 |
| BB-3cm-AB | il2p | MODE_16FSK | 256 | none | 47.90 | 0.0000 | 4272.5 | 0 |
| BB-3cm-AB | il2p | MODE_8FSK | 256 | rician10 | 47.90 | 0.0000 | 3204.4 | 0 |
| BB-3cm-AB | il2p | MODE_16FSK | 256 | rician10 | 47.90 | 0.0000 | 4272.5 | 0 |
| BB-3cm-AB | il2p | MODE_8FSK | 256 | rician3 | 47.90 | 0.0050 | 3188.3 | 5 |
| BB-3cm-AB | il2p | MODE_16FSK | 256 | rician3 | 47.90 | 0.0440 | 4084.5 | 44 |
| BB-3cm-AB | il2p | MODE_8FSK | 256 | rayleigh | 47.90 | 0.0290 | 3111.4 | 29 |
| BB-3cm-AB | il2p | MODE_4FSK | 256 | rician10 | 47.90 | 0.0000 | 2136.2 | 0 |
| BB-3cm-AB | il2p | MODE_16FSK | 256 | rayleigh | 47.90 | 0.3940 | 2589.1 | 394 |
| BB-3cm-AB | il2p | MODE_4FSK | 256 | rician3 | 47.90 | 0.0000 | 2136.2 | 0 |
| BB-3cm-AB | il2p | MODE_4FSK | 256 | rayleigh | 47.90 | 0.0260 | 2080.7 | 26 |
| BB-3cm-AB | il2p | MODE_2FSK | 256 | none | 47.90 | 0.0000 | 1068.1 | 0 |
| BB-3cm-AB | il2p | MODE_2FSK | 256 | rician10 | 47.90 | 0.0000 | 1068.1 | 0 |
| BB-3cm-AB | il2p | MODE_2FSK | 256 | rayleigh | 47.90 | 0.0060 | 1061.7 | 6 |
| BB-3cm-AB | il2p | MODE_2FSK | 256 | rician3 | 47.90 | 0.0020 | 1066.0 | 2 |
| BB-3cm-AB | il2p | MODE_QAM16 | 256 | none | 44.89 | 0.0000 | 7596.3 | 0 |
| BB-3cm-AB | il2p | MODE_8PSK | 256 | none | 47.90 | 0.0000 | 2848.6 | 0 |
| BB-3cm-AB | il2p | MODE_8PSK | 256 | rician3 | 47.90 | 0.5430 | 1301.8 | 959 |
| BB-3cm-AB | il2p | MODE_QPSK | 256 | none | 47.90 | 0.0000 | 1899.1 | 0 |
| BB-3cm-AB | il2p | MODE_8PSK | 256 | rayleigh | 47.90 | 0.9790 | 59.8 | 992 |
| BB-3cm-AB | il2p | MODE_8PSK | 256 | rician10 | 47.90 | 0.0040 | 2837.2 | 4 |
| BB-3cm-AB | il2p | MODE_QAM64_6250 | 256 | none | 40.73 | 0.0000 | 29673.2 | 0 |
| BB-3cm-AB | il2p | MODE_QAM64_6250 | 256 | rician10 | 40.73 | 0.0120 | 29317.2 | 12 |
| BB-3cm-AB | il2p | MODE_QAM16 | 256 | rician10 | 44.89 | 0.0080 | 7535.6 | 8 |
| BB-3cm-AB | il2p | MODE_QAM16 | 256 | rician3 | 44.89 | 0.3910 | 4626.2 | 896 |
| BB-3cm-AB | il2p | MODE_QAM16 | 256 | rayleigh | 44.89 | 0.9640 | 273.5 | 1000 |
| BB-3cm-AB | il2p | MODE_QPSK | 256 | rician10 | 47.90 | 0.0000 | 1899.1 | 0 |
| BB-3cm-AB | il2p | MODE_QAM64_12500 | 256 | none | 37.72 | 0.0000 | 59346.5 | 0 |
| BB-3cm-AB | il2p | MODE_QAM64_6250 | 256 | rician3 | 40.73 | 0.4120 | 17447.9 | 412 |
| BB-3cm-AB | il2p | MODE_QPSK | 256 | rayleigh | 47.90 | 0.9490 | 96.9 | 984 |
| BB-3cm-AB | il2p | MODE_QAM64_12500 | 256 | rician10 | 37.72 | 0.0000 | 59346.5 | 0 |
| BB-3cm-AB | il2p | MODE_QPSK | 256 | rician3 | 47.90 | 0.3690 | 1198.3 | 973 |
| BB-3cm-AB | il2p | MODE_QAM64_6250 | 256 | rayleigh | 40.73 | 0.9640 | 1068.2 | 1000 |
| BB-3cm-AB | il2p | MODE_QAM256 | 256 | none | 37.72 | 0.0000 | 79128.6 | 0 |
| BB-3cm-AB | il2p | MODE_QAM64_12500 | 256 | rician3 | 37.72 | 0.2100 | 46883.7 | 210 |
| BB-3cm-AB | il2p | MODE_QAM64_12500 | 256 | rayleigh | 37.72 | 0.8400 | 9495.4 | 995 |
| BB-3cm-AB | il2p | MODE_QAM256 | 256 | rician10 | 37.72 | 0.1020 | 71057.5 | 102 |
| BB-3cm-AB | il2p | MODE_QAM256 | 256 | rayleigh | 37.72 | 0.9970 | 237.4 | 1000 |
| BB-3cm-AB | il2p | MODE_QAM256 | 256 | rician3 | 37.72 | 0.8100 | 15034.4 | 810 |
| BB-3cm-AB | il2p | MODE_BPSK | 256 | none | 47.90 | 0.0000 | 949.5 | 0 |
| BB-3cm-AB | il2p | MODE_BPSK | 256 | rician10 | 47.90 | 0.0000 | 949.5 | 0 |
| BB-3cm-AB | il2p | MODE_BPSK | 256 | rician3 | 47.90 | 0.3380 | 628.6 | 338 |
| BB-3cm-AB | il2p | MODE_BPSK | 256 | rayleigh | 47.90 | 0.9210 | 75.0 | 921 |
| BB-3cm-AB | il2p | MODE_QAM16_12500 | 256 | none | 37.72 | 0.0000 | 39564.3 | 0 |
| BB-3cm-AB | il2p | MODE_8PSK_12500 | 256 | none | 37.72 | 0.0000 | 29673.2 | 0 |
| BB-3cm-AB | il2p | MODE_QPSK_12500 | 256 | none | 37.72 | 0.0000 | 19782.1 | 0 |
| BB-3cm-BA | ax25 | MODE_2FSK | 64 | none | 47.72 | 0.0000 | 895.7 | 0 |
| BB-3cm-AB | il2p | MODE_8PSK_12500 | 256 | rician3 | 37.72 | 0.0520 | 28130.2 | 52 |
| BB-3cm-AB | il2p | MODE_8PSK_12500 | 256 | rician10 | 37.72 | 0.0000 | 29673.2 | 0 |
| BB-3cm-AB | il2p | MODE_8PSK_12500 | 256 | rayleigh | 37.72 | 0.4160 | 17329.2 | 416 |
| BB-3cm-BA | ax25 | MODE_4FSK | 64 | none | 47.72 | 0.0000 | 1792.0 | 0 |
| BB-3cm-BA | ax25 | MODE_4FSK | 64 | rician10 | 47.72 | 0.0000 | 1792.0 | 0 |
| BB-3cm-BA | ax25 | MODE_4FSK | 64 | rician3 | 47.72 | 0.0070 | 1779.0 | 0 |
| BB-3cm-BA | ax25 | MODE_2FSK | 64 | rician10 | 47.72 | 0.0000 | 896.0 | 0 |
| BB-3cm-AB | il2p | MODE_QAM16_12500 | 256 | rician10 | 37.72 | 0.0000 | 39564.3 | 0 |
| BB-3cm-BA | ax25 | MODE_2FSK | 64 | rayleigh | 47.72 | 0.0630 | 839.4 | 0 |
| BB-3cm-BA | ax25 | MODE_2FSK | 64 | rician3 | 47.72 | 0.0060 | 890.7 | 0 |
| BB-3cm-BA | ax25 | MODE_4FSK | 64 | rayleigh | 47.72 | 0.0940 | 1623.2 | 0 |
| BB-3cm-BA | ax25 | MODE_8FSK | 64 | none | 47.72 | 0.0000 | 2687.6 | 0 |
| BB-3cm-BA | ax25 | MODE_8FSK | 64 | rician10 | 47.72 | 0.0000 | 2687.8 | 0 |
| BB-3cm-AB | il2p | MODE_QPSK_12500 | 256 | rician10 | 37.72 | 0.0000 | 19782.1 | 0 |
| BB-3cm-BA | ax25 | MODE_8FSK | 64 | rician3 | 47.72 | 0.0150 | 2647.0 | 0 |
| BB-3cm-AB | il2p | MODE_QAM16_12500 | 256 | rician3 | 37.72 | 0.0960 | 35766.1 | 96 |
| BB-3cm-BA | ax25 | MODE_16FSK | 64 | none | 47.72 | 0.0000 | 3582.5 | 0 |
| BB-3cm-AB | il2p | MODE_QAM16_12500 | 256 | rayleigh | 37.72 | 0.4600 | 21364.7 | 460 |
| BB-3cm-BA | ax25 | MODE_8FSK | 64 | rayleigh | 47.72 | 0.0580 | 2531.8 | 0 |
| BB-3cm-AB | il2p | MODE_QPSK_12500 | 256 | rician3 | 37.72 | 0.0170 | 19445.9 | 17 |
| BB-3cm-BA | ax25 | MODE_16FSK | 64 | rician10 | 47.72 | 0.0000 | 3583.7 | 0 |
| BB-3cm-BA | ax25 | MODE_16FSK | 64 | rayleigh | 47.72 | 0.1830 | 2927.6 | 0 |
| BB-3cm-BA | ax25 | MODE_16FSK | 64 | rician3 | 47.72 | 0.0270 | 3486.9 | 0 |
| BB-3cm-AB | il2p | MODE_QPSK_12500 | 256 | rayleigh | 37.72 | 0.3290 | 13273.8 | 989 |
| BB-3cm-BA | ax25 | MODE_8PSK | 64 | none | 47.72 | 0.0000 | 2389.7 | 0 |
| BB-3cm-BA | ax25 | MODE_8PSK | 64 | rician3 | 47.72 | 0.2020 | 1907.2 | 0 |
| BB-3cm-BA | ax25 | MODE_8PSK | 64 | rician10 | 47.72 | 0.0000 | 2389.9 | 0 |
| BB-3cm-BA | ax25 | MODE_8PSK | 64 | rayleigh | 47.72 | 0.8000 | 477.9 | 0 |
| BB-3cm-BA | ax25 | MODE_QPSK | 64 | none | 47.72 | 0.0000 | 1593.3 | 0 |
| BB-3cm-BA | ax25 | MODE_QPSK | 64 | rician10 | 47.72 | 0.0000 | 1593.5 | 0 |
| BB-3cm-BA | ax25 | MODE_QPSK | 64 | rayleigh | 47.72 | 0.5640 | 694.6 | 0 |
| BB-3cm-BA | ax25 | MODE_QPSK | 64 | rician3 | 47.72 | 0.0790 | 1467.6 | 0 |
| BB-3cm-BA | ax25 | MODE_QAM16 | 64 | none | 44.71 | 0.0000 | 6373.2 | 0 |
| BB-3cm-BA | ax25 | MODE_QAM16 | 64 | rayleigh | 44.71 | 0.8190 | 1153.6 | 0 |
| BB-3cm-BA | ax25 | MODE_QAM16 | 64 | rician3 | 44.71 | 0.2030 | 5079.5 | 0 |
| BB-3cm-BA | ax25 | MODE_QAM64_6250 | 64 | rician10 | 40.56 | 0.0060 | 24744.8 | 0 |
| BB-3cm-BA | ax25 | MODE_QAM64_6250 | 64 | none | 40.56 | 0.0000 | 24893.6 | 0 |
| BB-3cm-BA | ax25 | MODE_QAM16 | 64 | rician10 | 44.71 | 0.0020 | 6358.3 | 0 |
| BB-3cm-BA | ax25 | MODE_QAM64_6250 | 64 | rician3 | 40.56 | 0.2150 | 19539.2 | 0 |
| BB-3cm-BA | ax25 | MODE_QAM64_6250 | 64 | rayleigh | 40.56 | 0.8850 | 2863.3 | 0 |
| BB-3cm-BA | ax25 | MODE_BPSK | 64 | none | 47.72 | 0.0000 | 796.6 | 0 |
| BB-3cm-BA | ax25 | MODE_QAM64_12500 | 64 | none | 37.55 | 0.0000 | 49800.8 | 0 |
| BB-3cm-BA | ax25 | MODE_QAM256 | 64 | none | 37.55 | 0.0000 | 66379.7 | 0 |
| BB-3cm-BA | ax25 | MODE_QAM256 | 64 | rician10 | 37.55 | 0.0680 | 61865.9 | 0 |
| BB-3cm-BA | ax25 | MODE_BPSK | 64 | rician3 | 47.72 | 0.0580 | 750.5 | 0 |
| BB-3cm-BA | ax25 | MODE_QAM256 | 64 | rician3 | 37.55 | 0.8450 | 10289.7 | 0 |
| BB-3cm-BA | ax25 | MODE_QAM64_12500 | 64 | rician3 | 37.55 | 0.1820 | 40733.2 | 0 |
| BB-3cm-BA | ax25 | MODE_QAM64_12500 | 64 | rayleigh | 37.55 | 0.7150 | 14191.9 | 0 |
| BB-3cm-BA | ax25 | MODE_QAM64_12500 | 64 | rician10 | 37.55 | 0.0000 | 49790.3 | 0 |
| BB-3cm-BA | ax25 | MODE_BPSK | 64 | rayleigh | 47.72 | 0.5270 | 376.9 | 0 |
| BB-3cm-BA | ax25 | MODE_QAM256 | 64 | rayleigh | 37.55 | 1.0000 | 0.0 | 0 |
| BB-3cm-BA | ax25 | MODE_BPSK | 64 | rician10 | 47.72 | 0.0000 | 796.5 | 0 |
| BB-3cm-AB | il2p | MODE_BPSK_12500 | 256 | none | 37.72 | 0.0000 | 9891.1 | 0 |
| BB-3cm-BA | ax25 | MODE_8PSK_12500 | 64 | none | 37.55 | 0.0000 | 24898.0 | 0 |
| BB-3cm-BA | ax25 | MODE_8PSK_12500 | 64 | rician10 | 37.55 | 0.0000 | 24900.3 | 0 |
| BB-3cm-BA | ax25 | MODE_8PSK_12500 | 64 | rician3 | 37.55 | 0.0330 | 24073.6 | 0 |
| BB-3cm-BA | ax25 | MODE_8PSK_12500 | 64 | rayleigh | 37.55 | 0.1140 | 22059.9 | 0 |
| BB-3cm-BA | ax25 | MODE_QAM16_12500 | 64 | none | 37.55 | 0.0000 | 33197.1 | 0 |
| BB-3cm-BA | ax25 | MODE_QPSK_12500 | 64 | none | 37.55 | 0.0000 | 16596.9 | 0 |
| BB-3cm-BA | ax25 | MODE_QPSK_12500 | 64 | rician10 | 37.55 | 0.0000 | 16595.7 | 0 |
| BB-3cm-BA | ax25 | MODE_QAM16_12500 | 64 | rician10 | 37.55 | 0.0000 | 33189.7 | 0 |
| BB-3cm-BA | ax25 | MODE_QPSK_12500 | 64 | rician3 | 37.55 | 0.0130 | 16380.3 | 0 |
| BB-3cm-BA | ax25 | MODE_QPSK_12500 | 64 | rayleigh | 37.55 | 0.0680 | 15465.6 | 0 |
| BB-3cm-BA | ax25 | MODE_QAM16_12500 | 64 | rayleigh | 37.55 | 0.2120 | 26155.8 | 0 |
| BB-3cm-BA | ax25 | MODE_QAM16_12500 | 64 | rician3 | 37.55 | 0.0350 | 32028.4 | 0 |
| BB-3cm-BA | ax25 | MODE_BPSK_12500 | 64 | none | 37.55 | 0.0000 | 8297.4 | 0 |
| BB-3cm-BA | ax25 | MODE_BPSK_12500 | 64 | rayleigh | 37.55 | 0.0620 | 7783.8 | 0 |
| BB-3cm-BA | ax25 | MODE_BPSK_12500 | 64 | rician10 | 37.55 | 0.0000 | 8298.4 | 0 |
| BB-3cm-BA | ax25 | MODE_BPSK_12500 | 64 | rician3 | 37.55 | 0.0100 | 8212.6 | 0 |
| BB-3cm-AB | il2p | MODE_BPSK_12500 | 256 | rician10 | 37.72 | 0.0000 | 9891.1 | 0 |
| BB-3cm-AB | il2p | MODE_BPSK_12500 | 256 | rician3 | 37.72 | 0.0350 | 9544.9 | 540 |
| BB-3cm-AB | il2p | MODE_BPSK_12500 | 256 | rayleigh | 37.72 | 0.3130 | 6795.2 | 629 |
| BB-3cm-BA | ax25 | MODE_8FSK | 256 | none | 47.72 | 0.0000 | 3281.6 | 0 |
| BB-3cm-BA | ax25 | MODE_16FSK | 256 | none | 47.72 | 0.0000 | 4375.2 | 0 |
| BB-3cm-BA | ax25 | MODE_4FSK | 256 | none | 47.72 | 0.0000 | 2188.0 | 0 |
| BB-3cm-BA | ax25 | MODE_16FSK | 256 | rician10 | 47.72 | 0.0000 | 4375.7 | 0 |
| BB-3cm-BA | ax25 | MODE_16FSK | 256 | rician3 | 47.72 | 0.0570 | 4126.1 | 0 |
| BB-3cm-BA | ax25 | MODE_8FSK | 256 | rician10 | 47.72 | 0.0000 | 3281.9 | 0 |
| BB-3cm-BA | ax25 | MODE_8FSK | 256 | rician3 | 47.72 | 0.0120 | 3242.0 | 0 |
| BB-3cm-BA | ax25 | MODE_16FSK | 256 | rayleigh | 47.72 | 0.4070 | 2594.5 | 0 |
| BB-3cm-BA | ax25 | MODE_8FSK | 256 | rayleigh | 47.72 | 0.2070 | 2602.5 | 0 |
| BB-3cm-BA | ax25 | MODE_4FSK | 256 | rayleigh | 47.72 | 0.2420 | 1658.4 | 0 |
| BB-3cm-BA | ax25 | MODE_4FSK | 256 | rician10 | 47.72 | 0.0000 | 2187.9 | 0 |
| BB-3cm-BA | ax25 | MODE_4FSK | 256 | rician3 | 47.72 | 0.0200 | 2144.0 | 0 |
| BB-3cm-BA | ax25 | MODE_2FSK | 256 | none | 47.72 | 0.0000 | 1093.9 | 0 |
| BB-3cm-BA | ax25 | MODE_2FSK | 256 | rician3 | 47.72 | 0.0190 | 1073.2 | 0 |
| BB-3cm-BA | ax25 | MODE_2FSK | 256 | rician10 | 47.72 | 0.0000 | 1093.9 | 0 |
| BB-3cm-BA | ax25 | MODE_QAM16 | 256 | none | 44.71 | 0.0000 | 7779.9 | 0 |
| BB-3cm-BA | ax25 | MODE_8PSK | 256 | none | 47.72 | 0.0000 | 2917.4 | 0 |
| BB-3cm-BA | ax25 | MODE_2FSK | 256 | rayleigh | 47.72 | 0.2040 | 870.7 | 0 |
| BB-3cm-BA | ax25 | MODE_8PSK | 256 | rician3 | 47.72 | 0.3140 | 2001.5 | 0 |
| BB-3cm-BA | ax25 | MODE_8PSK | 256 | rayleigh | 47.72 | 0.9690 | 90.4 | 0 |
| BB-3cm-BA | ax25 | MODE_8PSK | 256 | rician10 | 47.72 | 0.0030 | 2908.6 | 0 |
| BB-3cm-BA | ax25 | MODE_QPSK | 256 | none | 47.72 | 0.0000 | 1944.7 | 0 |
| BB-3cm-BA | ax25 | MODE_QAM64_6250 | 256 | none | 40.56 | 0.0000 | 30386.5 | 0 |
| BB-3cm-BA | ax25 | MODE_QAM64_6250 | 256 | rician10 | 40.56 | 0.0060 | 30209.1 | 0 |
| BB-3cm-BA | ax25 | MODE_QPSK | 256 | rician10 | 47.72 | 0.0000 | 1945.1 | 0 |
| BB-3cm-BA | ax25 | MODE_QPSK | 256 | rayleigh | 47.72 | 0.8880 | 217.8 | 0 |
| BB-3cm-BA | ax25 | MODE_QPSK | 256 | rician3 | 47.72 | 0.1870 | 1581.3 | 0 |
| BB-3cm-BA | ax25 | MODE_QAM16 | 256 | rician10 | 44.71 | 0.0030 | 7755.7 | 0 |
| BB-3cm-BA | ax25 | MODE_QAM64_12500 | 256 | none | 37.55 | 0.0000 | 60783.3 | 0 |
| BB-3cm-BA | ax25 | MODE_QAM16 | 256 | rayleigh | 44.71 | 0.9470 | 412.3 | 0 |
| BB-3cm-BA | ax25 | MODE_QAM16 | 256 | rician3 | 44.71 | 0.3270 | 5235.9 | 0 |
| BB-3cm-BA | ax25 | MODE_QAM64_6250 | 256 | rician3 | 40.56 | 0.4780 | 15863.1 | 0 |
| BB-3cm-BA | ax25 | MODE_QAM64_6250 | 256 | rayleigh | 40.56 | 0.9640 | 1094.0 | 0 |
| BB-3cm-BA | ax25 | MODE_QAM64_12500 | 256 | rician10 | 37.55 | 0.0000 | 60773.2 | 0 |
| BB-3cm-BA | ax25 | MODE_QAM64_12500 | 256 | rician3 | 37.55 | 0.1850 | 49540.1 | 0 |
| BB-3cm-BA | ax25 | MODE_QAM64_12500 | 256 | rayleigh | 37.55 | 0.8360 | 9968.0 | 0 |
| BB-3cm-BA | ax25 | MODE_QAM256 | 256 | none | 37.55 | 0.0000 | 81036.5 | 0 |
| BB-3cm-BA | ax25 | MODE_QAM256 | 256 | rayleigh | 37.55 | 0.9930 | 567.3 | 0 |
| BB-3cm-BA | ax25 | MODE_QAM256 | 256 | rician3 | 37.55 | 0.7650 | 19043.9 | 0 |
| BB-3cm-BA | ax25 | MODE_QAM256 | 256 | rician10 | 37.55 | 0.1090 | 72207.0 | 0 |
| BB-3cm-BA | ax25 | MODE_BPSK | 256 | none | 47.72 | 0.0000 | 972.5 | 0 |
| BB-3cm-BA | ax25 | MODE_BPSK | 256 | rician10 | 47.72 | 0.0000 | 972.4 | 0 |
| BB-3cm-BA | ax25 | MODE_BPSK | 256 | rayleigh | 47.72 | 0.8850 | 111.8 | 0 |
| BB-3cm-BA | ax25 | MODE_BPSK | 256 | rician3 | 47.72 | 0.1510 | 825.6 | 0 |
| BB-3cm-BA | ax25 | MODE_8PSK_12500 | 256 | none | 37.55 | 0.0000 | 30389.3 | 0 |
| BB-3cm-BA | ax25 | MODE_QAM16_12500 | 256 | none | 37.55 | 0.0000 | 40520.4 | 0 |
| BB-3cm-BA | ax25 | MODE_8PSK_12500 | 256 | rician10 | 37.55 | 0.0000 | 30391.6 | 0 |
| BB-3cm-BA | ax25 | MODE_8PSK_12500 | 256 | rician3 | 37.55 | 0.0220 | 29718.2 | 0 |
| BB-3cm-BA | ax25 | MODE_8PSK_12500 | 256 | rayleigh | 37.55 | 0.2050 | 24162.2 | 0 |
| BB-3cm-BA | ax25 | MODE_QPSK_12500 | 256 | none | 37.55 | 0.0000 | 20259.3 | 0 |
| BB-3cm-BA | fx25 | MODE_4FSK | 64 | none | 47.72 | 0.0000 | 911.0 | 0 |
| BB-3cm-BA | ax25 | MODE_QPSK_12500 | 256 | rician10 | 37.55 | 0.0000 | 20257.6 | 0 |
| BB-3cm-BA | fx25 | MODE_2FSK | 64 | none | 47.72 | 0.0000 | 455.5 | 0 |
| BB-3cm-BA | fx25 | MODE_4FSK | 64 | rician10 | 47.72 | 0.0000 | 911.0 | 0 |
| BB-3cm-BA | ax25 | MODE_QPSK_12500 | 256 | rayleigh | 37.55 | 0.1920 | 16369.6 | 0 |
| BB-3cm-BA | ax25 | MODE_QPSK_12500 | 256 | rician3 | 37.55 | 0.0150 | 19957.0 | 0 |
| BB-3cm-BA | ax25 | MODE_QAM16_12500 | 256 | rician10 | 37.55 | 0.0000 | 40518.3 | 0 |
| BB-3cm-BA | fx25 | MODE_2FSK | 64 | rician10 | 47.72 | 0.0000 | 455.5 | 0 |
| BB-3cm-BA | ax25 | MODE_QAM16_12500 | 256 | rician3 | 37.55 | 0.0730 | 37562.1 | 0 |
| BB-3cm-BA | ax25 | MODE_QAM16_12500 | 256 | rayleigh | 37.55 | 1.0000 | 0.0 | 0 |
| BB-3cm-BA | fx25 | MODE_8FSK | 64 | none | 47.72 | 0.0000 | 1366.5 | 0 |
| BB-3cm-BA | fx25 | MODE_4FSK | 64 | rician3 | 47.72 | 0.0000 | 911.0 | 0 |
| BB-3cm-BA | fx25 | MODE_2FSK | 64 | rayleigh | 47.72 | 0.0000 | 455.5 | 0 |
| BB-3cm-BA | fx25 | MODE_2FSK | 64 | rician3 | 47.72 | 0.0000 | 455.5 | 0 |
| BB-3cm-BA | fx25 | MODE_4FSK | 64 | rayleigh | 47.72 | 0.0000 | 911.0 | 0 |
| BB-3cm-BA | fx25 | MODE_8FSK | 64 | rician10 | 47.72 | 0.0000 | 1366.5 | 0 |
| BB-3cm-BA | fx25 | MODE_16FSK | 64 | none | 47.72 | 0.0000 | 1822.0 | 0 |
| BB-3cm-BA | fx25 | MODE_8FSK | 64 | rician3 | 47.72 | 0.0000 | 1366.5 | 0 |
| BB-3cm-BA | fx25 | MODE_8FSK | 64 | rayleigh | 47.72 | 0.0000 | 1366.5 | 0 |
| BB-3cm-BA | fx25 | MODE_16FSK | 64 | rician10 | 47.72 | 0.0000 | 1822.0 | 0 |
| BB-3cm-BA | fx25 | MODE_16FSK | 64 | rician3 | 47.72 | 0.0000 | 1822.0 | 0 |
| BB-3cm-BA | fx25 | MODE_16FSK | 64 | rayleigh | 47.72 | 0.0030 | 1816.5 | 0 |
| BB-3cm-BA | ax25 | MODE_BPSK_12500 | 256 | none | 37.55 | 0.0000 | 10128.8 | 0 |
| BB-3cm-BA | fx25 | MODE_8PSK | 64 | none | 47.72 | 0.0000 | 1214.9 | 0 |
| BB-3cm-BA | fx25 | MODE_8PSK | 64 | rician10 | 47.72 | 0.0020 | 1212.4 | 0 |
| BB-3cm-BA | fx25 | MODE_8PSK | 64 | rician3 | 47.72 | 0.1900 | 984.0 | 0 |
| BB-3cm-BA | fx25 | MODE_8PSK | 64 | rayleigh | 47.72 | 0.8270 | 210.2 | 0 |
| BB-3cm-BA | fx25 | MODE_QPSK | 64 | none | 47.72 | 0.0000 | 809.9 | 0 |
| BB-3cm-BA | fx25 | MODE_QPSK | 64 | rician10 | 47.72 | 0.0000 | 809.9 | 0 |
| BB-3cm-BA | fx25 | MODE_QAM16 | 64 | none | 44.71 | 0.0000 | 3239.7 | 0 |
| BB-3cm-BA | fx25 | MODE_QPSK | 64 | rician3 | 47.72 | 0.0790 | 745.9 | 0 |
| BB-3cm-BA | fx25 | MODE_QAM16 | 64 | rician10 | 44.71 | 0.0000 | 3239.7 | 0 |
| BB-3cm-BA | fx25 | MODE_QPSK | 64 | rayleigh | 47.72 | 0.5810 | 339.4 | 0 |
| BB-3cm-BA | ax25 | MODE_BPSK_12500 | 256 | rayleigh | 37.55 | 0.1650 | 8458.6 | 0 |
| BB-3cm-BA | ax25 | MODE_BPSK_12500 | 256 | rician3 | 37.55 | 0.0080 | 10048.0 | 0 |
| BB-3cm-BA | fx25 | MODE_QAM16 | 64 | rician3 | 44.71 | 0.1380 | 2792.6 | 0 |
| BB-3cm-BA | ax25 | MODE_BPSK_12500 | 256 | rician10 | 37.55 | 0.0000 | 10130.2 | 0 |
| BB-3cm-BA | fx25 | MODE_QAM64_6250 | 64 | none | 40.56 | 0.0000 | 12654.9 | 0 |
| BB-3cm-BA | fx25 | MODE_QAM64_6250 | 64 | rician10 | 40.56 | 0.0000 | 12654.9 | 0 |
| BB-3cm-BA | fx25 | MODE_QAM16 | 64 | rayleigh | 44.71 | 0.6950 | 988.1 | 0 |
| BB-3cm-BA | fx25 | MODE_QAM64_6250 | 64 | rayleigh | 40.56 | 0.7390 | 3302.9 | 0 |
| BB-3cm-BA | fx25 | MODE_QAM64_6250 | 64 | rician3 | 40.56 | 0.1520 | 10731.4 | 0 |
| BB-3cm-BA | fx25 | MODE_QAM64_12500 | 64 | none | 37.55 | 0.0000 | 25309.8 | 0 |
| BB-3cm-BA | fx25 | MODE_QAM256 | 64 | none | 37.55 | 0.0000 | 33746.4 | 0 |
| BB-3cm-BA | fx25 | MODE_QAM256 | 64 | rician10 | 37.55 | 0.0020 | 33678.9 | 0 |
| BB-3cm-BA | fx25 | MODE_QAM64_12500 | 64 | rician10 | 37.55 | 0.0000 | 25309.8 | 0 |
| BB-3cm-BA | fx25 | MODE_QAM64_12500 | 64 | rician3 | 37.55 | 0.0830 | 23209.1 | 0 |
| BB-3cm-BA | fx25 | MODE_QAM256 | 64 | rician3 | 37.55 | 0.3030 | 23521.2 | 0 |
| BB-3cm-BA | fx25 | MODE_QAM256 | 64 | rayleigh | 37.55 | 0.8850 | 3880.8 | 0 |
| BB-3cm-BA | fx25 | MODE_QAM64_12500 | 64 | rayleigh | 37.55 | 0.5380 | 11693.1 | 0 |
| BB-3cm-BA | fx25 | MODE_BPSK | 64 | none | 47.72 | 0.0000 | 405.0 | 0 |
| BB-3cm-BA | fx25 | MODE_BPSK | 64 | rician10 | 47.72 | 0.0000 | 405.0 | 0 |
| BB-3cm-BA | fx25 | MODE_BPSK | 64 | rayleigh | 47.72 | 0.4660 | 216.2 | 0 |
| BB-3cm-BA | fx25 | MODE_BPSK | 64 | rician3 | 47.72 | 0.0490 | 385.1 | 0 |
| BB-3cm-BA | fx25 | MODE_QAM16_12500 | 64 | none | 37.55 | 0.0000 | 16873.2 | 0 |
| BB-3cm-BA | fx25 | MODE_8PSK_12500 | 64 | none | 37.55 | 0.0000 | 12654.9 | 0 |
| BB-3cm-BA | fx25 | MODE_8PSK_12500 | 64 | rician10 | 37.55 | 0.0000 | 12654.9 | 0 |
| BB-3cm-BA | fx25 | MODE_8PSK_12500 | 64 | rician3 | 37.55 | 0.0170 | 12439.8 | 0 |
| BB-3cm-BA | fx25 | MODE_8PSK_12500 | 64 | rayleigh | 37.55 | 0.1660 | 10554.2 | 0 |
| BB-3cm-BA | fx25 | MODE_QAM16_12500 | 64 | rician10 | 37.55 | 0.0000 | 16873.2 | 0 |
| BB-3cm-BA | fx25 | MODE_QAM16_12500 | 64 | rician3 | 37.55 | 0.0300 | 16367.0 | 0 |
| BB-3cm-BA | fx25 | MODE_QPSK_12500 | 64 | none | 37.55 | 0.0000 | 8436.6 | 0 |
| BB-3cm-BA | fx25 | MODE_QAM16_12500 | 64 | rayleigh | 37.55 | 0.2370 | 12874.2 | 0 |
| BB-3cm-BA | fx25 | MODE_QPSK_12500 | 64 | rician10 | 37.55 | 0.0000 | 8436.6 | 0 |
| BB-3cm-BA | fx25 | MODE_QPSK_12500 | 64 | rayleigh | 37.55 | 0.0760 | 7795.4 | 0 |
| BB-3cm-BA | fx25 | MODE_QPSK_12500 | 64 | rician3 | 37.55 | 0.0130 | 8326.9 | 0 |
| BB-3cm-BA | fx25 | MODE_BPSK_12500 | 64 | none | 37.55 | 0.0000 | 4218.3 | 0 |
| BB-3cm-BA | fx25 | MODE_8FSK | 256 | none | 47.72 | 0.0000 | 2507.0 | 0 |
| BB-3cm-BA | fx25 | MODE_BPSK_12500 | 64 | rician10 | 37.55 | 0.0000 | 4218.3 | 0 |
| BB-3cm-BA | fx25 | MODE_BPSK_12500 | 64 | rayleigh | 37.55 | 0.0570 | 3977.9 | 0 |
| BB-3cm-BA | fx25 | MODE_BPSK_12500 | 64 | rician3 | 37.55 | 0.0060 | 4193.0 | 0 |
| BB-3cm-BA | fx25 | MODE_4FSK | 256 | none | 47.72 | 0.0000 | 1671.3 | 0 |
| BB-3cm-BA | fx25 | MODE_16FSK | 256 | none | 47.72 | 0.0000 | 3342.7 | 0 |
| BB-3cm-BA | fx25 | MODE_8FSK | 256 | rician10 | 47.72 | 0.0000 | 2507.0 | 0 |
| BB-3cm-BA | fx25 | MODE_8FSK | 256 | rician3 | 47.72 | 0.0000 | 2507.0 | 0 |
| BB-3cm-BA | fx25 | MODE_8FSK | 256 | rayleigh | 47.72 | 0.0000 | 2507.0 | 0 |
| BB-3cm-BA | fx25 | MODE_16FSK | 256 | rician10 | 47.72 | 0.0000 | 3342.7 | 0 |
| BB-3cm-BA | fx25 | MODE_4FSK | 256 | rayleigh | 47.72 | 0.0000 | 1671.3 | 0 |
| BB-3cm-BA | fx25 | MODE_16FSK | 256 | rician3 | 47.72 | 0.0000 | 3342.7 | 0 |
| BB-3cm-BA | fx25 | MODE_4FSK | 256 | rician10 | 47.72 | 0.0000 | 1671.3 | 0 |
| BB-3cm-BA | fx25 | MODE_4FSK | 256 | rician3 | 47.72 | 0.0000 | 1671.3 | 0 |
| BB-3cm-BA | fx25 | MODE_2FSK | 256 | none | 47.72 | 0.0000 | 835.7 | 0 |
| BB-3cm-BA | fx25 | MODE_16FSK | 256 | rayleigh | 47.72 | 0.0150 | 3292.6 | 0 |
| BB-3cm-BA | fx25 | MODE_2FSK | 256 | rician10 | 47.72 | 0.0000 | 835.7 | 0 |
| BB-3cm-BA | fx25 | MODE_QAM16 | 256 | none | 44.71 | 0.0000 | 5943.0 | 0 |
| BB-3cm-BA | fx25 | MODE_2FSK | 256 | rician3 | 47.72 | 0.0000 | 835.7 | 0 |
| BB-3cm-BA | fx25 | MODE_2FSK | 256 | rayleigh | 47.72 | 0.0000 | 835.7 | 0 |
| BB-3cm-BA | fx25 | MODE_8PSK | 256 | none | 47.72 | 0.0000 | 2228.6 | 0 |
| BB-3cm-BA | fx25 | MODE_8PSK | 256 | rician10 | 47.72 | 0.0000 | 2228.6 | 0 |
| BB-3cm-BA | fx25 | MODE_8PSK | 256 | rician3 | 47.72 | 0.7780 | 494.8 | 0 |
| BB-3cm-BA | fx25 | MODE_8PSK | 256 | rayleigh | 47.72 | 0.9840 | 35.7 | 0 |
| BB-3cm-BA | fx25 | MODE_QPSK | 256 | none | 47.72 | 0.0000 | 1485.8 | 0 |
| BB-3cm-BA | fx25 | MODE_QAM64_6250 | 256 | none | 40.56 | 0.0000 | 23215.0 | 0 |
| BB-3cm-BA | fx25 | MODE_QAM16 | 256 | rician10 | 44.71 | 0.0090 | 5889.5 | 0 |
| BB-3cm-BA | fx25 | MODE_QAM64_6250 | 256 | rician10 | 40.56 | 0.0000 | 23215.0 | 0 |
| BB-3cm-BA | fx25 | MODE_QPSK | 256 | rician10 | 47.72 | 0.0000 | 1485.8 | 0 |
| BB-3cm-BA | fx25 | MODE_QAM16 | 256 | rician3 | 44.71 | 0.5840 | 2472.3 | 0 |
| BB-3cm-BA | fx25 | MODE_QAM16 | 256 | rayleigh | 44.71 | 0.9550 | 267.4 | 0 |
| BB-3cm-BA | fx25 | MODE_QPSK | 256 | rician3 | 47.72 | 0.6140 | 573.5 | 0 |
| BB-3cm-BA | fx25 | MODE_QAM64_6250 | 256 | rician3 | 40.56 | 0.5340 | 10818.2 | 0 |
| BB-3cm-BA | fx25 | MODE_QPSK | 256 | rayleigh | 47.72 | 0.9600 | 59.4 | 0 |
| BB-3cm-BA | fx25 | MODE_QAM64_12500 | 256 | none | 37.55 | 0.0000 | 46430.0 | 0 |
| BB-3cm-BA | fx25 | MODE_QAM64_6250 | 256 | rayleigh | 40.56 | 0.9470 | 1230.4 | 0 |
| BB-3cm-BA | fx25 | MODE_QAM64_12500 | 256 | rician10 | 37.55 | 0.0000 | 46430.0 | 0 |
| BB-3cm-BA | fx25 | MODE_QAM256 | 256 | none | 37.55 | 0.0000 | 61906.6 | 0 |
| BB-3cm-BA | fx25 | MODE_QAM64_12500 | 256 | rician3 | 37.55 | 0.2090 | 36726.1 | 0 |
| BB-3cm-BA | fx25 | MODE_QAM64_12500 | 256 | rayleigh | 37.55 | 0.8820 | 5478.7 | 0 |
| BB-3cm-BA | fx25 | MODE_QAM256 | 256 | rician10 | 37.55 | 0.0740 | 57325.5 | 0 |
| BB-3cm-BA | fx25 | MODE_QAM256 | 256 | rician3 | 37.55 | 0.7400 | 16095.7 | 0 |
| BB-3cm-BA | fx25 | MODE_QAM256 | 256 | rayleigh | 37.55 | 0.9910 | 557.2 | 0 |
| BB-3cm-BA | fx25 | MODE_BPSK | 256 | none | 47.72 | 0.0000 | 742.9 | 0 |
| BB-3cm-BA | fx25 | MODE_BPSK | 256 | rician10 | 47.72 | 0.0000 | 742.9 | 0 |
| BB-3cm-BA | fx25 | MODE_BPSK | 256 | rician3 | 47.72 | 0.4680 | 395.2 | 0 |
| BB-3cm-BA | fx25 | MODE_BPSK | 256 | rayleigh | 47.72 | 0.9280 | 53.5 | 0 |
| BB-3cm-BA | fx25 | MODE_8PSK_12500 | 256 | none | 37.55 | 0.0000 | 23215.0 | 0 |
| BB-3cm-BA | fx25 | MODE_QPSK_12500 | 256 | none | 37.55 | 0.0000 | 15476.7 | 0 |
| BB-3cm-BA | fx25 | MODE_QAM16_12500 | 256 | none | 37.55 | 0.0000 | 30953.3 | 0 |
| BB-3cm-BA | fx25 | MODE_8PSK_12500 | 256 | rician10 | 37.55 | 0.0000 | 23215.0 | 0 |
| BB-3cm-BA | il2p | MODE_2FSK | 64 | none | 47.72 | 0.0000 | 876.6 | 0 |
| BB-3cm-BA | fx25 | MODE_8PSK_12500 | 256 | rayleigh | 37.55 | 0.5660 | 10075.3 | 0 |
| BB-3cm-BA | fx25 | MODE_8PSK_12500 | 256 | rician3 | 37.55 | 0.0590 | 21845.3 | 0 |
| BB-3cm-BA | il2p | MODE_2FSK | 64 | rician10 | 47.72 | 0.0000 | 876.6 | 0 |
| BB-3cm-BA | il2p | MODE_2FSK | 64 | rician3 | 47.72 | 0.0000 | 876.6 | 0 |
| BB-3cm-BA | il2p | MODE_4FSK | 64 | none | 47.72 | 0.0000 | 1753.3 | 0 |
| BB-3cm-BA | il2p | MODE_4FSK | 64 | rician3 | 47.72 | 0.0000 | 1753.3 | 0 |
| BB-3cm-BA | il2p | MODE_2FSK | 64 | rayleigh | 47.72 | 0.0300 | 850.3 | 30 |
| BB-3cm-BA | il2p | MODE_4FSK | 64 | rician10 | 47.72 | 0.0000 | 1753.3 | 0 |
| BB-3cm-BA | il2p | MODE_8FSK | 64 | none | 47.72 | 0.0000 | 2629.9 | 0 |
| BB-3cm-BA | il2p | MODE_16FSK | 64 | none | 47.72 | 0.0000 | 3506.5 | 0 |
| BB-3cm-BA | il2p | MODE_8FSK | 64 | rician10 | 47.72 | 0.0000 | 2629.9 | 0 |
| BB-3cm-BA | il2p | MODE_8FSK | 64 | rayleigh | 47.72 | 0.0170 | 2585.2 | 278 |
| BB-3cm-BA | il2p | MODE_8FSK | 64 | rician3 | 47.72 | 0.0130 | 2595.7 | 13 |
| BB-3cm-BA | il2p | MODE_4FSK | 64 | rayleigh | 47.72 | 0.0820 | 1609.5 | 82 |
| BB-3cm-BA | il2p | MODE_16FSK | 64 | rician10 | 47.72 | 0.0000 | 3506.5 | 0 |
| BB-3cm-BA | il2p | MODE_16FSK | 64 | rician3 | 47.72 | 0.0420 | 3359.3 | 42 |
| BB-3cm-BA | il2p | MODE_16FSK | 64 | rayleigh | 47.72 | 0.3260 | 2363.4 | 500 |
| BB-3cm-BA | fx25 | MODE_QAM16_12500 | 256 | rician10 | 37.55 | 0.0000 | 30953.3 | 0 |
| BB-3cm-BA | fx25 | MODE_QPSK_12500 | 256 | rician3 | 37.55 | 0.0850 | 14161.1 | 0 |
| BB-3cm-BA | fx25 | MODE_QAM16_12500 | 256 | rician3 | 37.55 | 0.0540 | 29281.8 | 0 |
| BB-3cm-BA | fx25 | MODE_QPSK_12500 | 256 | rician10 | 37.55 | 0.0000 | 15476.7 | 0 |
| BB-3cm-BA | fx25 | MODE_QPSK_12500 | 256 | rayleigh | 37.55 | 0.4560 | 8419.3 | 0 |
| BB-3cm-BA | fx25 | MODE_QAM16_12500 | 256 | rayleigh | 37.55 | 0.7010 | 9255.0 | 0 |
| BB-3cm-BA | il2p | MODE_8PSK | 64 | none | 47.72 | 0.0000 | 2338.6 | 0 |
| BB-3cm-BA | il2p | MODE_QPSK | 64 | rician10 | 47.72 | 0.0000 | 1559.0 | 0 |
| BB-3cm-BA | il2p | MODE_QPSK | 64 | none | 47.72 | 0.0000 | 1559.0 | 0 |
| BB-3cm-BA | il2p | MODE_8PSK | 64 | rician10 | 47.72 | 0.0000 | 2338.6 | 0 |
| BB-3cm-BA | il2p | MODE_QPSK | 64 | rician3 | 47.72 | 0.3130 | 1071.1 | 713 |
| BB-3cm-BA | il2p | MODE_8PSK | 64 | rician3 | 47.72 | 0.4210 | 1354.0 | 917 |
| BB-3cm-BA | il2p | MODE_QPSK | 64 | rayleigh | 47.72 | 0.8430 | 244.8 | 976 |
| BB-3cm-BA | il2p | MODE_8PSK | 64 | rayleigh | 47.72 | 0.9380 | 145.0 | 996 |
| BB-3cm-BA | il2p | MODE_QAM16 | 64 | none | 44.71 | 0.0000 | 6236.2 | 0 |
| BB-3cm-BA | il2p | MODE_QAM16 | 64 | rician10 | 44.71 | 0.0000 | 6236.2 | 0 |
| BB-3cm-BA | il2p | MODE_BPSK | 64 | none | 47.72 | 0.0000 | 779.5 | 0 |
| BB-3cm-BA | il2p | MODE_QAM16 | 64 | rician3 | 44.71 | 0.4280 | 3567.1 | 428 |
| BB-3cm-BA | il2p | MODE_QAM64_6250 | 64 | none | 40.56 | 0.0000 | 24360.2 | 0 |
| BB-3cm-BA | il2p | MODE_QAM16 | 64 | rayleigh | 44.71 | 0.9050 | 592.4 | 993 |
| BB-3cm-BA | il2p | MODE_QAM64_6250 | 64 | rician3 | 40.56 | 0.5770 | 10304.3 | 908 |
| BB-3cm-BA | il2p | MODE_QAM64_6250 | 64 | rician10 | 40.56 | 0.0140 | 24019.1 | 14 |
| BB-3cm-BA | il2p | MODE_BPSK | 64 | rician10 | 47.72 | 0.0000 | 779.5 | 0 |
| BB-3cm-BA | il2p | MODE_QAM64_6250 | 64 | rayleigh | 40.56 | 0.9740 | 633.4 | 992 |
| BB-3cm-BA | il2p | MODE_BPSK | 64 | rician3 | 47.72 | 0.1480 | 664.2 | 959 |
| BB-3cm-BA | il2p | MODE_QAM64_12500 | 64 | none | 37.55 | 0.0000 | 48720.3 | 0 |
| BB-3cm-BA | il2p | MODE_QAM64_12500 | 64 | rician10 | 37.55 | 0.0000 | 48720.3 | 0 |
| BB-3cm-BA | il2p | MODE_BPSK | 64 | rayleigh | 47.72 | 0.8490 | 117.7 | 982 |
| BB-3cm-BA | il2p | MODE_QAM256 | 64 | rician10 | 37.55 | 0.0130 | 64115.6 | 13 |
| BB-3cm-BA | il2p | MODE_QAM256 | 64 | none | 37.55 | 0.0000 | 64960.1 | 0 |
| BB-3cm-BA | il2p | MODE_QAM64_12500 | 64 | rician3 | 37.55 | 0.3710 | 30645.1 | 792 |
| BB-3cm-BA | il2p | MODE_QAM256 | 64 | rician3 | 37.55 | 0.6850 | 20462.4 | 685 |
| BB-3cm-BA | il2p | MODE_QAM64_12500 | 64 | rayleigh | 37.55 | 0.8200 | 8769.7 | 970 |
| BB-3cm-BA | il2p | MODE_QAM256 | 64 | rayleigh | 37.55 | 0.9930 | 454.7 | 1000 |
| BB-3cm-BA | fx25 | MODE_BPSK_12500 | 256 | none | 37.55 | 0.0000 | 7738.3 | 0 |
| BB-3cm-BA | il2p | MODE_8PSK_12500 | 64 | rician10 | 37.55 | 0.0000 | 24360.1 | 0 |
| BB-3cm-BA | il2p | MODE_8PSK_12500 | 64 | none | 37.55 | 0.0000 | 24360.1 | 0 |
| BB-3cm-BA | il2p | MODE_8PSK_12500 | 64 | rayleigh | 37.55 | 0.2690 | 17807.2 | 900 |
| BB-3cm-BA | il2p | MODE_8PSK_12500 | 64 | rician3 | 37.55 | 0.0140 | 24019.0 | 14 |
| BB-3cm-BA | il2p | MODE_QPSK_12500 | 64 | none | 37.55 | 0.0000 | 16240.0 | 0 |
| BB-3cm-BA | il2p | MODE_QAM16_12500 | 64 | none | 37.55 | 0.0000 | 32480.1 | 0 |
| BB-3cm-BA | il2p | MODE_QPSK_12500 | 64 | rician10 | 37.55 | 0.0000 | 16240.0 | 0 |
| BB-3cm-BA | il2p | MODE_QPSK_12500 | 64 | rician3 | 37.55 | 0.0160 | 15980.2 | 16 |
| BB-3cm-BA | il2p | MODE_QPSK_12500 | 64 | rayleigh | 37.55 | 0.2510 | 12163.8 | 959 |
| BB-3cm-BA | il2p | MODE_QAM16_12500 | 64 | rician3 | 37.55 | 0.4380 | 18253.8 | 438 |
| BB-3cm-BA | il2p | MODE_BPSK_12500 | 64 | none | 37.55 | 0.0000 | 8120.0 | 0 |
| BB-3cm-BA | il2p | MODE_QAM16_12500 | 64 | rician10 | 37.55 | 0.0000 | 32480.1 | 0 |
| BB-3cm-BA | il2p | MODE_QAM16_12500 | 64 | rayleigh | 37.55 | 0.4060 | 19293.2 | 406 |
| BB-3cm-BA | il2p | MODE_BPSK_12500 | 64 | rayleigh | 37.55 | 0.2290 | 6260.5 | 942 |
| BB-3cm-BA | il2p | MODE_BPSK_12500 | 64 | rician3 | 37.55 | 0.0830 | 7446.1 | 83 |
| BB-3cm-BA | il2p | MODE_BPSK_12500 | 64 | rician10 | 37.55 | 0.0000 | 8120.0 | 0 |
| BB-3cm-BA | fx25 | MODE_BPSK_12500 | 256 | rayleigh | 37.55 | 0.4250 | 4449.5 | 0 |
| BB-3cm-BA | il2p | MODE_4FSK | 256 | none | 47.72 | 0.0000 | 2136.2 | 0 |
| BB-3cm-BA | fx25 | MODE_BPSK_12500 | 256 | rician10 | 37.55 | 0.0000 | 7738.3 | 0 |
| BB-3cm-BA | fx25 | MODE_BPSK_12500 | 256 | rician3 | 37.55 | 0.0550 | 7312.7 | 0 |
| BB-3cm-BA | il2p | MODE_16FSK | 256 | none | 47.72 | 0.0000 | 4272.5 | 0 |
| BB-3cm-BA | il2p | MODE_8FSK | 256 | none | 47.72 | 0.0000 | 3204.4 | 0 |
| BB-3cm-BA | il2p | MODE_8FSK | 256 | rician10 | 47.72 | 0.0000 | 3204.4 | 0 |
| BB-3cm-BA | il2p | MODE_8FSK | 256 | rayleigh | 47.72 | 0.0250 | 3124.3 | 25 |
| BB-3cm-BA | il2p | MODE_8FSK | 256 | rician3 | 47.72 | 0.0010 | 3201.2 | 1 |
| BB-3cm-BA | il2p | MODE_16FSK | 256 | rician10 | 47.72 | 0.0000 | 4272.5 | 0 |
| BB-3cm-BA | il2p | MODE_16FSK | 256 | rician3 | 47.72 | 0.0570 | 4029.0 | 57 |
| BB-3cm-BA | il2p | MODE_16FSK | 256 | rayleigh | 47.72 | 0.3780 | 2657.5 | 378 |
| BB-3cm-BA | il2p | MODE_4FSK | 256 | rician10 | 47.72 | 0.0000 | 2136.2 | 0 |
| BB-3cm-BA | il2p | MODE_4FSK | 256 | rayleigh | 47.72 | 0.0140 | 2106.3 | 14 |
| BB-3cm-BA | il2p | MODE_2FSK | 256 | none | 47.72 | 0.0000 | 1068.1 | 0 |
| BB-3cm-BA | il2p | MODE_4FSK | 256 | rician3 | 47.72 | 0.0060 | 2123.4 | 731 |
| BB-3cm-BA | il2p | MODE_2FSK | 256 | rician3 | 47.72 | 0.0000 | 1068.1 | 0 |
| BB-3cm-BA | il2p | MODE_2FSK | 256 | rician10 | 47.72 | 0.0000 | 1068.1 | 0 |
| BB-3cm-BA | il2p | MODE_2FSK | 256 | rayleigh | 47.72 | 0.0020 | 1066.0 | 2 |
| BB-3cm-BA | il2p | MODE_QAM16 | 256 | none | 44.71 | 0.0000 | 7596.3 | 0 |
| BB-3cm-BA | il2p | MODE_8PSK | 256 | none | 47.72 | 0.0000 | 2848.6 | 0 |
| BB-3cm-BA | il2p | MODE_8PSK | 256 | rician10 | 47.72 | 0.0120 | 2814.4 | 12 |
| BB-3cm-BA | il2p | MODE_8PSK | 256 | rician3 | 47.72 | 0.5330 | 1330.3 | 878 |
| BB-3cm-BA | il2p | MODE_QPSK | 256 | none | 47.72 | 0.0000 | 1899.1 | 0 |
| BB-3cm-BA | il2p | MODE_8PSK | 256 | rayleigh | 47.72 | 0.9890 | 31.3 | 989 |
| BB-3cm-BA | il2p | MODE_QAM64_6250 | 256 | none | 40.56 | 0.0000 | 29673.2 | 0 |
| BB-3cm-BA | il2p | MODE_QAM64_6250 | 256 | rician10 | 40.56 | 0.0000 | 29673.2 | 0 |
| BB-3cm-BA | il2p | MODE_QAM16 | 256 | rician10 | 44.71 | 0.0040 | 7566.0 | 4 |
| BB-3cm-BA | il2p | MODE_QPSK | 256 | rician10 | 47.72 | 0.0000 | 1899.1 | 0 |
| BB-3cm-BA | il2p | MODE_QPSK | 256 | rayleigh | 47.72 | 1.0000 | 0.0 | 1000 |
| BB-3cm-BA | il2p | MODE_QAM16 | 256 | rician3 | 44.71 | 0.4760 | 3980.5 | 476 |
| BB-3cm-BA | il2p | MODE_QPSK | 256 | rician3 | 47.72 | 0.3850 | 1167.9 | 385 |
| BB-3cm-BA | il2p | MODE_QAM16 | 256 | rayleigh | 44.71 | 0.9650 | 265.9 | 991 |
| BB-3cm-BA | il2p | MODE_QAM64_6250 | 256 | rician3 | 40.56 | 0.4700 | 15726.8 | 989 |
| BB-3cm-BA | il2p | MODE_QAM64_12500 | 256 | none | 37.55 | 0.0000 | 59346.5 | 0 |
| BB-3cm-BA | il2p | MODE_QAM64_6250 | 256 | rayleigh | 40.56 | 0.9530 | 1394.6 | 992 |
| BB-3cm-BA | il2p | MODE_QAM64_12500 | 256 | rician3 | 37.55 | 0.1360 | 51275.4 | 251 |
| BB-3cm-BA | il2p | MODE_QAM64_12500 | 256 | rician10 | 37.55 | 0.0040 | 59109.1 | 4 |
| BB-3cm-BA | il2p | MODE_QAM256 | 256 | none | 37.55 | 0.0000 | 79128.6 | 0 |
| BB-3cm-BA | il2p | MODE_QAM64_12500 | 256 | rayleigh | 37.55 | 0.8480 | 9020.7 | 981 |
| BB-3cm-BA | il2p | MODE_QAM256 | 256 | rician10 | 37.55 | 0.1090 | 70503.6 | 109 |
| BB-3cm-BA | il2p | MODE_QAM256 | 256 | rician3 | 37.55 | 0.7600 | 18990.9 | 969 |
| BB-3cm-BA | il2p | MODE_QAM256 | 256 | rayleigh | 37.55 | 0.9960 | 316.5 | 996 |
| BB-3cm-BA | il2p | MODE_BPSK | 256 | none | 47.72 | 0.0000 | 949.5 | 0 |
| BB-3cm-BA | il2p | MODE_BPSK | 256 | rician10 | 47.72 | 0.0000 | 949.5 | 0 |
| BB-3cm-BA | il2p | MODE_BPSK | 256 | rician3 | 47.72 | 0.3000 | 664.7 | 300 |
| BB-3cm-BA | il2p | MODE_BPSK | 256 | rayleigh | 47.72 | 0.9300 | 66.5 | 973 |
| BB-3cm-BA | il2p | MODE_8PSK_12500 | 256 | none | 37.55 | 0.0000 | 29673.2 | 0 |
| BB-3cm-BA | il2p | MODE_QAM16_12500 | 256 | none | 37.55 | 0.0000 | 39564.3 | 0 |
| BB-3cm-BA | il2p | MODE_QPSK_12500 | 256 | none | 37.55 | 0.0000 | 19782.1 | 0 |
| BB-3cm-BA | il2p | MODE_8PSK_12500 | 256 | rician10 | 37.55 | 0.0000 | 29673.2 | 0 |
| BB-3cm-BA | il2p | MODE_8PSK_12500 | 256 | rician3 | 37.55 | 0.0580 | 27952.2 | 967 |
| BB-3cm-BA | il2p | MODE_8PSK_12500 | 256 | rayleigh | 37.55 | 0.4050 | 17655.6 | 405 |
| BB-3cm-BA | il2p | MODE_QPSK_12500 | 256 | rician10 | 37.55 | 0.0000 | 19782.1 | 0 |
| BB-3cm-BA | il2p | MODE_QAM16_12500 | 256 | rician3 | 37.55 | 0.0530 | 37467.4 | 53 |
| BB-3cm-BA | il2p | MODE_QAM16_12500 | 256 | rician10 | 37.55 | 0.0000 | 39564.3 | 0 |
| BB-3cm-BA | il2p | MODE_QPSK_12500 | 256 | rician3 | 37.55 | 0.0170 | 19445.9 | 17 |
| BB-3cm-BA | il2p | MODE_QAM16_12500 | 256 | rayleigh | 37.55 | 0.5360 | 18357.8 | 876 |
| BB-3cm-BA | il2p | MODE_QPSK_12500 | 256 | rayleigh | 37.55 | 0.2890 | 14065.1 | 289 |
| BB-3cm-BA | il2p | MODE_BPSK_12500 | 256 | none | 37.55 | 0.0000 | 9891.1 | 0 |
| BB-3cm-BA | il2p | MODE_BPSK_12500 | 256 | rician3 | 37.55 | 0.0240 | 9653.7 | 24 |
| BB-3cm-BA | il2p | MODE_BPSK_12500 | 256 | rician10 | 37.55 | 0.0000 | 9891.1 | 0 |
| BB-3cm-BA | il2p | MODE_BPSK_12500 | 256 | rayleigh | 37.55 | 0.2920 | 7002.9 | 958 |

## Adaptation

- HHSTA-2m-4km: ends agree=True, step up then down=False, mode changes=4, steady SNR cycling=0, dropped negotiation=False, corrupted negotiation=False, fade=none, rain event=False
  Result: FAIL
- HHSTA-2m-4km: ends agree=True, step up then down=False, mode changes=0, steady SNR cycling=0, dropped negotiation=True, corrupted negotiation=False, fade=none, rain event=False
  Result: FAIL
- HHSTA-2m-4km: ends agree=True, step up then down=True, mode changes=7, steady SNR cycling=0, dropped negotiation=False, corrupted negotiation=True, fade=none, rain event=False
  Result: PASS
- HHSTA-2m-4km: ends agree=True, step up then down=False, mode changes=4, steady SNR cycling=0, dropped negotiation=False, corrupted negotiation=False, fade=rician3, rain event=False
  Result: FAIL
- HHSTA-70cm-4km: ends agree=True, step up then down=False, mode changes=5, steady SNR cycling=0, dropped negotiation=False, corrupted negotiation=False, fade=none, rain event=False
  Result: FAIL
- HHSTA-70cm-4km: ends agree=True, step up then down=False, mode changes=0, steady SNR cycling=0, dropped negotiation=True, corrupted negotiation=False, fade=none, rain event=False
  Result: FAIL
- HHSTA-70cm-4km: ends agree=True, step up then down=False, mode changes=5, steady SNR cycling=0, dropped negotiation=False, corrupted negotiation=True, fade=none, rain event=False
  Result: FAIL
- HHSTA-70cm-4km: ends agree=True, step up then down=False, mode changes=5, steady SNR cycling=0, dropped negotiation=False, corrupted negotiation=False, fade=rician3, rain event=False
  Result: FAIL
- HHSTA-2m-12km: ends agree=True, step up then down=True, mode changes=7, steady SNR cycling=0, dropped negotiation=False, corrupted negotiation=False, fade=none, rain event=False
  Result: PASS
- HHSTA-2m-12km: ends agree=True, step up then down=False, mode changes=0, steady SNR cycling=0, dropped negotiation=True, corrupted negotiation=False, fade=none, rain event=False
  Result: FAIL
- HHSTA-2m-12km: ends agree=True, step up then down=True, mode changes=7, steady SNR cycling=0, dropped negotiation=False, corrupted negotiation=True, fade=none, rain event=False
  Result: PASS
- HHSTA-2m-12km: ends agree=True, step up then down=False, mode changes=4, steady SNR cycling=0, dropped negotiation=False, corrupted negotiation=False, fade=rician3, rain event=False
  Result: FAIL
- HHSTA-70cm-12km: ends agree=True, step up then down=False, mode changes=5, steady SNR cycling=0, dropped negotiation=False, corrupted negotiation=False, fade=none, rain event=False
  Result: FAIL
- HHSTA-70cm-12km: ends agree=True, step up then down=False, mode changes=0, steady SNR cycling=0, dropped negotiation=True, corrupted negotiation=False, fade=none, rain event=False
  Result: FAIL
- HHSTA-70cm-12km: ends agree=True, step up then down=False, mode changes=5, steady SNR cycling=0, dropped negotiation=False, corrupted negotiation=True, fade=none, rain event=False
  Result: FAIL
- HHSTA-70cm-12km: ends agree=True, step up then down=False, mode changes=5, steady SNR cycling=0, dropped negotiation=False, corrupted negotiation=False, fade=rician3, rain event=False
  Result: FAIL
- BB-2m: ends agree=True, step up then down=True, mode changes=7, steady SNR cycling=0, dropped negotiation=False, corrupted negotiation=False, fade=none, rain event=False
  Result: PASS
- BB-2m: ends agree=True, step up then down=False, mode changes=0, steady SNR cycling=0, dropped negotiation=True, corrupted negotiation=False, fade=none, rain event=False
  Result: FAIL
- BB-2m: ends agree=True, step up then down=True, mode changes=7, steady SNR cycling=0, dropped negotiation=False, corrupted negotiation=True, fade=none, rain event=False
  Result: PASS
- BB-2m: ends agree=True, step up then down=False, mode changes=4, steady SNR cycling=0, dropped negotiation=False, corrupted negotiation=False, fade=rician3, rain event=False
  Result: FAIL
- BB-70cm: ends agree=True, step up then down=False, mode changes=5, steady SNR cycling=0, dropped negotiation=False, corrupted negotiation=False, fade=none, rain event=False
  Result: FAIL
- BB-70cm: ends agree=True, step up then down=False, mode changes=0, steady SNR cycling=0, dropped negotiation=True, corrupted negotiation=False, fade=none, rain event=False
  Result: FAIL
- BB-70cm: ends agree=True, step up then down=False, mode changes=5, steady SNR cycling=0, dropped negotiation=False, corrupted negotiation=True, fade=none, rain event=False
  Result: FAIL
- BB-70cm: ends agree=True, step up then down=False, mode changes=5, steady SNR cycling=0, dropped negotiation=False, corrupted negotiation=False, fade=rician3, rain event=False
  Result: FAIL
- BB-3cm-AB: ends agree=True, step up then down=False, mode changes=5, steady SNR cycling=0, dropped negotiation=False, corrupted negotiation=False, fade=none, rain event=False
  Result: FAIL
- BB-3cm-AB: ends agree=True, step up then down=False, mode changes=0, steady SNR cycling=0, dropped negotiation=True, corrupted negotiation=False, fade=none, rain event=False
  Result: FAIL
- BB-3cm-AB: ends agree=True, step up then down=False, mode changes=5, steady SNR cycling=0, dropped negotiation=False, corrupted negotiation=True, fade=none, rain event=False
  Result: FAIL
- BB-3cm-AB: ends agree=True, step up then down=False, mode changes=5, steady SNR cycling=0, dropped negotiation=False, corrupted negotiation=False, fade=none, rain event=True
  Result: FAIL
- BB-3cm-BA: ends agree=True, step up then down=False, mode changes=5, steady SNR cycling=0, dropped negotiation=False, corrupted negotiation=False, fade=none, rain event=False
  Result: FAIL
- BB-3cm-BA: ends agree=True, step up then down=False, mode changes=0, steady SNR cycling=0, dropped negotiation=True, corrupted negotiation=False, fade=none, rain event=False
  Result: FAIL
- BB-3cm-BA: ends agree=True, step up then down=False, mode changes=5, steady SNR cycling=0, dropped negotiation=False, corrupted negotiation=True, fade=none, rain event=False
  Result: FAIL
- BB-3cm-BA: ends agree=True, step up then down=False, mode changes=5, steady SNR cycling=0, dropped negotiation=False, corrupted negotiation=False, fade=none, rain event=True
  Result: FAIL

## Not run

- P.1853 rain-fade time series was not implemented; the 3 cm rain event used stepped rain rates 0, 5, 20, 50 and 0 mm/h.

## Plots

- plots/fer_vs_snr.png
- plots/adapt_snr_mode_goodput.png

