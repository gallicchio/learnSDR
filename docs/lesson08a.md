# Lesson 8a --- Transmit and Receive from a PlutoSDR

<iframe width="560" height="315" src="https://www.youtube.com/embed/GIdATdJi8jA" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>



<!-- lesson-meta:begin -->
<div class="lesson-meta">
  <div class="meta-item"><span class="meta-label">Status</span><span class="meta-value"><span class="badge badge-status-stable">stable</span></span></div>
  <div class="meta-item"><span class="meta-label">Difficulty</span><span class="meta-value"><span class="badge badge-difficulty-intermediate">intermediate</span></span></div>
  <div class="meta-item"><span class="meta-label">Hardware</span><span class="meta-value"><span class="badge badge-hw">pluto</span></span></div>
  <div class="meta-item"><span class="meta-label">Prereqs</span><span class="meta-value"><a href="lesson07.md">lesson07</a></span></div>
  <div class="meta-item"><span class="meta-label">Tested GR</span><span class="meta-value">3.10</span></div>
  <div class="meta-item"><span class="meta-label">Time</span><span class="meta-value">60 min</span></div>
  <div class="meta-item"><span class="meta-label">Video</span><span class="meta-value"><a href="https://www.youtube.com/watch?v=GIdATdJi8jA">YouTube</a></span></div>
</div>
<div class="lesson-topics"><strong>Topics:</strong> <span class="badge badge-topic">pluto</span> <span class="badge badge-topic">transmit</span> <span class="badge badge-topic">receive</span> <span class="badge badge-topic">iq</span> <span class="badge badge-topic">filters</span></div>
<!-- lesson-meta:end -->

In this project you will use a software-defined radio to send and receive a sine wave signal with frequency in the kilohertz range using a carrier frequency of 2.4 GHz. You will be able to control the attenuation of the transmitted signal, as well as the gain on the received signal. If the received signal is too strong, you will notice distortion of the sinusoidal oscillation in a time sink.

Besides **QT GUI Range sliders**, **QT GUI Time Sinks**, and **QT GUI Frequency Sinks**, the blocks you'll need are a **Signal Source**, **PlutoSDR Sink**, and **PlutoSDR Source**.

1. Screw in the two antennas to the Pluto's TX and RX ports, taking care not to damage the central pin of the SMA connectors. A good technique is to hold the antenna steady with one hand and gently rotate the screw until tight with the other hand. Orient the two antennas roughly parallel with each other.

2. The signal source should put out a complex cosine wave with an adjustable frequency tied to a range slider. Connect it to a time sink to visualize its output and also to the PlutoSDR sink, which will combine that signal with the carrier wave and broadcast it through the TX antenna. Label the traces in the time sink with **TX** or **transmit** so we can distinguish them from the received signal. See the parameter table below for the values to use in the PlutoSDR sink.

3. The PlutoSDR source needs to operate at the same frequency as the sink. Connect the PlutoSDR Source to a time sink and a frequency sink. Label the time sink traces with **RX** or **receive**.


## Equipment

- Analog devices ADALM-PLUTO software-defined radio ![Analog devices ADALM-PLUTO software-defined radio](figs/ADALM-Pluto.jpg)


## Parameters

| Parameter            | Value or Range                         |
| ----------------     | --------------:                        |
| sample rate          | 2.084 MS/s (`samp_rate`; the lowest rate the Pluto supports without its decimating filter) |
| tone frequency range | -100 kHz to 100 kHz, default of 50 kHz |
| RX gain              | 0 to 70, default of 64                 |
| RX gain mode         | manual                                 |
| Pluto LO frequency   | 2.4 GHz (`center_freq`)                |
| TX attenuation       | 10 dB                                  |




## Things to Explore

- How does the orientation of the two antennas affect the strength of the received signal?
- What happens when you set the tone frequency to 0? When you crank up the gain?
- If you place your hand near the Pluto, does it change the observed frequency signal?
- When the gain is high enough to cause noticeable distortion in the received signal, how do the distortions show up in the frequency plot (sink)?
- What happens if you leave the TX frequency at 2.4 GHz, but you change the Rx frequency to 2.41 GHz?







<!-- flowgraphs:begin -->
## Flowgraphs

[`lesson08a_plutoTXRX.grc`](https://github.com/esmaeelE/learnSDR/blob/main/flowgraphs/lesson08a_plutoTXRX.grc)

[![lesson08a_plutoTXRX flowgraph](figs/flow/lesson08a_plutoTXRX.png)](figs/flow/lesson08a_plutoTXRX.png)

Running: the Pluto receiving its own 50 kHz tone at 2.4 GHz; the RX gain of 64 dB is enough to clip the received signal (middle plot):

[![lesson08a_plutoTXRX running](figs/run/lesson08a_plutoTXRX.png)](figs/run/lesson08a_plutoTXRX.png)

Other flowgraphs for this lesson:

- [`lesson08_pluto915visualize.grc`](https://github.com/esmaeelE/learnSDR/blob/main/flowgraphs/lesson08_pluto915visualize.grc) *(pluto)*
- [`lesson08_Pluto_BandExplore.grc`](https://github.com/esmaeelE/learnSDR/blob/main/flowgraphs/lesson08_Pluto_BandExplore.grc) *(pluto)*
- [`lesson08_plutoTXRX.grc`](https://github.com/esmaeelE/learnSDR/blob/main/flowgraphs/lesson08_plutoTXRX.grc) --- Earlier Pluto TX/RX variant *(pluto)*

<!-- flowgraphs:end -->

All GNURadio flowgraphs are at [https://github.com/esmaeelE/learnSDR](https://github.com/esmaeelE/learnSDR)

<!-- lesson-nav:begin -->
<nav class="lesson-nav" aria-label="Lesson navigation">
  <a class="lesson-nav-prev" href="lesson07.md">← Lesson 7 --- Frequency Spectra, Fourier Transforms, and the Fast Fourier Transform (FFT)</a>
  <a class="lesson-nav-next" href="lesson08b.md">Lesson 8b --- Pluto Doppler RADAR →</a>
</nav>
<!-- lesson-nav:end -->
