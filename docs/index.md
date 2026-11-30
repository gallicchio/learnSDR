# Learn SDR

<div class="hero">
  <strong>Hands-on Software-Defined Radio tutorials with GNU Radio.</strong>
  <p>Build receivers, transmitters, and digital communication systems using RTL-SDR, PlutoSDR, and simulation flowgraphs.</p>
  <div class="hero-actions">
    <a class="primary" href="installation.md">Get Started</a>
    <a href="lesson01.md">Start Lesson 1</a>
    <a href="https://www.youtube.com/watch?v=tj_9p_rXULM&list=PLywxmTaHNUNyKmgF70q8q3QHYIw_LFbrX&index=1">YouTube Playlist</a>
    <a href="https://github.com/esmaeelE/learnSDR">GitHub</a>
  </div>
</div>

<div class="stats-grid">
  <div class="stat-card"><span class="stat-value">40</span><span class="stat-label">Lessons</span></div>
  <div class="stat-card"><span class="stat-value">25</span><span class="stat-label">Stable</span></div>
  <div class="stat-card"><span class="stat-value">15</span><span class="stat-label">Draft / Extra</span></div>
  <div class="stat-card"><span class="stat-value">80+</span><span class="stat-label">Flowgraphs</span></div>
</div>

The flowgraphs in the repository have been updated and re-tested with GNU Radio 3.10 (October 2026, Ubuntu 26.04 LTS). The videos were recorded with GNU Radio 3.8 in 2021. The blocks look the same, only a few parameters moved around.

<div class="quick-start-grid">
  <div class="quick-card"><h3>RTL-SDR only</h3><p>Start with <a href="lesson01.md">Lesson 1</a> and continue through receive/sampling basics.</p></div>
  <div class="quick-card"><h3>RTL-SDR + PlutoSDR</h3><p>Add transmit/receive and modulation labs from <a href="lesson08a.md">Lesson 8a</a> onward.</p></div>
  <div class="quick-card"><h3>Simulation / no hardware</h3><p>Try <a href="lesson27.md">Lesson 27</a>, <a href="lesson28.md">Lesson 28</a>, <a href="lesson29.md">Lesson 29</a>, and other simulation lessons.</p></div>
  <div class="quick-card"><h3>Build & run docs</h3><p>Use <code>mdbook serve</code> for local preview. See <a href="installation.md">Installation</a> for SDR setup.</p></div>
  <div class="quick-card"><h3>Project status</h3><p>Track lesson coverage, draft status, and quality checks on the <a href="dashboard.md">Dashboard</a>.</p></div>
</div>

<!-- lessons:begin -->
- [Installation --- Instructions for installing GNURadio](installation.md)

## Core lessons

