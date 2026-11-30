# Lesson 37 --- What is that signal? Symbol rate and carrier from nonlinearities (simulation)


<!-- lesson-meta:begin -->
<div class="lesson-meta">
  <div class="meta-item"><span class="meta-label">Status</span><span class="meta-value"><span class="badge badge-status-draft">draft</span></span></div>
  <div class="meta-item"><span class="meta-label">Difficulty</span><span class="meta-value"><span class="badge badge-difficulty-advanced">advanced</span></span></div>
  <div class="meta-item"><span class="meta-label">Hardware</span><span class="meta-value"><span class="meta-muted">none / simulation</span></span></div>
  <div class="meta-item"><span class="meta-label">Prereqs</span><span class="meta-value"><a href="lesson07.md">lesson07</a></span></div>
  <div class="meta-item"><span class="meta-label">Tested GR</span><span class="meta-value">3.10</span></div>
  <div class="meta-item"><span class="meta-label">Time</span><span class="meta-value">60 min</span></div>
  <div class="meta-item"><span class="meta-label">Video</span><span class="meta-value"><span class="meta-muted">No video</span></span></div>
</div>
<div class="lesson-topics"><strong>Topics:</strong> <span class="badge badge-topic">signal-identification</span> <span class="badge badge-topic">symbol-rate</span> <span class="badge badge-topic">cyclostationary</span> <span class="badge badge-topic">spectrum</span> <span class="badge badge-topic">simulation</span></div>
<!-- lesson-meta:end -->

> **No video for this lesson.** Lessons 24--38 were drafted in October 2026 with the help of an AI assistant (Claude) in the spirit of the lessons above, and tested on the same RTL-SDR / PlutoSDR / B210 setup. They are less polished than the video lessons; corrections and pull requests are welcome.

Suppose you find an unknown digital signal (Lesson 1e). Its spectrum tells you its bandwidth and roughly its center, but not the symbol rate, not the exact carrier, and not the modulation. Squaring and other nonlinearities do, because they turn hidden periodicities into spectral lines:

1. **|x|²** (the envelope power): root-raised-cosine pulses make the envelope breathe once per symbol, so the spectrum of |x|² has a sharp line at exactly the **symbol rate**, whatever the modulation and carrier. Timing recovery (Lesson 18) is built on this.
2. **x²**: for BPSK the ±1 modulation disappears and a line appears at **twice the carrier offset**. For QPSK nothing happens yet.
3. **x⁴**: QPSK's four phases times four coincide, so a line appears at **four times the carrier offset**. This is what the Costas loop (Lesson 19) exploits, and why it has a four-fold ambiguity (Lesson 20). 8PSK needs x⁸.

So: a line in x² but not in |x|² means a carrier, a line in x⁴ only means QPSK, lines only in |x|² means something with constant envelope (FSK, GMSK; Lesson 25).

## Things to try

- Switch the constellation to BPSK and to 8PSK and see which plot gets the line.
- Lower `alpha` toward 0: the symbol-rate line in |x|² weakens (a brick-wall pulse has no envelope ripple). Raise the noise: which line survives longest?
- Lesson 16's over-the-air BPSK through these three plots: replace the Constellation Modulator by the RTL-SDR Source.

<!-- flowgraphs:begin -->
## Flowgraphs

[`lesson37_Signal_Identification.grc`](https://github.com/esmaeelE/learnSDR/blob/main/flowgraphs/lesson37_Signal_Identification.grc)

[![lesson37_Signal_Identification flowgraph](figs/flow/lesson37_Signal_Identification.png)](figs/flow/lesson37_Signal_Identification.png)

Running with QPSK, 100 kBd, 20 kHz carrier offset: the symbol-rate line in |x|^2 and the 4 x offset line in x^4:

[![lesson37_Signal_Identification running](figs/run/lesson37_Signal_Identification.png)](figs/run/lesson37_Signal_Identification.png)

<!-- flowgraphs:end -->

All GNURadio flowgraphs are at [https://github.com/esmaeelE/learnSDR](https://github.com/esmaeelE/learnSDR)

<!-- lesson-nav:begin -->
<nav class="lesson-nav" aria-label="Lesson navigation">
  <a class="lesson-nav-prev" href="lesson36.md">← Lesson 36 --- Error-correcting codes: a convolutional code and the Viterbi decoder (simulation)</a>
  <a class="lesson-nav-next" href="lesson38.md">Lesson 38 --- A real standard: DVB-S2, the satellite-TV waveform, from Pluto to RTL-SDR →</a>
</nav>
<!-- lesson-nav:end -->
