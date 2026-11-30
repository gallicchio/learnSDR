# Lesson 6 --- Sampling


<iframe width="560" height="315" src="https://www.youtube.com/embed/gVd9JG8JaCQ" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>


<!-- lesson-meta:begin -->
<div class="lesson-meta">
  <div class="meta-item"><span class="meta-label">Status</span><span class="meta-value"><span class="badge badge-status-stable">stable</span></span></div>
  <div class="meta-item"><span class="meta-label">Difficulty</span><span class="meta-value"><span class="badge badge-difficulty-beginner">beginner</span></span></div>
  <div class="meta-item"><span class="meta-label">Hardware</span><span class="meta-value"><span class="meta-muted">none / simulation</span></span></div>
  <div class="meta-item"><span class="meta-label">Prereqs</span><span class="meta-value"><a href="lesson03b.md">lesson03b</a></span></div>
  <div class="meta-item"><span class="meta-label">Tested GR</span><span class="meta-value">3.10</span></div>
  <div class="meta-item"><span class="meta-label">Time</span><span class="meta-value">45 min</span></div>
  <div class="meta-item"><span class="meta-label">Video</span><span class="meta-value"><a href="https://www.youtube.com/watch?v=gVd9JG8JaCQ">YouTube</a></span></div>
</div>
<div class="lesson-topics"><strong>Topics:</strong> <span class="badge badge-topic">sampling</span> <span class="badge badge-topic">aliasing</span> <span class="badge badge-topic">nyquist</span> <span class="badge badge-topic">complex-sampling</span> <span class="badge badge-topic">simulation</span></div>
<!-- lesson-meta:end -->

<br>

A software-defined radio uses **analog-to-digital converters (ADCs)** to sample a real signal at a regular cadence, as illustrated in Fig. 1. The question we now need to consider is this: under what conditions can we convert our discrete samples back into the original continuous signal?

<p class='center' markdown='0'>
  <img src='figs/samp1.png' alt='sampling fast' style='width: 400px;'>
</p>

<p class='mycap'>
**Figure 1** --- A continuous signal sampled many times per cycle.
</p>

## The Nyquist-Shannon Sampling Theorem

Real-world signals are continuous in time, but digital data is discrete: an **analog-to-digital converter (ADC)** converts a real voltage at time $$t$$ into a digital representation with a certain resolution (typically 8 bits or more) and the signal is next sampled some time $$T_s$$ later at $$t + T_s$$. The infinite number of signal values for all the moments of time between $$t$$ and $$t+T_s$$ are not recorded and it would seem reasonable that they are lost forever. Amazingly, the **Nyquist-Shannon sampling theorem** allows us to use the discrete comb of sampled values with sampling interval $$T_s$$ into a continuous version of the signal that is  **an exact replica** of the original continuous source, provided certain conditions are satisfied.

Clearly, there must be a minimum sampling rate if we are to have any hope of reproducing the original signal. You might think that we need to have many samples per cycle, as in Fig. 1, but the **Nyquist-Shannon sampling theorem** states that provided we have _more than_ two samples per cycle, we can achieve a perfect reproduction of the original signal. Figure 2 illustrates how this might seem plausible, but had we gotten unlucky and sampled every time this same signal passes through zero, as shown in Fig. 3, we wouldn't be able to distinguish this signal from no signal at all! That is why we need (slightly) more than two samples per cycle to make sure we don't fall into the trap that Fig. 3 illustrates.

<p class='center' markdown='0'>
  <img src='figs/samp2.png' alt='sampling fast' style='width: 400px;'>
</p>

<p class='mycap'>
**Figure 2** --- A continuous signal sampled only twice per cycle.
</p>

<p class='center' markdown='0'>
  <img src='figs/samp3.png' alt='sampling fast' style='width: 400px;'>
</p>

<p class='mycap'>
**Figure 3** --- A continuous signal sampled only twice per cycle, demonstrating "unlucky" sample timing.
</p>

## Undersampling

The **Nyquist rate** for a sinusoidal signal of frequency $$f$$ is $$2 f$$, and the sampling theorem states that provided that
\begin{equation}
    \frac{1}{T_s} > 2f \qquad\text{or}\qquad
    T_s < \frac{1}{2 f}
