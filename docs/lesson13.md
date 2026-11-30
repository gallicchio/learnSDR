# Lesson 13 --- Quadrature Phase Shift Keying (QPSK)


<iframe width="560" height="315" src="https://www.youtube.com/embed/4jWEMJdNZqE" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>



<!-- lesson-meta:begin -->
<div class="lesson-meta">
  <div class="meta-item"><span class="meta-label">Status</span><span class="meta-value"><span class="badge badge-status-stable">stable</span></span></div>
  <div class="meta-item"><span class="meta-label">Difficulty</span><span class="meta-value"><span class="badge badge-difficulty-intermediate">intermediate</span></span></div>
  <div class="meta-item"><span class="meta-label">Hardware</span><span class="meta-value"><span class="meta-muted">none / simulation</span></span></div>
  <div class="meta-item"><span class="meta-label">Prereqs</span><span class="meta-value"><a href="lesson12.md">lesson12</a></span></div>
  <div class="meta-item"><span class="meta-label">Tested GR</span><span class="meta-value">3.10</span></div>
  <div class="meta-item"><span class="meta-label">Time</span><span class="meta-value">60 min</span></div>
  <div class="meta-item"><span class="meta-label">Video</span><span class="meta-value"><a href="https://www.youtube.com/watch?v=4jWEMJdNZqE">YouTube</a></span></div>
</div>
<div class="lesson-topics"><strong>Topics:</strong> <span class="badge badge-topic">qpsk</span> <span class="badge badge-topic">psk</span> <span class="badge badge-topic">constellation</span> <span class="badge badge-topic">simulation</span></div>
<!-- lesson-meta:end -->

Last time, we used 1 to represent binary 1, and -1 to represent binary 0 (although some people reverse these roles) in BPSK.

Coding is the one's bit is at negative -1/sqrt(2) and two's bit is at positive 1/sqrt(2) or
(-1-1j, -1+1j, 1-1j, 1+1j)

ordering is Gray coding







<!-- flowgraphs:begin -->
## Flowgraphs

[`lesson13_QPSK_square_pulse.grc`](https://github.com/esmaeelE/learnSDR/blob/main/flowgraphs/lesson13_QPSK_square_pulse.grc)

[![lesson13_QPSK_square_pulse flowgraph](figs/flow/lesson13_QPSK_square_pulse.png)](figs/flow/lesson13_QPSK_square_pulse.png)

[![lesson13_QPSK_square_pulse running](figs/run/lesson13_QPSK_square_pulse.png)](figs/run/lesson13_QPSK_square_pulse.png)

Other flowgraphs for this lesson:

- [`lesson13_old_modulation_sim.grc`](https://github.com/esmaeelE/learnSDR/blob/main/flowgraphs/lesson13_old_modulation_sim.grc) *(simulation-legacy)*

<!-- flowgraphs:end -->

All GNURadio flowgraphs are at [https://github.com/esmaeelE/learnSDR](https://github.com/esmaeelE/learnSDR)

<!-- lesson-nav:begin -->
<nav class="lesson-nav" aria-label="Lesson navigation">
  <a class="lesson-nav-prev" href="lesson12.md">← Lesson 12 --- Phase-Shift Keying (PSK)</a>
  <a class="lesson-nav-next" href="lesson14.md">Lesson 14 --- Pulse Shaping and Nyquist Criteria →</a>
</nav>
<!-- lesson-nav:end -->
