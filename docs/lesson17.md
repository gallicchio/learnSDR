# Lesson 17 --- Frequency Locked Loop (FLL)


<iframe width="560" height="315" src="https://www.youtube.com/embed/jJHnJtcKW0M" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>


<!-- lesson-meta:begin -->
<div class="lesson-meta">
  <div class="meta-item"><span class="meta-label">Status</span><span class="meta-value"><span class="badge badge-status-stable">stable</span></span></div>
  <div class="meta-item"><span class="meta-label">Difficulty</span><span class="meta-value"><span class="badge badge-difficulty-intermediate">intermediate</span></span></div>
  <div class="meta-item"><span class="meta-label">Hardware</span><span class="meta-value"><span class="meta-muted">none / simulation</span></span></div>
  <div class="meta-item"><span class="meta-label">Prereqs</span><span class="meta-value"><a href="lesson16.md">lesson16</a></span></div>
  <div class="meta-item"><span class="meta-label">Tested GR</span><span class="meta-value">3.10</span></div>
  <div class="meta-item"><span class="meta-label">Time</span><span class="meta-value">60 min</span></div>
  <div class="meta-item"><span class="meta-label">Video</span><span class="meta-value"><a href="https://www.youtube.com/watch?v=jJHnJtcKW0M">YouTube</a></span></div>
</div>
<div class="lesson-topics"><strong>Topics:</strong> <span class="badge badge-topic">fll</span> <span class="badge badge-topic">frequency-recovery</span> <span class="badge badge-topic">pll</span> <span class="badge badge-topic">simulation</span></div>
<!-- lesson-meta:end -->

The first step in automating signal recovery is to correct for the difference in clock rate between the transmitter and receiver. The key insight here is to look at the range of frequencies at the receiver and adjust it to be centered around zero.

To do this, we use a band-edge filter with a positive peak centered on where the correct spectrum is falling off on the positive side and a negative peak where the spectrum falls off on the negative side

<p class="center"><img src="figs/scale.png" alt="Band-edge filter" style="width:400px;"></p>

<p class="mycap">
**Figure 1** --- The received spectrum in red is not centered around zero frequency. If we multiply by the blue filter and sum, we will get a large negative contribution from the left bump and essentially nothing from the right bump, since the received spectrum effectively vanishes there. The sum is thus negative, telling us that the red curve has been shifted to lower frequency compared to the desired symmetric arrangement.
</p>


## Properties of the FLL Band-Edge block
- samples per symbol: `sps`
- filter rolloff factor: `alpha` (must match the transmitter's root-raised-cosine `alpha`)
- prototype filter size: `sps*2+1`
- loop bandwidth: `2 * math.pi / sps / 100`

The loop bandwidth is in radians per *sample*. The FLL runs at the full sample rate (`sps` = 16 samples per symbol), so `2*math.pi/sps/100` means the loop averages over roughly 100 *symbols*. (An earlier version of this flowgraph used `/1000`, which locks ten times more slowly; the `/100` here is the same value used in Lessons 18--20.)

## Questions

1. What happens if you change the FLL loop bandwidth by a factor of two? By a factor of ten?
2. The FLL can only pull in an offset that is smaller than about half the symbol rate (here 62.5 kHz / 2). What happens if you use the `offset` slider to push the signal farther away than that?








<!-- flowgraphs:begin -->
## Flowgraphs

[`lesson17_FLL.grc`](https://github.com/esmaeelE/learnSDR/blob/main/flowgraphs/lesson17_FLL.grc)

[![lesson17_FLL flowgraph](figs/flow/lesson17_FLL.png)](figs/flow/lesson17_FLL.png)

Running: the FLL has centered the received spectrum:

[![lesson17_FLL running](figs/run/lesson17_FLL.png)](figs/run/lesson17_FLL.png)

<!-- flowgraphs:end -->

All GNURadio flowgraphs are at [https://github.com/esmaeelE/learnSDR](https://github.com/esmaeelE/learnSDR)

<!-- lesson-nav:begin -->
<nav class="lesson-nav" aria-label="Lesson navigation">
  <a class="lesson-nav-prev" href="lesson16.md">← Lesson 16 --- Constellation Modulator</a>
  <a class="lesson-nav-next" href="lesson18.md">Lesson 18 --- Symbol Timing Recovery and Synchronization →</a>
</nav>
<!-- lesson-nav:end -->