<div class="lesson-table-wrap">
<table class="lesson-table">
<thead><tr><th>Lesson</th><th>Status</th><th>Difficulty</th><th>Hardware</th><th>Video</th></tr></thead>
<tbody>
<tr><td><a href="lesson01.md">Lesson 1 --- FM broadcast receiver with RTL-SDR</a></td><td><span class="badge badge-status-stable">stable</span></td><td><span class="badge badge-difficulty-beginner">beginner</span></td><td><span class="badge badge-hw">rtl-sdr</span></td><td><a href="https://www.youtube.com/watch?v=tj_9p_rXULM">YouTube</a></td></tr>
<tr><td><a href="lesson02.md">Lesson 2 --- Signal Generator as sine-wave transmitter and RTL-SDR receiver</a></td><td><span class="badge badge-status-stable">stable</span></td><td><span class="badge badge-difficulty-beginner">beginner</span></td><td><span class="badge badge-hw">rtl-sdr</span></td><td><a href="https://www.youtube.com/watch?v=bV4oJTPlAeQ">YouTube</a></td></tr>
<tr><td><a href="lesson03a.md">Lesson 3a --- Complex Numbers in Software-Defined Radio</a></td><td><span class="badge badge-status-stable">stable</span></td><td><span class="badge badge-difficulty-beginner">beginner</span></td><td><span class="meta-muted">simulation/none</span></td><td><a href="https://www.youtube.com/watch?v=2BhuW1stMYo">YouTube</a></td></tr>
<tr><td><a href="lesson03b.md">Lesson 3b --- Negative Frequencies</a></td><td><span class="badge badge-status-stable">stable</span></td><td><span class="badge badge-difficulty-beginner">beginner</span></td><td><span class="meta-muted">simulation/none</span></td><td><a href="https://www.youtube.com/watch?v=DDsteHP7sFg">YouTube</a></td></tr>
<tr><td><a href="lesson04.md">Lesson 4 --- What's Inside the Software-Defined Radio?</a></td><td><span class="badge badge-status-stable">stable</span></td><td><span class="badge badge-difficulty-beginner">beginner</span></td><td><span class="meta-muted">simulation/none</span></td><td><a href="https://www.youtube.com/watch?v=O09DTlp_UAw">YouTube</a></td></tr>
<tr><td><a href="lesson05.md">Lesson 5 --- On-Off Keying with Adafruit Keyfob 4-Button RF Remote Control</a></td><td><span class="badge badge-status-stable">stable</span></td><td><span class="badge badge-difficulty-beginner">beginner</span></td><td><span class="badge badge-hw">rtl-sdr</span></td><td><a href="https://www.youtube.com/watch?v=b6tmHRZhBKQ">YouTube</a></td></tr>
<tr><td><a href="lesson06.md">Lesson 6 --- Sampling</a></td><td><span class="badge badge-status-stable">stable</span></td><td><span class="badge badge-difficulty-beginner">beginner</span></td><td><span class="meta-muted">simulation/none</span></td><td><a href="https://www.youtube.com/watch?v=gVd9JG8JaCQ">YouTube</a></td></tr>
<tr><td><a href="lesson07.md">Lesson 7 --- Frequency Spectra, Fourier Transforms, and the Fast Fourier Transform (FFT)</a></td><td><span class="badge badge-status-stable">stable</span></td><td><span class="badge badge-difficulty-beginner">beginner</span></td><td><span class="meta-muted">simulation/none</span></td><td><a href="https://www.youtube.com/watch?v=lHkcjLzc208">YouTube</a></td></tr>
<tr><td><a href="lesson08a.md">Lesson 8a --- Transmit and Receive from a PlutoSDR</a></td><td><span class="badge badge-status-stable">stable</span></td><td><span class="badge badge-difficulty-intermediate">intermediate</span></td><td><span class="badge badge-hw">pluto</span></td><td><a href="https://www.youtube.com/watch?v=GIdATdJi8jA">YouTube</a></td></tr>
<tr><td><a href="lesson08b.md">Lesson 8b --- Pluto Doppler RADAR</a></td><td><span class="badge badge-status-stable">stable</span></td><td><span class="badge badge-difficulty-intermediate">intermediate</span></td><td><span class="badge badge-hw">pluto</span></td><td><a href="https://www.youtube.com/watch?v=ODU-PvH1_Hg">YouTube</a></td></tr>
<tr><td><a href="lesson09.md">Lesson 9 --- TX from PlutoSDR, RX on RTL-SDR</a></td><td><span class="badge badge-status-stable">stable</span></td><td><span class="badge badge-difficulty-intermediate">intermediate</span></td><td><span class="badge badge-hw">rtl-sdr</span> <span class="badge badge-hw">pluto</span></td><td><a href="https://www.youtube.com/watch?v=eyZUqw49Plw">YouTube</a></td></tr>
<tr><td><a href="lesson10.md">Lesson 10 --- On-Off Keying (OOK) from Pluto to RTL SDR</a></td><td><span class="badge badge-status-stable">stable</span></td><td><span class="badge badge-difficulty-intermediate">intermediate</span></td><td><span class="badge badge-hw">rtl-sdr</span> <span class="badge badge-hw">pluto</span></td><td><a href="https://www.youtube.com/watch?v=bzR7VfjtZyo">YouTube</a></td></tr>
<tr><td><a href="lesson11.md">Lesson 11 --- Amplitude-Shift Keying (ASK) from Pluto to SDR</a></td><td><span class="badge badge-status-stable">stable</span></td><td><span class="badge badge-difficulty-intermediate">intermediate</span></td><td><span class="badge badge-hw">rtl-sdr</span> <span class="badge badge-hw">pluto</span></td><td><a href="https://www.youtube.com/watch?v=PJnSFtk_pl4">YouTube</a></td></tr>
<tr><td><a href="lesson12.md">Lesson 12 --- Phase-Shift Keying (PSK)</a></td><td><span class="badge badge-status-stable">stable</span></td><td><span class="badge badge-difficulty-intermediate">intermediate</span></td><td><span class="badge badge-hw">rtl-sdr</span> <span class="badge badge-hw">pluto</span></td><td><a href="https://www.youtube.com/watch?v=EHQcuFuQA5w">YouTube</a></td></tr>
<tr><td><a href="lesson13.md">Lesson 13 --- Quadrature Phase Shift Keying (QPSK)</a></td><td><span class="badge badge-status-stable">stable</span></td><td><span class="badge badge-difficulty-intermediate">intermediate</span></td><td><span class="meta-muted">simulation/none</span></td><td><a href="https://www.youtube.com/watch?v=4jWEMJdNZqE">YouTube</a></td></tr>
<tr><td><a href="lesson14.md">Lesson 14 --- Pulse Shaping and Nyquist Criteria</a></td><td><span class="badge badge-status-stable">stable</span></td><td><span class="badge badge-difficulty-intermediate">intermediate</span></td><td><span class="meta-muted">simulation/none</span></td><td><a href="https://www.youtube.com/watch?v=JpDVCwJWnHs">YouTube</a></td></tr>
<tr><td><a href="lesson15.md">Lesson 15 --- Pulse Shaping Matched Filter</a></td><td><span class="badge badge-status-stable">stable</span></td><td><span class="badge badge-difficulty-intermediate">intermediate</span></td><td><span class="meta-muted">simulation/none</span></td><td><a href="https://www.youtube.com/watch?v=JeW1HfTGnEE">YouTube</a></td></tr>
<tr><td><a href="lesson16.md">Lesson 16 --- Constellation Modulator</a></td><td><span class="badge badge-status-stable">stable</span></td><td><span class="badge badge-difficulty-intermediate">intermediate</span></td><td><span class="badge badge-hw">rtl-sdr</span> <span class="badge badge-hw">pluto</span></td><td><a href="https://www.youtube.com/watch?v=91veeuSU_IQ">YouTube</a></td></tr>
<tr><td><a href="lesson17.md">Lesson 17 --- Frequency Locked Loop (FLL)</a></td><td><span class="badge badge-status-stable">stable</span></td><td><span class="badge badge-difficulty-intermediate">intermediate</span></td><td><span class="meta-muted">simulation/none</span></td><td><a href="https://www.youtube.com/watch?v=jJHnJtcKW0M">YouTube</a></td></tr>
<tr><td><a href="lesson18.md">Lesson 18 --- Symbol Timing Recovery and Synchronization</a></td><td><span class="badge badge-status-stable">stable</span></td><td><span class="badge badge-difficulty-intermediate">intermediate</span></td><td><span class="meta-muted">simulation/none</span></td><td><a href="https://www.youtube.com/watch?v=jag3btxSsig">YouTube</a></td></tr>
<tr><td><a href="lesson19.md">Lesson 19 --- Carrier Phase Synchronization with a Costas Loop</a></td><td><span class="badge badge-status-stable">stable</span></td><td><span class="badge badge-difficulty-intermediate">intermediate</span></td><td><span class="badge badge-hw">rtl-sdr</span> <span class="badge badge-hw">pluto</span></td><td><a href="https://www.youtube.com/watch?v=iUA4dRZww90">YouTube</a></td></tr>
<tr><td><a href="lesson20.md">Lesson 20 --- Resolving the Phase Ambiguity and Differential Encoding</a></td><td><span class="badge badge-status-stable">stable</span></td><td><span class="badge badge-difficulty-intermediate">intermediate</span></td><td><span class="meta-muted">simulation/none</span></td><td><a href="https://www.youtube.com/watch?v=8uWNQCWeU0I">YouTube</a></td></tr>
<tr><td><a href="lesson21.md">Lesson 21 --- Linear Feedback Shift Registers (LFSR)</a></td><td><span class="badge badge-status-stable">stable</span></td><td><span class="badge badge-difficulty-intermediate">intermediate</span></td><td><span class="meta-muted">simulation/none</span></td><td><a href="https://www.youtube.com/watch?v=SVyTSfeO2do">YouTube</a></td></tr>
<tr><td><a href="lesson22.md">Lesson 22 --- GPS Gold Codes; Spread Spectrum; Code-division multiple access (CDMA)</a></td><td><span class="badge badge-status-stable">stable</span></td><td><span class="badge badge-difficulty-intermediate">intermediate</span></td><td><span class="meta-muted">simulation/none</span></td><td><a href="https://www.youtube.com/watch?v=y09QMomxWYo">YouTube</a></td></tr>
<tr><td><a href="lesson23.md">Lesson 23 --- GPS Reception</a></td><td><span class="badge badge-status-stable">stable</span></td><td><span class="badge badge-difficulty-intermediate">intermediate</span></td><td><span class="badge badge-hw">rtl-sdr</span></td><td><a href="https://www.youtube.com/watch?v=4YO1XSVMtqI">YouTube</a></td></tr>
</tbody></table></div>

