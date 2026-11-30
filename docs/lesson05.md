# Lesson 5 --- On-Off Keying with Adafruit Keyfob 4-Button RF Remote Control


<iframe width="560" height="315" src="https://www.youtube.com/embed/b6tmHRZhBKQ" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>


<!-- lesson-meta:begin -->
<div class="lesson-meta">
  <div class="meta-item"><span class="meta-label">Status</span><span class="meta-value"><span class="badge badge-status-stable">stable</span></span></div>
  <div class="meta-item"><span class="meta-label">Difficulty</span><span class="meta-value"><span class="badge badge-difficulty-beginner">beginner</span></span></div>
  <div class="meta-item"><span class="meta-label">Hardware</span><span class="meta-value"><span class="badge badge-hw">rtl-sdr</span></span></div>
  <div class="meta-item"><span class="meta-label">Prereqs</span><span class="meta-value"><a href="lesson04.md">lesson04</a></span></div>
  <div class="meta-item"><span class="meta-label">Tested GR</span><span class="meta-value">3.10</span></div>
  <div class="meta-item"><span class="meta-label">Time</span><span class="meta-value">45 min</span></div>
  <div class="meta-item"><span class="meta-label">Video</span><span class="meta-value"><a href="https://www.youtube.com/watch?v=b6tmHRZhBKQ">YouTube</a></span></div>
</div>
<div class="lesson-topics"><strong>Topics:</strong> <span class="badge badge-topic">ook</span> <span class="badge badge-topic">am</span> <span class="badge badge-topic">envelope-detection</span> <span class="badge badge-topic">rtl-sdr</span> <span class="badge badge-topic">remote-control</span></div>
<!-- lesson-meta:end -->

<b> A Short Review of the Video </b>

1. Name the program, set the samp_rate to 1 MHz, and insert the RTL-SDR Source, Time Sink, and Frequency Sink.
2. Set the center frequency of the RTL-SDR Source to 315 MHz (marked as 'Ch0: Frequency (Hz)').
3. Connect the RTL-SDR Source block to both Sinks.
4. Press run, and then experiment using the Adafruit Keyfob.


<b> Working with the Adafruit Keyfob </b>
Perform the following experiments with the keyfob:
1. Try finding the pattern of each separate button A, B, C, and D in the time sink. How do each of them change? Is the signal of one of the buttons shorter than the signal of another? How are they different?
2. Similarly, look at the frequencies. Hold the keyfob close to the antenna for this. Look at how many peaks their are on the frequency graph. Which buttons have more than one peak in dB of frequency? Why does this happen when the keyfob is held close to the antenna?
3. Put in a constellation sink. Move the keyfob closer to and then away from the antenna while pressing a button. Do you notice anything interesting about the constellation pattern? Does the constellation change with different buttons pushed?







<!-- flowgraphs:begin -->
## Flowgraphs

[`lesson05b_RTL_SDR_315MHz_Remote_1M.grc`](https://github.com/esmaeelE/learnSDR/blob/main/flowgraphs/lesson05b_RTL_SDR_315MHz_Remote_1M.grc)

[![lesson05b_RTL_SDR_315MHz_Remote_1M flowgraph](figs/flow/lesson05b_RTL_SDR_315MHz_Remote_1M.png)](figs/flow/lesson05b_RTL_SDR_315MHz_Remote_1M.png)

Other flowgraphs for this lesson:

- [`lesson05b_RTL_SDR_315MHz_Remote_1M_4plots_end_of_video.grc`](https://github.com/esmaeelE/learnSDR/blob/main/flowgraphs/lesson05b_RTL_SDR_315MHz_Remote_1M_4plots_end_of_video.grc) *(rtl-sdr)*
- [`lesson05b_RTL_SDR_315MHz_Remote_Audio.grc`](https://github.com/esmaeelE/learnSDR/blob/main/flowgraphs/lesson05b_RTL_SDR_315MHz_Remote_Audio.grc) *(rtl-sdr)*

<!-- flowgraphs:end -->

All GNURadio flowgraphs are at [https://github.com/esmaeelE/learnSDR](https://github.com/esmaeelE/learnSDR)

<!-- lesson-nav:begin -->
<nav class="lesson-nav" aria-label="Lesson navigation">
  <a class="lesson-nav-prev" href="lesson04.md">← Lesson 4 --- What's Inside the Software-Defined Radio?</a>
  <a class="lesson-nav-next" href="lesson06.md">Lesson 6 --- Sampling →</a>
</nav>
<!-- lesson-nav:end -->
