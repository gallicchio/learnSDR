# Lesson 35 --- Correlation: slide, multiply, sum (simulation)


<!-- lesson-meta:begin -->
<div class="lesson-meta">
  <div class="meta-item"><span class="meta-label">Status</span><span class="meta-value"><span class="badge badge-status-draft">draft</span></span></div>
  <div class="meta-item"><span class="meta-label">Difficulty</span><span class="meta-value"><span class="badge badge-difficulty-intermediate">intermediate</span></span></div>
  <div class="meta-item"><span class="meta-label">Hardware</span><span class="meta-value"><span class="meta-muted">none / simulation</span></span></div>
  <div class="meta-item"><span class="meta-label">Prereqs</span><span class="meta-value"><a href="lesson07.md">lesson07</a></span></div>
  <div class="meta-item"><span class="meta-label">Tested GR</span><span class="meta-value">3.10</span></div>
  <div class="meta-item"><span class="meta-label">Time</span><span class="meta-value">45 min</span></div>
  <div class="meta-item"><span class="meta-label">Video</span><span class="meta-value"><span class="meta-muted">No video</span></span></div>
</div>
<div class="lesson-topics"><strong>Topics:</strong> <span class="badge badge-topic">correlation</span> <span class="badge badge-topic">matched-filter</span> <span class="badge badge-topic">barker-code</span> <span class="badge badge-topic">detection</span> <span class="badge badge-topic">simulation</span></div>
<!-- lesson-meta:end -->

> **No video for this lesson.** Lessons 24--38 were drafted in October 2026 with the help of an AI assistant (Claude) in the spirit of the lessons above, and tested on the same RTL-SDR / PlutoSDR / B210 setup. They are less polished than the video lessons; corrections and pull requests are welcome.

Correlation is the tool under Lessons 22 (GPS codes), 23 (finding satellites 20 dB below the noise), and 29 (finding packets). It answers "where in this stream does something that looks like *my code* occur?" by sliding the code along the stream, multiplying point by point and summing. An **FIR filter whose taps are the time-reversed code** does exactly that at every sample; Lesson 22 did the same with FFTs, which is faster for long codes.

The flowgraph sends a 13-chip code with gaps, adds noise, and correlates. Three codes to compare with the `which` slider:

- **Barker-13**: peak 13 and sidelobes of ±1 everywhere else --- the best any 13-chip binary sequence can do. That is why radars and Wi-Fi's preamble use it.
- **13 ones**: the peak is a triangle 25 samples wide; you cannot tell *where* the code starts to better than several chips.
- **a random 13-chip sequence**: in between.

The second plot sends pure noise through the correlator: no peaks, just noise with RMS $$\sqrt{13}$$ times the input. Noise does not look like the code. The peak grows like $$N$$ and the noise like $$\sqrt{N}$$, so a longer code buys $$\sqrt{N}$$ in signal-to-noise ratio: GPS's 1023 chips give 30 dB.

## Things to try

- Raise `noise` to 2: the code is invisible in the input but still obvious at the correlator output.
- Replace the code by `barker + barker` (26 chips): twice the peak, and what happens to the sidelobes?

<!-- flowgraphs:begin -->
## Flowgraphs

[`lesson35_Correlation.grc`](https://github.com/esmaeelE/learnSDR/blob/main/flowgraphs/lesson35_Correlation.grc)

[![lesson35_Correlation flowgraph](figs/flow/lesson35_Correlation.png)](figs/flow/lesson35_Correlation.png)

Running with the Barker code: a peak of 13 at every code, +/-1 sidelobes; pure noise gives no peaks:

[![lesson35_Correlation running](figs/run/lesson35_Correlation.png)](figs/run/lesson35_Correlation.png)

<!-- flowgraphs:end -->

All GNURadio flowgraphs are at [https://github.com/esmaeelE/learnSDR](https://github.com/esmaeelE/learnSDR)

<!-- lesson-nav:begin -->
<nav class="lesson-nav" aria-label="Lesson navigation">
  <a class="lesson-nav-prev" href="lesson34.md">← Lesson 34 --- Filters: low-pass, high-pass, band-pass, transition width and decimation (simulation)</a>
  <a class="lesson-nav-next" href="lesson36.md">Lesson 36 --- Error-correcting codes: a convolutional code and the Viterbi decoder (simulation) →</a>
</nav>
<!-- lesson-nav:end -->
