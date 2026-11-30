# Lesson 22 --- GPS Gold Codes; Spread Spectrum; Code-division multiple access (CDMA)


<!-- lesson-meta:begin -->
<div class="lesson-meta">
  <div class="meta-item"><span class="meta-label">Status</span><span class="meta-value"><span class="badge badge-status-stable">stable</span></span></div>
  <div class="meta-item"><span class="meta-label">Difficulty</span><span class="meta-value"><span class="badge badge-difficulty-intermediate">intermediate</span></span></div>
  <div class="meta-item"><span class="meta-label">Hardware</span><span class="meta-value"><span class="meta-muted">none / simulation</span></span></div>
  <div class="meta-item"><span class="meta-label">Prereqs</span><span class="meta-value"><a href="lesson21.md">lesson21</a></span></div>
  <div class="meta-item"><span class="meta-label">Tested GR</span><span class="meta-value">3.10</span></div>
  <div class="meta-item"><span class="meta-label">Time</span><span class="meta-value">60 min</span></div>
  <div class="meta-item"><span class="meta-label">Video</span><span class="meta-value"><a href="https://www.youtube.com/watch?v=y09QMomxWYo">YouTube</a></span></div>
</div>
<div class="lesson-topics"><strong>Topics:</strong> <span class="badge badge-topic">gps</span> <span class="badge badge-topic">ca-codes</span> <span class="badge badge-topic">correlation</span> <span class="badge badge-topic">cdma</span></div>
<!-- lesson-meta:end -->

Gold Codes are XORed combinations of taps from Linear Feedback Shift Registers (LFSRs). This is used in spread-spectrum communications, including the Code-division multiple access (CDMA) that GPS satellites use.

<iframe width="560" height="315" src="https://www.youtube.com/embed/y09QMomxWYo" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

The GPS reference used to find the taps for the C/A code is [http://www.naic.edu/~phil/rfi/gps/AFD-070803-059-1.pdf].

See also:

[Gold code - Wikipedia](https://en.wikipedia.org/wiki/Gold_code)







<!-- flowgraphs:begin -->
## Flowgraphs

[`lesson22_GPS_cacode_Gold_Code_LFSR.grc`](https://github.com/esmaeelE/learnSDR/blob/main/flowgraphs/lesson22_GPS_cacode_Gold_Code_LFSR.grc)

[![lesson22_GPS_cacode_Gold_Code_LFSR flowgraph](figs/flow/lesson22_GPS_cacode_Gold_Code_LFSR.png)](figs/flow/lesson22_GPS_cacode_Gold_Code_LFSR.png)

[![lesson22_GPS_cacode_Gold_Code_LFSR running](figs/run/lesson22_GPS_cacode_Gold_Code_LFSR.png)](figs/run/lesson22_GPS_cacode_Gold_Code_LFSR.png)

Other flowgraphs for this lesson:

- [`lesson22_GPS_cacode_Gold_Code_LFSR_check_known_cacodes.grc`](https://github.com/esmaeelE/learnSDR/blob/main/flowgraphs/lesson22_GPS_cacode_Gold_Code_LFSR_check_known_cacodes.grc) *(legacy)*
- [`lesson22_GPS_correlation_investigation_old.grc`](https://github.com/esmaeelE/learnSDR/blob/main/flowgraphs/lesson22_GPS_correlation_investigation_old.grc) --- Older GPS correlation investigation *(legacy)*

<!-- flowgraphs:end -->

All GNURadio flowgraphs are at [https://github.com/esmaeelE/learnSDR](https://github.com/esmaeelE/learnSDR)

<!-- lesson-nav:begin -->
<nav class="lesson-nav" aria-label="Lesson navigation">
  <a class="lesson-nav-prev" href="lesson21.md">← Lesson 21 --- Linear Feedback Shift Registers (LFSR)</a>
  <a class="lesson-nav-next" href="lesson23.md">Lesson 23 --- GPS Reception →</a>
</nav>
<!-- lesson-nav:end -->
