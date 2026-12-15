# Learn SDR

<div class="hero">
  <strong>Hands-on software-defined radio tutorials with GNU Radio.</strong>
  <p>Build receivers, transmitters, and digital links with RTL-SDR, PlutoSDR, or simulation-only flowgraphs.</p>
  <div class="hero-actions">
    <a class="primary" href="installation.md">Get started</a>
    <a href="lesson01.md">Start Lesson 1</a>
    <a href="videos.md">Videos</a>
    <a href="https://www.youtube.com/watch?v=tj_9p_rXULM&list=PLywxmTaHNUNyKmgF70q8q3QHYIw_LFbrX&index=1">YouTube playlist</a>
  </div>
</div>

<div class="stats-grid">
  <div class="stat-card"><span class="stat-value">40</span><span class="stat-label">Lessons</span></div>
  <div class="stat-card"><span class="stat-value">25</span><span class="stat-label">Stable</span></div>
  <div class="stat-card"><span class="stat-value">15</span><span class="stat-label">Draft / Extra</span></div>
  <div class="stat-card"><span class="stat-value">80+</span><span class="stat-label">Flowgraphs</span></div>
</div>

Flowgraphs in this repository were updated and re-tested with GNU Radio 3.10 (October 2026, Ubuntu 26.04 LTS). The videos were recorded with GNU Radio 3.8 in 2021; the blocks are the same, with a few parameters moved.

<div class="quick-start-grid">
  <div class="quick-card"><h3>RTL-SDR only</h3><p>Start at <a href="lesson01.md">Lesson 1</a> and work through receive and sampling basics.</p></div>
  <div class="quick-card"><h3>RTL-SDR + PlutoSDR</h3><p>Add transmit/receive and modulation labs from <a href="lesson08a.md">Lesson 8a</a> onward.</p></div>
  <div class="quick-card"><h3>Simulation only</h3><p>Try <a href="lesson27.md">Lesson 27</a>, <a href="lesson28.md">Lesson 28</a>, <a href="lesson29.md">Lesson 29</a>, or other simulation lessons.</p></div>
  <div class="quick-card"><h3>Build and preview docs</h3><p>Run <code>mdbook serve</code> for a local preview. See <a href="installation.md">Installation</a> for SDR setup.</p></div>
</div>

<!-- lessons:begin -->
- [Installation — Install GNU Radio](installation.md)

## Core lessons

