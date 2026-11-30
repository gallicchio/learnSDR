# Lesson 12 --- Phase-Shift Keying (PSK)


<!-- lesson-meta:begin -->
<div class="lesson-meta">
  <div class="meta-item"><span class="meta-label">Status</span><span class="meta-value"><span class="badge badge-status-stable">stable</span></span></div>
  <div class="meta-item"><span class="meta-label">Difficulty</span><span class="meta-value"><span class="badge badge-difficulty-intermediate">intermediate</span></span></div>
  <div class="meta-item"><span class="meta-label">Hardware</span><span class="meta-value"><span class="badge badge-hw">rtl-sdr</span> <span class="badge badge-hw">pluto</span></span></div>
  <div class="meta-item"><span class="meta-label">Prereqs</span><span class="meta-value"><a href="lesson11.md">lesson11</a></span></div>
  <div class="meta-item"><span class="meta-label">Tested GR</span><span class="meta-value">3.10</span></div>
  <div class="meta-item"><span class="meta-label">Time</span><span class="meta-value">60 min</span></div>
  <div class="meta-item"><span class="meta-label">Video</span><span class="meta-value"><a href="https://www.youtube.com/watch?v=EHQcuFuQA5w">YouTube</a></span></div>
</div>
<div class="lesson-topics"><strong>Topics:</strong> <span class="badge badge-topic">psk</span> <span class="badge badge-topic">bpsk</span> <span class="badge badge-topic">pluto</span> <span class="badge badge-topic">rtl-sdr</span> <span class="badge badge-topic">costas-loop</span> <span class="badge badge-topic">timing-recovery</span></div>
<!-- lesson-meta:end -->

Last time, we used a vector of values to modulate the amplitude of the carrier wave, which allowed us to send symbols which could contain more information than a single bit. In **binary phase-shift keying** (BPSK) we multiply the carrier wave either by 1 or -1. It is common to associate the amplitude of 1 with the binary value 0 and the amplitude of -1 to the binary value 1, which has a simple mapping to the binary XOR operator.

<!-- [ ![video](figs/video/PSK-video.jpg)](https://youtu.be/EHQcuFuQA5w)  -->

<iframe width="560" height="315" src="https://www.youtube.com/embed/EHQcuFuQA5w" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

Start with your flow graph from the previous lesson, save a copy with the name BPSK, and then work on the following modifications.

As before, we will use a **Vector Source** to supply a string of values, only this time our input will be a string of binary digits in a pattern that we will repeat over and over. You can pick whatever pattern you like, but it is helpful to pick something that you can readily recognize in the output [e.g., (0,1,0,1,0,0,1,1,1,1)].

To convert this list of symbols into the values 1 and --1 that we will use to encode, use the **Chunks to Symbols** block and provide the values `(1,-1)` as the symbol table.


Because the Pluto and RTL-SDR clocks differ, the received constellation spins. In this lesson we cancel the frequency difference by hand with the `offset` slider (keep its range small, a few kHz, so the slider has enough resolution). Even so the two points slowly rotate, and we cannot tell which is "1" and which is "--1". The next lessons fix this properly with a frequency-locked loop (Lesson 17), a timing-recovery loop (Lesson 18), and a Costas loop (Lesson 19).



## Homework

1. Square the incoming signal to adjust the slider and zero out the frequency difference. 







<!-- flowgraphs:begin -->
## Flowgraphs

[`lesson12_PSK_Pluto_to_RTL_SDR.grc`](https://github.com/esmaeelE/learnSDR/blob/main/flowgraphs/lesson12_PSK_Pluto_to_RTL_SDR.grc)

[![lesson12_PSK_Pluto_to_RTL_SDR flowgraph](figs/flow/lesson12_PSK_Pluto_to_RTL_SDR.png)](figs/flow/lesson12_PSK_Pluto_to_RTL_SDR.png)

[![lesson12_PSK_Pluto_to_RTL_SDR running](figs/run/lesson12_PSK_Pluto_to_RTL_SDR.png)](figs/run/lesson12_PSK_Pluto_to_RTL_SDR.png)

<!-- flowgraphs:end -->

All GNURadio flowgraphs are at [https://github.com/esmaeelE/learnSDR](https://github.com/esmaeelE/learnSDR)

<!-- lesson-nav:begin -->
<nav class="lesson-nav" aria-label="Lesson navigation">
  <a class="lesson-nav-prev" href="lesson11.md">← Lesson 11 --- Amplitude-Shift Keying (ASK) from Pluto to SDR</a>
  <a class="lesson-nav-next" href="lesson13.md">Lesson 13 --- Quadrature Phase Shift Keying (QPSK) →</a>
</nav>
<!-- lesson-nav:end -->
