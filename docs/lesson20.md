# Lesson 20 --- Resolving the Phase Ambiguity and Differential Encoding


<iframe width="560" height="315" src="https://www.youtube.com/embed/8uWNQCWeU0I" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>


<!-- lesson-meta:begin -->
<div class="lesson-meta">
  <div class="meta-item"><span class="meta-label">Status</span><span class="meta-value"><span class="badge badge-status-stable">stable</span></span></div>
  <div class="meta-item"><span class="meta-label">Difficulty</span><span class="meta-value"><span class="badge badge-difficulty-intermediate">intermediate</span></span></div>
  <div class="meta-item"><span class="meta-label">Hardware</span><span class="meta-value"><span class="meta-muted">none / simulation</span></span></div>
  <div class="meta-item"><span class="meta-label">Prereqs</span><span class="meta-value"><a href="lesson19.md">lesson19</a></span></div>
  <div class="meta-item"><span class="meta-label">Tested GR</span><span class="meta-value">3.10</span></div>
  <div class="meta-item"><span class="meta-label">Time</span><span class="meta-value">60 min</span></div>
  <div class="meta-item"><span class="meta-label">Video</span><span class="meta-value"><a href="https://www.youtube.com/watch?v=8uWNQCWeU0I">YouTube</a></span></div>
</div>
<div class="lesson-topics"><strong>Topics:</strong> <span class="badge badge-topic">phase-ambiguity</span> <span class="badge badge-topic">differential-encoding</span> <span class="badge badge-topic">qpsk</span> <span class="badge badge-topic">costas-loop</span></div>
<!-- lesson-meta:end -->

The Costas loop can lock with the constellation rotated by any multiple of 90° (for QPSK). There is no way to tell from the signal alone which of the four rotations is "right". Two fixes:

1. **Differential encoding:** transmit the *change* in symbol from one symbol to the next rather than the symbol itself. A constant rotation then cancels in the receiver's differential decoder. This costs a little in noise performance (one wrong symbol produces two wrong differences). The **Constellation Modulator** has a *Differential Encoding* switch and the receiver uses a **Differential Decoder** with modulus `constellation.arity()`.
2. **A known preamble** (a sync word) that tells the receiver which rotation it is in. We don't do this here, but it is how most real packet modems work.

`lesson20_PhaseAmbiguity_and_DifferentialEncoding.grc` decodes the received symbols four times, each after an extra rotation by $$1, i, -1, -i$$, so you can watch which branch comes out right and that the differentially-decoded bits agree in all four. `lesson20_QPSK_modem.grc` is the compact version: AGC, FLL, Symbol Sync, **Constellation Receiver** (symbol sync's companion that combines the Costas loop with the decision), Differential Decoder, and unpacking to bits.







<!-- flowgraphs:begin -->
## Flowgraphs

[`lesson20_PhaseAmbiguity_and_DifferentialEncoding.grc`](https://github.com/esmaeelE/learnSDR/blob/main/flowgraphs/lesson20_PhaseAmbiguity_and_DifferentialEncoding.grc)

[![lesson20_PhaseAmbiguity_and_DifferentialEncoding flowgraph](figs/flow/lesson20_PhaseAmbiguity_and_DifferentialEncoding.png)](figs/flow/lesson20_PhaseAmbiguity_and_DifferentialEncoding.png)

[![lesson20_PhaseAmbiguity_and_DifferentialEncoding running](figs/run/lesson20_PhaseAmbiguity_and_DifferentialEncoding.png)](figs/run/lesson20_PhaseAmbiguity_and_DifferentialEncoding.png)

Other flowgraphs for this lesson:

- [`lesson20_QPSK_modem.grc`](https://github.com/esmaeelE/learnSDR/blob/main/flowgraphs/lesson20_QPSK_modem.grc) --- Running
- [`lesson20_Inmarsat_RTL_SDR.grc`](https://github.com/esmaeelE/learnSDR/blob/main/flowgraphs/lesson20_Inmarsat_RTL_SDR.grc) --- Inmarsat receive example *(rtl-sdr)*

<!-- flowgraphs:end -->

All GNURadio flowgraphs are at [https://github.com/esmaeelE/learnSDR](https://github.com/esmaeelE/learnSDR)

<!-- lesson-nav:begin -->
<nav class="lesson-nav" aria-label="Lesson navigation">
  <a class="lesson-nav-prev" href="lesson19.md">← Lesson 19 --- Carrier Phase Synchronization with a Costas Loop</a>
  <a class="lesson-nav-next" href="lesson21.md">Lesson 21 --- Linear Feedback Shift Registers (LFSR) →</a>
</nav>
<!-- lesson-nav:end -->
