# Lesson 32 --- What a receiver sees when nothing is there: noise


<!-- lesson-meta:begin -->
<div class="lesson-meta">
  <div class="meta-item"><span class="meta-label">Status</span><span class="meta-value"><span class="badge badge-status-draft">draft</span></span></div>
  <div class="meta-item"><span class="meta-label">Difficulty</span><span class="meta-value"><span class="badge badge-difficulty-intermediate">intermediate</span></span></div>
  <div class="meta-item"><span class="meta-label">Hardware</span><span class="meta-value"><span class="badge badge-hw">pluto</span></span></div>
  <div class="meta-item"><span class="meta-label">Prereqs</span><span class="meta-value"><a href="lesson07.md">lesson07</a></span></div>
  <div class="meta-item"><span class="meta-label">Tested GR</span><span class="meta-value">3.10</span></div>
  <div class="meta-item"><span class="meta-label">Time</span><span class="meta-value">45 min</span></div>
  <div class="meta-item"><span class="meta-label">Video</span><span class="meta-value"><span class="meta-muted">No video</span></span></div>
</div>
<div class="lesson-topics"><strong>Topics:</strong> <span class="badge badge-topic">noise-floor</span> <span class="badge badge-topic">noise-figure</span> <span class="badge badge-topic">spectrum</span> <span class="badge badge-topic">pluto</span> <span class="badge badge-topic">simulation</span></div>
<!-- lesson-meta:end -->

> **No video for this lesson.** Lessons 24--38 were drafted in October 2026 with the help of an AI assistant (Claude) in the spirit of the lessons above, and tested on the same RTL-SDR / PlutoSDR / B210 setup. They are less polished than the video lessons; corrections and pull requests are welcome.

(The two flowgraphs are Jason's from 2021; only this page is new.)

Disconnect the antenna and a receiver still produces samples: noise, from the thermal motion of electrons in the amplifiers and from the digitizer itself. `lesson32a_noiseRXpluto.grc` shows the Pluto's, `lesson32b_noiseRXsim.grc` makes the same picture with GNU Radio's **Noise Source**.

- The **histogram** of the real part is a Gaussian bell: lots of independent small contributions. Its width is the noise voltage; the spectrum sink's flat floor is the same thing per frequency bin.
- Turn the RX gain up and the floor rises: you are amplifying the front end's noise. Turn it far down and the floor stops dropping and the histogram becomes "steppy": you are now looking at the ADC's quantization (the RTL-SDR has 8 bits, the Pluto 12).
- A signal is detectable when it sticks out of this floor. Averaging more FFTs (the sink's "average" setting) does not lower the floor, it only makes it smoother; narrower FFT bins (a bigger FFT size) *do* lower the noise per bin, by 3 dB per doubling, because less noise falls into each bin while a tone stays in one bin. That is how Lesson 23 digs GPS out from 20 dB *below* the floor: by correlating over a millisecond, which is equivalent to a 1 kHz bin.

## Things to try

- Compare the floor with the antenna connected and disconnected. If it rises with the antenna, your environment (or the antenna's own pick-up) dominates and more gain would not help.
- With the Pluto, set the gain to 0, 30 and 70 dB and note the floor each time. Where does the slope become 1 dB per dB?


<!-- flowgraphs:begin -->
## Flowgraphs

[`lesson32a_noiseRXpluto.grc`](https://github.com/esmaeelE/learnSDR/blob/main/flowgraphs/lesson32a_noiseRXpluto.grc)

[![lesson32a_noiseRXpluto flowgraph](figs/flow/lesson32a_noiseRXpluto.png)](figs/flow/lesson32a_noiseRXpluto.png)

Running: the Pluto with nothing connected:

[![lesson32a_noiseRXpluto running](figs/run/lesson32a_noiseRXpluto.png)](figs/run/lesson32a_noiseRXpluto.png)

Other flowgraphs for this lesson:

- [`lesson32b_noiseRXsim.grc`](https://github.com/esmaeelE/learnSDR/blob/main/flowgraphs/lesson32b_noiseRXsim.grc) *(simulation)*
- [`lesson32a_pluto915visualize.grc`](https://github.com/esmaeelE/learnSDR/blob/main/flowgraphs/lesson32a_pluto915visualize.grc) --- Pluto 915 MHz visualization variant *(pluto)*

<!-- flowgraphs:end -->

All GNURadio flowgraphs are at [https://github.com/esmaeelE/learnSDR](https://github.com/esmaeelE/learnSDR)

<!-- lesson-nav:begin -->
<nav class="lesson-nav" aria-label="Lesson navigation">
  <a class="lesson-nav-prev" href="lesson31.md">← Lesson 31 --- Chirps and FMCW radar (simulation)</a>
  <a class="lesson-nav-next" href="lesson33.md">Lesson 33 --- Two antennas, one clock: phase difference and direction →</a>
</nav>
<!-- lesson-nav:end -->
