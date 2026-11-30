# Project Dashboard

Generated from `metadata/lessons.yml` by `python3 tools/lesson_metadata.py generate-dashboard`.

## Coverage

- **Lessons:** 40 (25 core, 15 extra)
- **Status:** draft 15, stable 25
- **Difficulty:** advanced 6, beginner 8, intermediate 26
- **Hardware tags:** b210 1, pluto 14, rtl-sdr 15, simulation/none 21
- **Check summary:** 0 errors, 0 warnings, 0 info

## Tracks

| Track | Lessons | Stable | Draft | Video |
|---|---:|---:|---:|---:|
| Core (1-23) | 25 | 25 | 0 | 25 |
| Extra (24-38) | 15 | 0 | 15 | 0 |

## Draft Lessons

| Lesson | Difficulty | Hardware | Video |
|---|---|---|---|
| [Lesson 24 --- Frequency-Shift Keying (FSK)](lesson24.md) | intermediate | rtl-sdr, pluto | — |
| [Lesson 25 --- MSK and GMSK: FSK done efficiently](lesson25.md) | intermediate | rtl-sdr, pluto | — |
| [Lesson 26 --- More bits per symbol: 8PSK and 16-QAM](lesson26.md) | intermediate | rtl-sdr, pluto | — |
| [Lesson 27 --- Noise, SNR and what the constellation tells you (simulation)](lesson27.md) | intermediate | simulation/none | — |
| [Lesson 28 --- Multipath and a simple adaptive equalizer (simulation)](lesson28.md) | intermediate | simulation/none | — |
| [Lesson 29 --- Finding packets and the phase ambiguity with a known preamble (simulation)](lesson29.md) | intermediate | simulation/none | — |
| [Lesson 30 --- OFDM: many slow carriers instead of one fast one (simulation)](lesson30.md) | advanced | rtl-sdr, pluto | — |
| [Lesson 31 --- Chirps and FMCW radar (simulation)](lesson31.md) | advanced | simulation/none | — |
| [Lesson 32 --- What a receiver sees when nothing is there: noise](lesson32.md) | intermediate | pluto | — |
| [Lesson 33 --- Two antennas, one clock: phase difference and direction](lesson33.md) | advanced | b210 | — |
| [Lesson 34 --- Filters: low-pass, high-pass, band-pass, transition width and decimation (simulation)](lesson34.md) | intermediate | simulation/none | — |
| [Lesson 35 --- Correlation: slide, multiply, sum (simulation)](lesson35.md) | intermediate | simulation/none | — |
| [Lesson 36 --- Error-correcting codes: a convolutional code and the Viterbi decoder (simulation)](lesson36.md) | advanced | simulation/none | — |
| [Lesson 37 --- What is that signal? Symbol rate and carrier from nonlinearities (simulation)](lesson37.md) | advanced | simulation/none | — |
| [Lesson 38 --- A real standard: DVB-S2, the satellite-TV waveform, from Pluto to RTL-SDR](lesson38.md) | advanced | rtl-sdr, pluto | — |

## Quality Report

Issues reported by `check` (severity-based).

### Errors (0)

No errors.

### Warnings (0)

No warnings.

### Infos (0)

No infos.

## Missing Screenshot Coverage

No missing screenshots reported by current policy.

## Notes

- This page is generated; edit `metadata/lessons.yml` or tooling, not this file manually.
- GRC smoke validation is static (YAML structure, keys, block names, connections). Runtime `grcc` validation is not run in CI.