- [Lesson 1 — FM broadcast receiver with RTL-SDR](lesson01.md) (beginner, rtl-sdr)
- [Lesson 2 — Signal Generator as sine-wave transmitter and RTL-SDR receiver](lesson02.md) (beginner, rtl-sdr)
- [Lesson 3a — Complex Numbers in Software-Defined Radio](lesson03a.md) (beginner, simulation/none)
- [Lesson 3b — Negative Frequencies](lesson03b.md) (beginner, simulation/none)
- [Lesson 4 — What's Inside the Software-Defined Radio?](lesson04.md) (beginner, simulation/none)
- [Lesson 5 — On-Off Keying with Adafruit Keyfob 4-Button RF Remote Control](lesson05.md) (beginner, rtl-sdr)
- [Lesson 6 — Sampling](lesson06.md) (beginner, simulation/none)
- [Lesson 7 — Frequency Spectra, Fourier Transforms, and the Fast Fourier Transform (FFT)](lesson07.md) (beginner, simulation/none)
- [Lesson 8a — Transmit and Receive from a PlutoSDR](lesson08a.md) (intermediate, pluto)
- [Lesson 8b — Pluto Doppler RADAR](lesson08b.md) (intermediate, pluto)
- [Lesson 9 — TX from PlutoSDR, RX on RTL-SDR](lesson09.md) (intermediate, rtl-sdr, pluto)
- [Lesson 10 — On-Off Keying (OOK) from Pluto to RTL SDR](lesson10.md) (intermediate, rtl-sdr, pluto)
- [Lesson 11 — Amplitude-Shift Keying (ASK) from Pluto to SDR](lesson11.md) (intermediate, rtl-sdr, pluto)
- [Lesson 12 — Phase-Shift Keying (PSK)](lesson12.md) (intermediate, rtl-sdr, pluto)
- [Lesson 13 — Quadrature Phase Shift Keying (QPSK)](lesson13.md) (intermediate, simulation/none)
- [Lesson 14 — Pulse Shaping and Nyquist Criteria](lesson14.md) (intermediate, simulation/none)
- [Lesson 15 — Pulse Shaping Matched Filter](lesson15.md) (intermediate, simulation/none)
- [Lesson 16 — Constellation Modulator](lesson16.md) (intermediate, rtl-sdr, pluto)
- [Lesson 17 — Frequency Locked Loop (FLL)](lesson17.md) (intermediate, simulation/none)
- [Lesson 18 — Symbol Timing Recovery and Synchronization](lesson18.md) (intermediate, simulation/none)
- [Lesson 19 — Carrier Phase Synchronization with a Costas Loop](lesson19.md) (intermediate, rtl-sdr, pluto)
- [Lesson 20 — Resolving the Phase Ambiguity and Differential Encoding](lesson20.md) (intermediate, simulation/none)
- [Lesson 21 — Linear Feedback Shift Registers (LFSR)](lesson21.md) (intermediate, simulation/none)
- [Lesson 22 — GPS Gold Codes; Spread Spectrum; Code-division multiple access (CDMA)](lesson22.md) (intermediate, simulation/none)
- [Lesson 23 — GPS Reception](lesson23.md) (intermediate, rtl-sdr)

- [Extra: Spectrum Analyzer Demo with USRP B210 or X310](SpectrumDemo.md)

## Extra lessons (no videos)

Drafted in October 2026 (with AI assistance), in the same spirit as the lessons above and tested on the same hardware. They are less polished than the video lessons; corrections welcome.

- [Lesson 24 — Frequency-Shift Keying (FSK)](lesson24.md) (draft, intermediate, rtl-sdr, pluto)
- [Lesson 25 — MSK and GMSK: FSK done efficiently](lesson25.md) (draft, intermediate, rtl-sdr, pluto)
- [Lesson 26 — More bits per symbol: 8PSK and 16-QAM](lesson26.md) (draft, intermediate, rtl-sdr, pluto)
- [Lesson 27 — Noise, SNR and what the constellation tells you (simulation)](lesson27.md) (draft, intermediate, simulation/none)
- [Lesson 28 — Multipath and a simple adaptive equalizer (simulation)](lesson28.md) (draft, intermediate, simulation/none)
- [Lesson 29 — Finding packets and the phase ambiguity with a known preamble (simulation)](lesson29.md) (draft, intermediate, simulation/none)
- [Lesson 30 — OFDM: many slow carriers instead of one fast one (simulation)](lesson30.md) (draft, advanced, rtl-sdr, pluto)
- [Lesson 31 — Chirps and FMCW radar (simulation)](lesson31.md) (draft, advanced, simulation/none)
- [Lesson 32 — What a receiver sees when nothing is there: noise](lesson32.md) (draft, intermediate, pluto)
- [Lesson 33 — Two antennas, one clock: phase difference and direction](lesson33.md) (draft, advanced, b210)
- [Lesson 34 — Filters: low-pass, high-pass, band-pass, transition width and decimation (simulation)](lesson34.md) (draft, intermediate, simulation/none)
- [Lesson 35 — Correlation: slide, multiply, sum (simulation)](lesson35.md) (draft, intermediate, simulation/none)
- [Lesson 36 — Error-correcting codes: a convolutional code and the Viterbi decoder (simulation)](lesson36.md) (draft, advanced, simulation/none)
- [Lesson 37 — What is that signal? Symbol rate and carrier from nonlinearities (simulation)](lesson37.md) (draft, advanced, simulation/none)
- [Lesson 38 — A real standard: DVB-S2, the satellite-TV waveform, from Pluto to RTL-SDR](lesson38.md) (draft, advanced, rtl-sdr, pluto)

<!-- lessons:end -->


<!---
These lessons were planned, but have not yet been made:
- Lesson 21 --- Full PSK or QPSK modem with carrier and timing recovery
- Lesson 22 --- Example of decoding some widely-available PSK or QPSK signal from a satellite or something.
- Lesson 23 --- Pluto transmit QPSK DVB-S2
- Lesson 24 --- Multipath and Equalization (skip for GNUradio 3.8 because everything changes in 3.9)
- Lesson 25 --- Orthogonal Frequency-Division Multiplexing (OFDM) and cyclic prefix
- Lesson 26 --- Frequency Shift Keying (FSK) Pluto to RTL-SDR. Pagers: POCSAG as 2FSK and FLEX as 4FSK
- Lesson 27 --- Minimum-Shift Keying (MSK) and Gaussian-MSK (GMSK). ACARS, AIS, GSM 2G
- Lesson 28 --- Noise: source of physics RF nosise; mathematically-generated white gaussian; spectral density
- Lesson 29 --- Filtering LPF, HPF, BPF. Transition sharpness vs processing power. Multirate.
- Lesson 30 --- Correlation; sliding, multiplying, and summing; noise correlation is delta; efficient FFT; Barker codes
- Lesson 31 --- Chirps in radar and LoRa
- Lesson 35 --- MIMO Phased array of 2 antennas into a B210
- Lesson 36 --- Direction Finding; concepts and relative phase
- Lesson 37 --- MUSIC as a subspace method for direction finding
- Lesson 38 --- Error correction; Scrambler and interleaver; simple parity, CRC, FEC, Reed–Solomon, Viterbi decoder, Turbo codes, LDPC
- Lesson 39 --- Encryption
- Lesson 40 --- Whole system design
- Lesson 41 --- Sniffing to determine modulation and coding--autocorrelation and higher correlations
- Lesson 42 --- Radio astronomy: 21cm, solar, other easy things
- Lesson 43 --- Radio interferometer and the relationship between interferometry and beam forming
-->

# References

### Software Defined Radio (SDR) and Digital Communications Books:

- [Chaudhari; Wireless Communications from the Ground Up: An SDR Perspective](https://www.addall.com/New/NewCompare.cgi?isbn=9781729732236) -- The book I first used to understand tricky things like timing synchronization. Lots of pictures and intuition. Explains GNUradio blocks. I wish he wouldn’t avoid complex numbers, because it makes many things messy and opaque with lots of trig identities.
- [Rice; Digital Communications: A Discrete-Time Approach](https://www.amazon.com/Digital-Communications-Discrete-Time-Michael-Rice/dp/B08GVGCKCC) -- The second good book I read on this topic. A bit more mathy than Chaudhari, but great explanations. Introduces and uses complex notation. Many of my lessons are inspired by this book, including Symbol Timing Recovery and Carrier Phase Synchronization.
- [Collins et al; Software-Defined Radio for Engineers](https://www.analog.com/en/education/education-library/software-defined-radio-for-engineers.html) A free PDF from Analog Devices. Uses Pluto as an example, which is good, but isn’t always as well written as the above.
- [Proakis; Digital Communications 5th Edition](https://www.addall.com/New/NewCompare.cgi?isbn=0072957166) Advanced and very mathy; proves optimality under certain conditions; only book here to really talk about FSK, MSK, GMSK and code-division multiple access (CDMA) with pseudo-random streams.
- PySDR: A Guide to SDR and DSP using Python (online book) <https://pysdr.org/> Very good if you want to go to python directly without the live visual GNURadio flowgraphs.

### Digital Signal Processing DSP Books

This topic includes sampling, noise, FIR filters, correlation and convolution, quadrature (complex) signals, and all Fourier techniques DFT, FFT.

- [Smith; Scientist & Engineer's Guide to Digital Signal Processing](https://www.analog.com/en/education/education-library/scientist_engineers_guide.html#) -- online and in print. A very concrete start. My only criticism is that I wish he’d introduce complex numbers earlier.
- [Lyons; Understanding DSP](https://www.addall.com/New/NewCompare.cgi?isbn=0137027419) -- another good self-study book with lots of figures.
- [Oppenheim and Schafer; Discrete-Time Signal Processing](https://www.addall.com/New/NewCompare.cgi?isbn=0131988425) -- the standard textbook. Assumes more background and introduces mathy things like z-transforms too early, at least for our applications.
- Learning DSP Illustrated: <https://dspillustrations.com/> Lots of little python examples with plots. Confusing organization, popups, and ads.

### Global Satellite Navigation Systems (GNSS) and GPS Books:

- [Borre et al; A Software-Defined GPS and Galileo Receiver](https://www.ocf.berkeley.edu/~marsy/resources/gnss/A%20Software-Defined%20GPS%20and%20Galileo%20Receiver.pdf) -- where I started. Talks about acquisition through Fourier correlation and feedback-loop tracking.
- [Tsui; Fundamentals of GPS Receivers A Software Approach](https://www.addall.com/New/NewCompare.cgi?isbn=9780471706472) -- I think this is the second thing I read.


# Hardware

- [RTL-SDR v3 or v4 with Dipole Antenna Kit](https://www.rtl-sdr.com/buy-rtl-sdr-dvb-t-dongles/) (~$55) --- This is used from lesson 1 and used as the receiver in lessons where we have a seperate transmitter.
- [Pluto SDR from Analog Devices (ADALM-PLUTO)](https://www.analog.com/en/resources/evaluation-hardware-and-software/evaluation-boards-kits/adalm-pluto.html) (~230) --- You can buy these from [Digikey](https://www.digikey.com/en/products/detail/analog-devices-inc/ADALM-PLUTO/6624230), [Mouser](https://www.mouser.com/c/?q=ADALM-PLUTO), or [Newark](https://www.newark.com/analog-devices/adalm-pluto/learning-module-plutosdr-3-8ghz/dp/49AK8158). This is for transmitting, starting in [Lesson 8](lesson08a.md). It's a great little platform that runs embedded Linux and uses basically the same chip as the USRP B200 and B210. I haven't tried clones that are sold on eBay or AliExpress.
- [Adafruit Keyfob 4-Button RF Remote Control](https://www.adafruit.com/product/1095) ($7) --- Any similar RF remote would work, as long as you know its transmit frequency. This is used only briefly in Lesson 5.
- [GPS Antenna with SMA](https://www.amazon.com/s?k=gps+active+antenna+sma) ($9) --- For [Lesson 23](lesson23.md). These contain an amplifier, which is powered by 3V to 5V going up the cable. The RTL-SDR can be configured to provide this voltage. The ~1.5 GHz signal comes back down to the RTL-SDR.

# Contact

I'm [Jason Gallicchio](https://www.hmc.edu/physics/faculty-staff/gallicchio/). Email me at [jason@hmc.edu](mailto:jason@hmc.edu).
