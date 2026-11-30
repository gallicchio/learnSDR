# Lesson 1 --- FM broadcast receiver with RTL-SDR

<iframe width="560" height="315" src="https://www.youtube.com/embed/tj_9p_rXULM" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>


<!-- lesson-meta:begin -->
<div class="lesson-meta">
  <div class="meta-item"><span class="meta-label">Status</span><span class="meta-value"><span class="badge badge-status-stable">stable</span></span></div>
  <div class="meta-item"><span class="meta-label">Difficulty</span><span class="meta-value"><span class="badge badge-difficulty-beginner">beginner</span></span></div>
  <div class="meta-item"><span class="meta-label">Hardware</span><span class="meta-value"><span class="badge badge-hw">rtl-sdr</span></span></div>
  <div class="meta-item"><span class="meta-label">Prereqs</span><span class="meta-value"><span class="meta-muted">none</span></span></div>
  <div class="meta-item"><span class="meta-label">Tested GR</span><span class="meta-value">3.10</span></div>
  <div class="meta-item"><span class="meta-label">Time</span><span class="meta-value">45 min</span></div>
  <div class="meta-item"><span class="meta-label">Video</span><span class="meta-value"><a href="https://www.youtube.com/watch?v=tj_9p_rXULM">YouTube</a></span></div>
</div>
<div class="lesson-topics"><strong>Topics:</strong> <span class="badge badge-topic">fm</span> <span class="badge badge-topic">rtl-sdr</span> <span class="badge badge-topic">receiver</span> <span class="badge badge-topic">filters</span> <span class="badge badge-topic">audio</span></div>
<!-- lesson-meta:end -->

## Recommendations for Working with SDR
* If setting up an antenna, try to keep it from either laying down on the table or from touching anything. Weird patterns will show up otherwise.
* Organize and keep cords wrapped around things - as your work starts to grow bigger, it's harder to keep track of everything, so make sure you start out as organized as possible. Put labels on things, if you need to.








<!-- flowgraphs:begin -->
## Flowgraphs

[`lesson01b_RTL_SDR_FM.grc`](https://github.com/esmaeelE/learnSDR/blob/main/flowgraphs/lesson01b_RTL_SDR_FM.grc)

[![lesson01b_RTL_SDR_FM flowgraph](figs/flow/lesson01b_RTL_SDR_FM.png)](figs/flow/lesson01b_RTL_SDR_FM.png)

Running: 88.7 MHz, no antenna connected, so you see mostly noise:

[![lesson01b_RTL_SDR_FM running](figs/run/lesson01b_RTL_SDR_FM.png)](figs/run/lesson01b_RTL_SDR_FM.png)

Other flowgraphs for this lesson:

- [`lesson01a_RTL_SDR_Test.grc`](https://github.com/esmaeelE/learnSDR/blob/main/flowgraphs/lesson01a_RTL_SDR_Test.grc) *(rtl-sdr)*
- [`lesson01c_airplane_comms.grc`](https://github.com/esmaeelE/learnSDR/blob/main/flowgraphs/lesson01c_airplane_comms.grc)
- [`lesson01d_RTL_SDR_HAM_NBFM.grc`](https://github.com/esmaeelE/learnSDR/blob/main/flowgraphs/lesson01d_RTL_SDR_HAM_NBFM.grc) *(rtl-sdr)*
- [`lesson01e_RTL_SDR_ExploreBand.grc`](https://github.com/esmaeelE/learnSDR/blob/main/flowgraphs/lesson01e_RTL_SDR_ExploreBand.grc) *(rtl-sdr)*
- [`lesson01d_pluto433HAM.grc`](https://github.com/esmaeelE/learnSDR/blob/main/flowgraphs/lesson01d_pluto433HAM.grc) --- Pluto 433 MHz HAM variant *(pluto)*

<!-- flowgraphs:end -->

All GNURadio flowgraphs are at [https://github.com/esmaeelE/learnSDR](https://github.com/esmaeelE/learnSDR)

<!-- lesson-nav:begin -->
<nav class="lesson-nav" aria-label="Lesson navigation">
  <span></span>
  <a class="lesson-nav-next" href="lesson02.md">Lesson 2 --- Signal Generator as sine-wave transmitter and RTL-SDR receiver →</a>
</nav>
<!-- lesson-nav:end -->
