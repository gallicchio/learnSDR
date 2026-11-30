# Lesson 3b --- Negative Frequencies


<!-- lesson-meta:begin -->
<div class="lesson-meta">
  <div class="meta-item"><span class="meta-label">Status</span><span class="meta-value"><span class="badge badge-status-stable">stable</span></span></div>
  <div class="meta-item"><span class="meta-label">Difficulty</span><span class="meta-value"><span class="badge badge-difficulty-beginner">beginner</span></span></div>
  <div class="meta-item"><span class="meta-label">Hardware</span><span class="meta-value"><span class="meta-muted">none / simulation</span></span></div>
  <div class="meta-item"><span class="meta-label">Prereqs</span><span class="meta-value"><a href="lesson03a.md">lesson03a</a></span></div>
  <div class="meta-item"><span class="meta-label">Tested GR</span><span class="meta-value">3.10</span></div>
  <div class="meta-item"><span class="meta-label">Time</span><span class="meta-value">30 min</span></div>
  <div class="meta-item"><span class="meta-label">Video</span><span class="meta-value"><a href="https://www.youtube.com/watch?v=DDsteHP7sFg">YouTube</a></span></div>
</div>
<div class="lesson-topics"><strong>Topics:</strong> <span class="badge badge-topic">negative-frequencies</span> <span class="badge badge-topic">complex-signals</span> <span class="badge badge-topic">fft</span> <span class="badge badge-topic">simulation</span></div>
<!-- lesson-meta:end -->

<!-- [ ![video](figs/video/03-negative-frequencies.jpg)](https://youtu.be/DDsteHP7sFg) -->


<iframe width="560" height="315" src="https://www.youtube.com/embed/DDsteHP7sFg " title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

<br>

*Yes, but why do we care? Real electrical signals are **real**, aren't they?*

Well, yes, they are. As you can verify from **Euler's identity**, 
\begin{equation}\label{eq:Euler}
 e^{i \phi} = \cos\phi + i \sin\phi
\end{equation}
 we can express the cosine of $$\phi$$ as
\begin{equation}
  \cos \phi = \frac{1}{2} (e^{i\phi} + e^{-i\phi})
\end{equation}
for any phase $$\phi$$, including $$\phi = 2\pi f t$$. That is, a real cosine wave is composed of equal parts of positive and negative frequencies:
\begin{equation}
  \cos(2\pi f t) = \frac{1}{2} ( e^{i\,2\pi f t} + e^{-i \,2\pi f t})
\end{equation}

When a software-defined radio *mixes* such a wave with a high-frequency carrier, it multiplies the cosine wave by a signal of the form $$2 e^{-i 2\pi f_0 t}$$. That produces
\begin{equation}
  2\cos(2\pi f t) e^{-i 2\pi f_0 t} = [ e^{i\,2\pi (f-f_0) t} + e^{-i \,2\pi (f+f_0) t}]
\end{equation}
The first term oscillates at the difference frequency $$f - f_0$$, and the second oscillates at the sum frequency $$f + f_0$$. For frequencies $$f$$ close to the carrier frequency $$f_0$$, the difference frequency will be *much* lower than the sum frequency. The second term oscillates at almost twice the carrier frequency. Passing the result through a **low-pass filter**, which strongly attenuates high frequencies, effectively removes the second term, leaving just $$ e^{i\,2\pi (f-f_0) t} $$, which is clearly a **complex sinusoidal signal**. Thus, the frequency shifting done by a software-defined radio necessarily generates complex signals.

## Illustrations in GNU Radio

- time sinks
- frequency sinks
- constellation plots



## Exercises

1. The Taylor series for the exponential function is
\begin{equation}\label{eq:exposeries}
  e^x = 1 + x + \frac{x^2}{2!} + \frac{x^3}{3!} + \cdots
\end{equation}
where $$3! = 3\times 2\times 1 = 6$$ and $$n! = n (n-1) (n-2) \cdots (2) (1)$$ is the factorial of $$n$$. 

    a. Using this expression, show that $$\frac{d e^x}{dx} = e^x$$, an important property of the exponential function.

    b. The Taylor series for sine and cosine are
    \begin{equation}
      \sin x = x - \frac{x^3}{3!} + \frac{x^5}{5!} - \cdots
    \end{equation}
    \begin{equation}
      \cos x = 1 - \frac{x^2}{2!} + \frac{x^4}{4!} - \cdots
    \end{equation}
    Use these three Taylor series to show Euler's identity,
    \begin{equation}
      e^{i\phi} = \cos\phi + i \sin\phi
    \end{equation}
    by substituting $$i\phi$$ for $$x$$ in the Taylor series for the exponential, Eq. \eqref{eq:exposeries}.








<!-- flowgraphs:begin -->
## Flowgraphs

[`lesson03hw1_complexPlot_Plus_Complex_Conjugate.grc`](https://github.com/esmaeelE/learnSDR/blob/main/flowgraphs/lesson03hw1_complexPlot_Plus_Complex_Conjugate.grc)

[![lesson03hw1_complexPlot_Plus_Complex_Conjugate flowgraph](figs/flow/lesson03hw1_complexPlot_Plus_Complex_Conjugate.png)](figs/flow/lesson03hw1_complexPlot_Plus_Complex_Conjugate.png)

Running: a cosine plus its complex conjugate is real:

[![lesson03hw1_complexPlot_Plus_Complex_Conjugate running](figs/run/lesson03hw1_complexPlot_Plus_Complex_Conjugate.png)](figs/run/lesson03hw1_complexPlot_Plus_Complex_Conjugate.png)

Other flowgraphs for this lesson:

- [`lesson03hw2_plots_square_triangle.grc`](https://github.com/esmaeelE/learnSDR/blob/main/flowgraphs/lesson03hw2_plots_square_triangle.grc) *(hardware)*
- [`lesson03hw3_complexPlotsMultiplyComplexExponentials.grc`](https://github.com/esmaeelE/learnSDR/blob/main/flowgraphs/lesson03hw3_complexPlotsMultiplyComplexExponentials.grc) *(hardware)*
- [`lesson03hw4_complexPlotsMultiplyCosines.grc`](https://github.com/esmaeelE/learnSDR/blob/main/flowgraphs/lesson03hw4_complexPlotsMultiplyCosines.grc) *(hardware)*
- [`lesson03hw5_complexPlotsHarmonics.grc`](https://github.com/esmaeelE/learnSDR/blob/main/flowgraphs/lesson03hw5_complexPlotsHarmonics.grc) *(hardware)*

<!-- flowgraphs:end -->

All GNURadio flowgraphs are at [https://github.com/esmaeelE/learnSDR](https://github.com/esmaeelE/learnSDR)

<!-- lesson-nav:begin -->
<nav class="lesson-nav" aria-label="Lesson navigation">
  <a class="lesson-nav-prev" href="lesson03a.md">← Lesson 3a --- Complex Numbers in Software-Defined Radio</a>
  <a class="lesson-nav-next" href="lesson04.md">Lesson 4 --- What's Inside the Software-Defined Radio? →</a>
</nav>
<!-- lesson-nav:end -->