- [Extra: Spectrum Analyzer Demo with USRP B210 or X310](SpectrumDemo.md)

## Extra lessons (no videos)

These were drafted in October 2026 with the help of an AI assistant, in the spirit of the lessons above, and tested on the same hardware. They are less polished than the video lessons; corrections are welcome.

<div class="lesson-table-wrap">
<table class="lesson-table">
<thead><tr><th>Lesson</th><th>Status</th><th>Difficulty</th><th>Hardware</th><th>Video</th></tr></thead>
<tbody>
<tr><td><a href="lesson24.md">Lesson 24 --- Frequency-Shift Keying (FSK)</a></td><td><span class="badge badge-status-draft">draft</span></td><td><span class="badge badge-difficulty-intermediate">intermediate</span></td><td><span class="badge badge-hw">rtl-sdr</span> <span class="badge badge-hw">pluto</span></td><td><span class="meta-muted">—</span></td></tr>
<tr><td><a href="lesson25.md">Lesson 25 --- MSK and GMSK: FSK done efficiently</a></td><td><span class="badge badge-status-draft">draft</span></td><td><span class="badge badge-difficulty-intermediate">intermediate</span></td><td><span class="badge badge-hw">rtl-sdr</span> <span class="badge badge-hw">pluto</span></td><td><span class="meta-muted">—</span></td></tr>
<tr><td><a href="lesson26.md">Lesson 26 --- More bits per symbol: 8PSK and 16-QAM</a></td><td><span class="badge badge-status-draft">draft</span></td><td><span class="badge badge-difficulty-intermediate">intermediate</span></td><td><span class="badge badge-hw">rtl-sdr</span> <span class="badge badge-hw">pluto</span></td><td><span class="meta-muted">—</span></td></tr>
<tr><td><a href="lesson27.md">Lesson 27 --- Noise, SNR and what the constellation tells you (simulation)</a></td><td><span class="badge badge-status-draft">draft</span></td><td><span class="badge badge-difficulty-intermediate">intermediate</span></td><td><span class="meta-muted">simulation/none</span></td><td><span class="meta-muted">—</span></td></tr>
<tr><td><a href="lesson28.md">Lesson 28 --- Multipath and a simple adaptive equalizer (simulation)</a></td><td><span class="badge badge-status-draft">draft</span></td><td><span class="badge badge-difficulty-intermediate">intermediate</span></td><td><span class="meta-muted">simulation/none</span></td><td><span class="meta-muted">—</span></td></tr>
<tr><td><a href="lesson29.md">Lesson 29 --- Finding packets and the phase ambiguity with a known preamble (simulation)</a></td><td><span class="badge badge-status-draft">draft</span></td><td><span class="badge badge-difficulty-intermediate">intermediate</span></td><td><span class="meta-muted">simulation/none</span></td><td><span class="meta-muted">—</span></td></tr>
<tr><td><a href="lesson30.md">Lesson 30 --- OFDM: many slow carriers instead of one fast one (simulation)</a></td><td><span class="badge badge-status-draft">draft</span></td><td><span class="badge badge-difficulty-advanced">advanced</span></td><td><span class="badge badge-hw">rtl-sdr</span> <span class="badge badge-hw">pluto</span></td><td><span class="meta-muted">—</span></td></tr>
<tr><td><a href="lesson31.md">Lesson 31 --- Chirps and FMCW radar (simulation)</a></td><td><span class="badge badge-status-draft">draft</span></td><td><span class="badge badge-difficulty-advanced">advanced</span></td><td><span class="meta-muted">simulation/none</span></td><td><span class="meta-muted">—</span></td></tr>
<tr><td><a href="lesson32.md">Lesson 32 --- What a receiver sees when nothing is there: noise</a></td><td><span class="badge badge-status-draft">draft</span></td><td><span class="badge badge-difficulty-intermediate">intermediate</span></td><td><span class="badge badge-hw">pluto</span></td><td><span class="meta-muted">—</span></td></tr>
<tr><td><a href="lesson33.md">Lesson 33 --- Two antennas, one clock: phase difference and direction</a></td><td><span class="badge badge-status-draft">draft</span></td><td><span class="badge badge-difficulty-advanced">advanced</span></td><td><span class="badge badge-hw">b210</span></td><td><span class="meta-muted">—</span></td></tr>
<tr><td><a href="lesson34.md">Lesson 34 --- Filters: low-pass, high-pass, band-pass, transition width and decimation (simulation)</a></td><td><span class="badge badge-status-draft">draft</span></td><td><span class="badge badge-difficulty-intermediate">intermediate</span></td><td><span class="meta-muted">simulation/none</span></td><td><span class="meta-muted">—</span></td></tr>
<tr><td><a href="lesson35.md">Lesson 35 --- Correlation: slide, multiply, sum (simulation)</a></td><td><span class="badge badge-status-draft">draft</span></td><td><span class="badge badge-difficulty-intermediate">intermediate</span></td><td><span class="meta-muted">simulation/none</span></td><td><span class="meta-muted">—</span></td></tr>
<tr><td><a href="lesson36.md">Lesson 36 --- Error-correcting codes: a convolutional code and the Viterbi decoder (simulation)</a></td><td><span class="badge badge-status-draft">draft</span></td><td><span class="badge badge-difficulty-advanced">advanced</span></td><td><span class="meta-muted">simulation/none</span></td><td><span class="meta-muted">—</span></td></tr>
<tr><td><a href="lesson37.md">Lesson 37 --- What is that signal? Symbol rate and carrier from nonlinearities (simulation)</a></td><td><span class="badge badge-status-draft">draft</span></td><td><span class="badge badge-difficulty-advanced">advanced</span></td><td><span class="meta-muted">simulation/none</span></td><td><span class="meta-muted">—</span></td></tr>
<tr><td><a href="lesson38.md">Lesson 38 --- A real standard: DVB-S2, the satellite-TV waveform, from Pluto to RTL-SDR</a></td><td><span class="badge badge-status-draft">draft</span></td><td><span class="badge badge-difficulty-advanced">advanced</span></td><td><span class="badge badge-hw">rtl-sdr</span> <span class="badge badge-hw">pluto</span></td><td><span class="meta-muted">—</span></td></tr>
</tbody></table></div>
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