\end{equation}
we can achieve a perfect reproduction of the original continuous signal from the discrete samples. Turned around, for a given sample rate $$f_s = 1/T_s$$ the highest frequency we can represent is the **Nyquist frequency** $$f_N = f_s/2$$. To illustrate what goes wrong when a signal is above the Nyquist frequency, consider Fig. 4, which shows that a faster signal that is sampled at less than twice per period actually appears like a significantly slower signal. We say that frequencies above the Nyquist frequency are **aliased** to frequencies below the Nyquist frequency.

<p class='center' markdown='0'>
  <img src='figs/samp4.png' alt='aliasing from undersamplming' style='width: 400px;'>
</p>

<p class='mycap'>
**Figure 4** --- If we sample more slowly than the Nyquist rate, the true signal (shown in red) will appear to have a much lower frequency, as shown in the dashed green curve. This is called **aliasing**.
</p>

If you have seen the spokes of a wagon wheel appear to move backward in a movie, you have seen an illustration of aliasing. Suppose the movie were shot at 24 frames per second and that the wheel was rolling at just the right speed so that in 1/24 s, each spoke rotated into the position occupied by its neighbor in the previous frame. In that case, the spokes would appear not to move at all, which is akin to the situation illustrated in Fig. 3. If, on the other hand, in 1/24 s the wheel rotates so that spokes almost make it to the position of their neighbor in the prior frame, but not quite, then it will appear as if the spokes are rotating slowly backward.

**Question** --- A wagon wheel with 12 spokes and a diameter of 3 feet is filmed at 24 frames per second. How fast does the wagon need to be moving (and the wheel rolling) for the spokes to appear to rotate backward at one-tenth the rate that they are actually rotating forward?

<details>
<summary> Click to show answer </summary>

About 17 ft/s.

</details>


## Homework

1. Start a new flow graph and use a complex signal source. (In the flowgraphs, the factor by which the samples are interpolated to draw the "continuous" curve is the variable `upsample`.) Show that when you go too fast for the Nyquist-Shannon theorem to hold, the resulting frequency wraps around from positive to negative, as illustrated below.

[Open in a new window <img src="figs/sampling.png">](figs/sampling.png)

2. Investigate the role of the transition width of the **low-pass filter**. Does your computer support lowering it to 1 kHz? What happens if you raise it to 100 kHz?

3. Investigate the effect of the **window** function in the **low-pass filter**, keeping a cutoff frequency of 500 kHz and a transition width of 10 kHz. Among **Hamming**, **Hann**, **Blackman**, **Rectangular** or **Kaiser**, which do a noticeably worse job?

<!-- Rectangular and Hamming do worse than the others -->







<!-- flowgraphs:begin -->
## Flowgraphs

[`lesson06a_RealSampling.grc`](https://github.com/esmaeelE/learnSDR/blob/main/flowgraphs/lesson06a_RealSampling.grc)

[![lesson06a_RealSampling flowgraph](figs/flow/lesson06a_RealSampling.png)](figs/flow/lesson06a_RealSampling.png)

[![lesson06a_RealSampling running](figs/run/lesson06a_RealSampling.png)](figs/run/lesson06a_RealSampling.png)

Other flowgraphs for this lesson:

- [`lesson06b_ComplexSampling.grc`](https://github.com/esmaeelE/learnSDR/blob/main/flowgraphs/lesson06b_ComplexSampling.grc) --- Running
- [`lesson06hw1_ComplexSampling.grc`](https://github.com/esmaeelE/learnSDR/blob/main/flowgraphs/lesson06hw1_ComplexSampling.grc) *(hardware)*
- [`lesson06hw2_ComplexReSampling.grc`](https://github.com/esmaeelE/learnSDR/blob/main/flowgraphs/lesson06hw2_ComplexReSampling.grc) *(hardware)*

<!-- flowgraphs:end -->

All GNURadio flowgraphs are at [https://github.com/esmaeelE/learnSDR](https://github.com/esmaeelE/learnSDR)

<!-- lesson-nav:begin -->
<nav class="lesson-nav" aria-label="Lesson navigation">
  <a class="lesson-nav-prev" href="lesson05.md">← Lesson 5 --- On-Off Keying with Adafruit Keyfob 4-Button RF Remote Control</a>
  <a class="lesson-nav-next" href="lesson07.md">Lesson 7 --- Frequency Spectra, Fourier Transforms, and the Fast Fourier Transform (FFT) →</a>
</nav>
<!-- lesson-nav:end -->
