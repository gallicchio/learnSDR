# Lesson 33 --- Two antennas, one clock: phase difference and direction


<!-- lesson-meta:begin -->
<div class="lesson-meta">
  <div class="meta-item"><span class="meta-label">Status</span><span class="meta-value"><span class="badge badge-status-draft">draft</span></span></div>
  <div class="meta-item"><span class="meta-label">Difficulty</span><span class="meta-value"><span class="badge badge-difficulty-advanced">advanced</span></span></div>
  <div class="meta-item"><span class="meta-label">Hardware</span><span class="meta-value"><span class="badge badge-hw">b210</span></span></div>
  <div class="meta-item"><span class="meta-label">Prereqs</span><span class="meta-value"><a href="lesson08a.md">lesson08a</a></span></div>
  <div class="meta-item"><span class="meta-label">Tested GR</span><span class="meta-value">3.10</span></div>
  <div class="meta-item"><span class="meta-label">Time</span><span class="meta-value">75 min</span></div>
  <div class="meta-item"><span class="meta-label">Video</span><span class="meta-value"><span class="meta-muted">No video</span></span></div>
</div>
<div class="lesson-topics"><strong>Topics:</strong> <span class="badge badge-topic">b210</span> <span class="badge badge-topic">two-channel</span> <span class="badge badge-topic">phase-difference</span> <span class="badge badge-topic">direction-finding</span> <span class="badge badge-topic">usrp</span></div>
<!-- lesson-meta:end -->

> **No video for this lesson.** Lessons 24--38 were drafted in October 2026 with the help of an AI assistant (Claude) in the spirit of the lessons above, and tested on the same RTL-SDR / PlutoSDR / B210 setup. They are less polished than the video lessons; corrections and pull requests are welcome.

A USRP B210 has two receivers that share one local oscillator and one sample clock. Tune both to the same frequency and the only difference between what they see is the geometry: a wave arriving from an angle $$\theta$$ off broadside reaches the second antenna a distance $$d\sin\theta$$ later, which at wavelength $$\lambda$$ is a phase difference of $$2\pi d \sin\theta/\lambda$$. Measure the phase difference and you know the direction. Two antennas give one angle; many give a map --- that is an interferometer (see the radio-interferometry slides in this repository) or, run backwards, a phased-array transmitter.

The flowgraph has the Pluto transmit a tone (Lesson 9) and the **UHD: USRP Source** with two channels receive it. The phase difference is extracted the way Lesson 3a taught: multiply channel 0 by the conjugate of channel 1 --- the tone cancels, its phase difference remains --- low-pass filter, and take the angle. At 915 MHz the wavelength is 33 cm, so moving the Pluto by 8 cm along the line of the antennas changes the phase by 90°.

The phase difference also contains a fixed offset from cable lengths and the B210's own paths; real direction finders calibrate it out with a source at a known direction.

## Things to try

- Put the two antennas half a wavelength (16 cm) apart and walk the Pluto around them in a circle. Can you plot angle against phase?
- Swap the antennas' cables: the phase changes sign.
- Why does the phase become meaningless when the antennas are more than $$\lambda/2$$ apart? (The same aliasing as Lesson 6, in space instead of time.)
- The B210's two channels can also *transmit* coherently: beam forming.


<!-- flowgraphs:begin -->
## Flowgraphs

[`lesson33_B210_Two_Antenna_Phase.grc`](https://github.com/esmaeelE/learnSDR/blob/main/flowgraphs/lesson33_B210_Two_Antenna_Phase.grc)

[![lesson33_B210_Two_Antenna_Phase flowgraph](figs/flow/lesson33_B210_Two_Antenna_Phase.png)](figs/flow/lesson33_B210_Two_Antenna_Phase.png)

Running: both B210 channels see the Pluto tone; their phase difference is steady at about 76 degrees on this bench:

[![lesson33_B210_Two_Antenna_Phase running](figs/run/lesson33_B210_Two_Antenna_Phase.png)](figs/run/lesson33_B210_Two_Antenna_Phase.png)

<!-- flowgraphs:end -->

All GNURadio flowgraphs are at [https://github.com/esmaeelE/learnSDR](https://github.com/esmaeelE/learnSDR)

<!-- lesson-nav:begin -->
<nav class="lesson-nav" aria-label="Lesson navigation">
  <a class="lesson-nav-prev" href="lesson32.md">← Lesson 32 --- What a receiver sees when nothing is there: noise</a>
  <a class="lesson-nav-next" href="lesson34.md">Lesson 34 --- Filters: low-pass, high-pass, band-pass, transition width and decimation (simulation) →</a>
</nav>
<!-- lesson-nav:end -->
