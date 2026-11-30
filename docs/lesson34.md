# Lesson 34 --- Filters: low-pass, high-pass, band-pass, transition width and decimation (simulation)


<!-- lesson-meta:begin -->
<div class="lesson-meta">
  <div class="meta-item"><span class="meta-label">Status</span><span class="meta-value"><span class="badge badge-status-draft">draft</span></span></div>
  <div class="meta-item"><span class="meta-label">Difficulty</span><span class="meta-value"><span class="badge badge-difficulty-intermediate">intermediate</span></span></div>
  <div class="meta-item"><span class="meta-label">Hardware</span><span class="meta-value"><span class="meta-muted">none / simulation</span></span></div>
  <div class="meta-item"><span class="meta-label">Prereqs</span><span class="meta-value"><a href="lesson07.md">lesson07</a></span></div>
  <div class="meta-item"><span class="meta-label">Tested GR</span><span class="meta-value">3.10</span></div>
  <div class="meta-item"><span class="meta-label">Time</span><span class="meta-value">60 min</span></div>
  <div class="meta-item"><span class="meta-label">Video</span><span class="meta-value"><span class="meta-muted">No video</span></span></div>
</div>
<div class="lesson-topics"><strong>Topics:</strong> <span class="badge badge-topic">filters</span> <span class="badge badge-topic">fir</span> <span class="badge badge-topic">iir</span> <span class="badge badge-topic">decimation</span> <span class="badge badge-topic">transition-width</span> <span class="badge badge-topic">simulation</span></div>
<!-- lesson-meta:end -->

> **No video for this lesson.** Lessons 24--38 were drafted in October 2026 with the help of an AI assistant (Claude) in the spirit of the lessons above, and tested on the same RTL-SDR / PlutoSDR / B210 setup. They are less polished than the video lessons; corrections and pull requests are welcome.

Every lesson has used a **Low Pass Filter** block; this one looks at what the filter parameters mean. White noise (equal power at every frequency) goes in, so the output spectrum *is* the filter's frequency response.

- **Cutoff** is where the filter starts to roll off; **transition width** is how far it takes to get from passing to blocking. A sharper transition needs a longer filter: the number of taps is roughly $$4 f_s/\Delta f$$ (with the Hamming window), and every output sample costs one multiplication per tap. Halve the transition width and watch the tap count double; set it to 2 kHz and watch the CPU meter.
- A **high-pass** filter is the same thing upside down. A **band-pass** filter with *real* taps keeps both $$+f$$ and $$-f$$; with *complex* taps (used here) it can keep positive frequencies only --- the difference between a real and a complex signal again (Lesson 3b).
- **Decimation**: after a low-pass filter you can throw samples away. The cutoff must be below the *new* Nyquist frequency ($$f_s/2D$$), otherwise what is above it folds back in (Lesson 6). The decimating filter only computes the outputs it keeps, so a decimate-by-10 filter costs a tenth of the CPU. This is why Lesson 1 filters *then* decimates before the FM demodulator.
- The **Rational Resampler** changes the rate by 3/2: insert zeros, low-pass, keep one in two, done as a single polyphase filter (the same trick as Lesson 18's filter bank).

## Things to try

- Set the transition width to 2 kHz and the FFT size large: how many taps, and how does the filter edge look?
- Rectangular vs. Blackman window at the same width: compare the stop-band ripple.
- Raise the decimating filter's cutoff above 50 kHz and watch the aliasing.

<!-- flowgraphs:begin -->
## Flowgraphs

[`lesson34_Filters.grc`](https://github.com/esmaeelE/learnSDR/blob/main/flowgraphs/lesson34_Filters.grc)

[![lesson34_Filters flowgraph](figs/flow/lesson34_Filters.png)](figs/flow/lesson34_Filters.png)

Running: low-, high- and band-pass responses measured with white noise, the decimated and the resampled spectra:

[![lesson34_Filters running](figs/run/lesson34_Filters.png)](figs/run/lesson34_Filters.png)

<!-- flowgraphs:end -->

All GNURadio flowgraphs are at [https://github.com/esmaeelE/learnSDR](https://github.com/esmaeelE/learnSDR)

<!-- lesson-nav:begin -->
<nav class="lesson-nav" aria-label="Lesson navigation">
  <a class="lesson-nav-prev" href="lesson33.md">← Lesson 33 --- Two antennas, one clock: phase difference and direction</a>
  <a class="lesson-nav-next" href="lesson35.md">Lesson 35 --- Correlation: slide, multiply, sum (simulation) →</a>
</nav>
<!-- lesson-nav:end -->
