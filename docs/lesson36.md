# Lesson 36 --- Error-correcting codes: a convolutional code and the Viterbi decoder (simulation)


<!-- lesson-meta:begin -->
<div class="lesson-meta">
  <div class="meta-item"><span class="meta-label">Status</span><span class="meta-value"><span class="badge badge-status-draft">draft</span></span></div>
  <div class="meta-item"><span class="meta-label">Difficulty</span><span class="meta-value"><span class="badge badge-difficulty-advanced">advanced</span></span></div>
  <div class="meta-item"><span class="meta-label">Hardware</span><span class="meta-value"><span class="meta-muted">none / simulation</span></span></div>
  <div class="meta-item"><span class="meta-label">Prereqs</span><span class="meta-value"><a href="lesson13.md">lesson13</a></span></div>
  <div class="meta-item"><span class="meta-label">Tested GR</span><span class="meta-value">3.10</span></div>
  <div class="meta-item"><span class="meta-label">Time</span><span class="meta-value">75 min</span></div>
  <div class="meta-item"><span class="meta-label">Video</span><span class="meta-value"><span class="meta-muted">No video</span></span></div>
</div>
<div class="lesson-topics"><strong>Topics:</strong> <span class="badge badge-topic">fec</span> <span class="badge badge-topic">convolutional-code</span> <span class="badge badge-topic">viterbi</span> <span class="badge badge-topic">ber</span> <span class="badge badge-topic">simulation</span></div>
<!-- lesson-meta:end -->

> **No video for this lesson.** Lessons 24--38 were drafted in October 2026 with the help of an AI assistant (Claude) in the spirit of the lessons above, and tested on the same RTL-SDR / PlutoSDR / B210 setup. They are less polished than the video lessons; corrections and pull requests are welcome.

Every link in these lessons sent raw bits. Real links add **redundancy** so the receiver can correct errors: the sender transmits more bits than the data contains, chosen so that only certain patterns are valid, and the receiver picks the valid pattern nearest to what it received.

The flowgraph compares two branches at the **same energy per data bit**:

- **Uncoded**: bits → ±1 → noise → hard decision. The bit error rate of BPSK is $$Q(\sqrt{2E_b/N_0})$$: 2.3 % at $$E_b/N_0 = 3$$ dB.
- **Coded**: the **FEC Extended Encoder** with a rate-1/2, constraint-length-7 **convolutional code** (the "K = 7" code of Voyager, Wi-Fi and LTE: every input bit produces two output bits that depend on it and the six before it). Twice as many symbols are sent, so each gets half the energy (the $$1/\sqrt{2}$$ scaling). The **FEC Extended Decoder** runs the **Viterbi algorithm**: it finds, among all possible bit sequences, the one whose encoding is closest to what was received. It takes the noisy values themselves ("soft decisions"), not sliced bits: a received 0.1 counts less than a 0.9.

The **BER** blocks compare each branch with the original bits and show $$\log_{10}$$ of the error rate. With `noise_voltage` = 0.5 ($$E_b/N_0$$ = 3 dB) the code turns 2.3 % errors into 0.04 %, about 4 dB of **coding gain**. DVB-S2 (Lesson 38) and 5G use LDPC codes that get within a fraction of a dB of the Shannon limit.

## Things to try

- Sweep the noise: at very high noise the coded branch is *worse* than uncoded (the decoder is fooled); at low noise it is spectacularly better. Where do the curves cross?
- Change the decoder to take hard decisions (add a Binary Slicer before it and a Char to Float after): about 2 dB is lost.
- Rate 1/2 with a 7-bit memory is small; LTE uses a turbo code with 2 blocks, DVB-S2 LDPC codes 64800 bits long.

<!-- flowgraphs:begin -->
## Flowgraphs

[`lesson36_Error_Correction.grc`](https://github.com/esmaeelE/learnSDR/blob/main/flowgraphs/lesson36_Error_Correction.grc)

[![lesson36_Error_Correction flowgraph](figs/flow/lesson36_Error_Correction.png)](figs/flow/lesson36_Error_Correction.png)

Running at Eb/N0 = 3 dB: uncoded BPSK 2.3 % bit errors, the rate-1/2 code with Viterbi decoding 0.04 %:

[![lesson36_Error_Correction running](figs/run/lesson36_Error_Correction.png)](figs/run/lesson36_Error_Correction.png)

<!-- flowgraphs:end -->

All GNURadio flowgraphs are at [https://github.com/esmaeelE/learnSDR](https://github.com/esmaeelE/learnSDR)

<!-- lesson-nav:begin -->
<nav class="lesson-nav" aria-label="Lesson navigation">
  <a class="lesson-nav-prev" href="lesson35.md">← Lesson 35 --- Correlation: slide, multiply, sum (simulation)</a>
  <a class="lesson-nav-next" href="lesson37.md">Lesson 37 --- What is that signal? Symbol rate and carrier from nonlinearities (simulation) →</a>
</nav>
<!-- lesson-nav:end -->
