# learnSDR — Project Analysis and Redesign Notes

> Analysis-based document; updated after mdBook conversion/cleanup.
> Date: 2026-11-25 (updated)

## Project Analysis

### Overview

**learnSDR** is an educational Software-Defined Radio curriculum built around **GNU Radio Companion (GRC)** flowgraphs and an **mdBook** documentation site. It teaches SDR/DSP/digital communications through hands-on lessons, progressing from FM reception to modulation, synchronization, GPS, OFDM, FEC, and DVB-S2.

- **Purpose**: “Lessons to learn about Software Defined Radios (SDR) through GNUradio.” (`README.md`)
- **Published site**: `https://gallicchio.github.io/learnSDR/` (`README.md`, `docs/index.md`)
- **License**: MIT, Copyright 2021-2022 Jason Gallicchio and Peter Saeta (`LICENSE`)
- **Git state in workspace**: `main`, origin `git@github.com:esmaeelE/learnSDR.git`; content/links still reference upstream `gallicchio/learnSDR`.

### Repository Structure

| Area | Purpose | Notes |
|---|---|---|
| `flowgraphs/` | GNU Radio Companion flowgraphs | ~80 `.grc` files and `GPScacodes.py`; primary runnable artifacts. |
| `docs/` | mdBook lesson/site content | `index.md`, `installation.md`, `concepts.md`, `lesson01.md`-`lesson38.md`, `SpectrumDemo.md`, `SUMMARY.md`, figs, PDFs. |
| `docs/figs/flow/` | Flowgraph screenshots | 38 files. |
| `docs/figs/run/` | Runtime/output screenshots | 43 files. |
| `flowgraphs/GPScacodes.py` | GPS C/A code data | 32 `cacodeNN` arrays of ±1 chips; explicitly unignored by `.gitignore`. |
| `notebooks/SpectrumDemo.ipynb` | Spectrum analyzer demo notebook | Related to `docs/SpectrumDemo.md`. |
| `book.toml` | mdBook configuration | `src = "docs"`, MathJax enabled, build output in `book/` (gitignored). |
| `.gitignore` | Artifact exclusions | Ignores `*.py` except `flowgraphs/GPScacodes.py`, `*.pdf`, caches, editor/old dirs, `/book/`. |

No build system, package manifest, CI workflow, or automated test suite is present. The repo is content/instructional rather than a packaged application.

### Tech Stack and Toolchain

- **GNU Radio 3.10**: Flowgraphs were last tested on GR 3.10.12 / Ubuntu 26.04 LTS (Oct 2026 notes in docs). Videos were recorded with GR 3.8; 3.8 `.grc` format is not compatible.
- **GRC format**: YAML-like `.grc` with `generate_options: qt_gui`, `generator_class_name: PythonQtGuiGenerator`, `generator_module: gnuradio.grc.workflows.python_qt_gui` (e.g., `lesson01b_RTL_SDR_FM.grc`). GRC generates `.py` beside `.grc`; generated `.py` is gitignored.
- **Docs site**: mdBook (`book.toml`, `docs/SUMMARY.md`) with MathJax enabled; build via `mdbook build` / `mdbook serve`.
- **Hardware/software dependencies** (`docs/installation.md`): `gr-osmosdr`/RTL-SDR drivers for RTL-SDR, `gr-iio`/`libiio` for PlutoSDR, `uhd` for USRP B210.

### Content Architecture

#### Lesson progression

- **Lessons 1-23 + SpectrumDemo**: Core video-backed curriculum. Covers FM/SDR basics, complex numbers, sampling, FFT, Pluto TX/RX, Doppler radar, OOK/ASK/PSK/QPSK, pulse shaping, constellation, FLL/symbol sync/Costas loop, phase ambiguity/differential encoding, LFSR/Gold codes, and GPS reception.
- **Lessons 24-38**: “Extra lessons without videos”, drafted Oct 2026 with AI assistance and tested on RTL-SDR/PlutoSDR/B210; explicitly marked less polished. Covers FSK/4-FSK, MSK/GMSK, 8PSK/16-QAM, noise/SNR, multipath/equalizer, preamble/packets, OFDM, chirp/FMCW, noise floor, B210 two-antenna phase, filters, correlation, convolutional/Viterbi FEC, signal identification, and DVB-S2.

#### Lesson document pattern

Docs follow a consistent pattern: title, optional YouTube embed, theory/operation notes, “Things to try/explore”, and a `<!-- flowgraphs:begin --> ... <!-- flowgraphs:end -->` block linking `.grc` files and `figs/flow`/`figs/run` images. Examples: `docs/lesson01.md`, `docs/lesson08a.md`, `docs/lesson24.md`.

#### Flowgraph signals

- **30** `.grc` files reference `pluto`, **36** reference `rtl`, **1** references `uhd` - reflecting the main hardware split.
- Naming encodes lesson/topic/variant (`hw`, `old`, `simplified`, `visualize`, `Pluto_to_RTL`, etc.), giving traceability but leaving historical/alternate variants in-tree.

### Key Files / Notable Details

- **`flowgraphs/GPScacodes.py`**: Large static GPS C/A code dataset (`cacode01`-`cacode32`, 1023-chip +/-1 sequences). Used by GPS lessons (21-23). Only tracked Python source.
- **`docs/concepts.md`**: Math/DSP/GNU Radio reference with MathJax; covers Fourier/complex/polar, dB, filters, and block types.
- **`docs/installation.md`**: Current install/troubleshooting guide for Ubuntu, Windows/radioconda, macOS; includes common issues (RTL DVB-T driver claim, PLL warning, Pluto TX powerdown quirk, FFT power-of-two).
- **`book.toml` / `docs/SUMMARY.md`**: mdBook configuration and navigation; MathJax enabled for equations.

### Git / Evolution

Recent history indicates modernization and expansion:

1. `702eace` - Update flowgraphs for GNU Radio 3.10, fix sync-loop settings, refresh docs.
2. `f7e9c89` - Add Lessons 24-33 (no videos).
3. `ad1607f` - Add Lessons 34-38 and over-the-air OFDM/4-FSK variants.
4. `51ec49f` - Minor updates before pushing 2026 versions.

### Observations / Risks

- **Remote/link identity mismatch**: Git origin is `esmaeelE/learnSDR`, but README/docs/site links target `gallicchio/learnSDR`. Fine for a fork, but confusing for publishing/contribution.
- **Legacy docs cleanup (partially addressed)**: `install_software.txt`, Jekyll config/layout files, and stale `docs/README.md` were removed during mdBook conversion; `docs/installation.md` is now the primary install doc. Keep monitoring for remaining stale references.
- **Generated-artifact policy**: `.gitignore` excludes `*.py` and `*.pdf`; generated Python is expected but not tracked. Some binaries/PDFs are present in docs.
- **Content maturity split**: Lessons 1-23 are polished/video-backed; 24-38 are AI-drafted and less polished. Useful, but should be clearly treated as draft-quality.
- **Hardware/environment dependence**: Many flowgraphs require SDR hardware/drivers; static inspection is possible without hardware, but runtime validation is limited.
- **No automated validation**: No CI checks for broken links, missing figure references, GRC load/generate sanity, or metadata consistency.

## Improvement and Redesign Suggestions

### High-Impact Improvements

#### 1. Establish a single source of truth
- **Problem**: Repo origin and published links differ (`esmaeelE/learnSDR` vs `gallicchio/learnSDR`), and some docs may still carry legacy assumptions.
- **Suggestion**: Keep `docs/installation.md` canonical, add a clear canonical/upstream repo note in `README.md`, and add `CONTRIBUTING.md` for lesson/file conventions.
- **Why**: Reduces onboarding/contribution confusion and prevents documentation drift.

#### 2. Add curriculum metadata and lesson index
- **Problem**: Prerequisites, hardware, outcomes, difficulty, and status are implicit.
- **Suggestion**: Add structured metadata (front matter or `lessons.yaml`) with `id`, `title`, `status`, `prereqs`, `hardware`, `grc_files`, `video`, `topics`, `last_tested_gr`, `estimated_time`.
- **Why**: Makes the repo navigable as a curriculum and enables filtering by hardware/simulation track.

#### 3. Separate stable and draft content
- **Problem**: AI-drafted lessons 24-38 sit alongside polished 1-23 without strong status signaling beyond index text.
- **Suggestion**: Add visible status badges/banners and a promotion checklist for drafts. Optionally isolate drafts while preserving links.
- **Why**: Sets expectations and protects trust in core lessons.

### Repository / Structure Redesign

#### 4. Reorganize by lesson/module
- **Current**: Root-level `lesson*.grc`, docs in `docs/`, figures in `docs/figs/flow|run`, shared data at root.
- **Suggested structure**:
  ```text
  lessons/
    01-fm-broadcast/
      README.md
      flowgraphs/
      assets/flow/
      assets/run/
      data/
  shared/
    data/
    grc/
  docs/
  tools/
  ```
- **Why**: Co-locates lesson artifacts and scales better. Tradeoff: migration requires redirects/aliases for existing URLs.

#### 5. Normalize naming conventions
- **Problem**: Variant naming is inconsistent (`lesson08a`, `lesson24b`, `hw`, `old`, `simplified`, `_end_of_video`).
- **Suggestion**: Use `lessonNN-topic-variant.grc` with a controlled vocabulary (`sim`, `hw`, `pluto-rtl`, `b210`, `legacy`); put readable titles in metadata.
- **Why**: Improves discoverability and scriptability.

### Docs / Site UX Redesign

#### 6. Create guided learning paths
- **Problem**: Index is a long list; hardware/prereq constraints are not obvious.
- **Suggestion**: Add “Start here”, prerequisite map, and tracks: simulation-only, RTL-SDR, RTL+Pluto, B210/USRP, advanced/GPS/DVB-S2. Include dependency graph.
- **Why**: Helps learners pick viable paths.

#### 7. Standardize lesson page template
- **Problem**: Lesson depth/format varies; flowgraph sections are manually maintained.
- **Suggestion**: Template: objective, background, prerequisites, required hardware, flowgraph walkthrough, key parameters, expected observations, troubleshooting, exercises, further reading. Auto-generate flowgraph image/link blocks.
- **Why**: Consistent pedagogy and less documentation drift.

#### 8. Modernize documentation platform (optional)
- **Option A (low change)**: Keep Jekyll; add search, sidebar nav, status badges, better mobile layout, link checking.
- **Option B (larger redesign)**: Move to MkDocs Material/Docusaurus/Sphinx for search, nav, versioning, admonitions, tabbed instructions, generated indexes.
- **Why**: Better UX and maintainability as curriculum grows.

### Flowgraph / Technical Quality

#### 9. Make flowgraphs reproducible and testable
- **Problem**: No CI validation; hardware-dependent behavior is hard to verify.
- **Suggestion**: Add headless checks: GRC load/generate smoke tests, deprecated block linting, asset reference validation. Use recorded IQ captures or deterministic simulation substitutes for hardware lessons.
- **Why**: Catches GR upgrade breakage and makes contributions safer.

#### 10. Provide simulation-first counterparts
- **Problem**: Many lessons require physical SDR hardware.
- **Suggestion**: Add `*_sim.grc` or channel-model simulation variants for key hardware lessons; label simulation vs over-the-air clearly.
- **Why**: Improves accessibility and enables CI.

#### 11. Pin the environment
- **Problem**: No pinned/reproducible environment definition.
- **Suggestion**: Provide container/devcontainer or radioconda/conda-lock environment, compatibility matrix, and smoke-test script.
- **Why**: SDR stacks are sensitive to OS/driver/GNU Radio version differences.

### Content / Code Quality

#### 12. Clean up data/code assets
- **Problem**: `flowgraphs/GPScacodes.py` is a large static dataset with no provenance/checks.
- **Suggestion**: Move to `shared/data/` as Python/JSON/NPY with loader and verification tests (length 1023, ±1 values, known PRN sanity checks). Document provenance.
- **Why**: Clarifies reuse and prevents silent data issues.

#### 13. Improve binary/generated asset hygiene
- **Problem**: `.gitignore` excludes `*.py` and `*.pdf`, but binaries/PDFs exist; large screenshots are in git.
- **Suggestion**: Define source-of-truth policy; compress images; consider Git LFS for large binaries/PDFs; document screenshot regeneration.
- **Why**: Controls repo size and clarifies contributor workflow.

#### 14. Add documentation QA
- **Problem**: No automated checks for broken links, missing images, or stale flowgraph references.
- **Suggestion**: CI for markdown lint, link checking, image existence, `.grc` reference validation, optional spellcheck; validate `<!-- flowgraphs:begin/end -->` blocks.
- **Why**: Prevents documentation drift.

### Strategic Redesign Directions

#### 15. Pick a primary product identity
The repo sits between courseware and reference library. Choose one primary identity:
- **Courseware**: sequence, exercises, instructor notes, solutions, lab kits.
- **Reference library**: searchable standalone topics, tags, cross-links, canonical flowgraphs.
- **Workbench**: runnable GRC assets, reusable hier blocks, packaged environments, automated validation.

**Why**: A clear identity simplifies structure, tooling, and contribution rules.

#### 16. Modularize common GNU Radio patterns
- **Opportunity**: Repeated chains (AGC/FLL/Symbol Sync/Costas, Pluto-to-RTL).
- **Suggestion**: Provide reusable hierarchical blocks/subgraphs for common chains, while keeping “from scratch” teaching versions. Introduce abstractions later or as optional clean variants.
- **Why**: Reduces duplication and teaches maintainable SDR design without hiding fundamentals too early.

#### 17. Add assessment and learner feedback
- **Suggestion**: For each lesson include “what you should see”, expected plots/constellations, quick checks/quizzes, challenge tasks, and optional captured sample signals.
- **Why**: Moves the project from demos to a course that verifies understanding.

## Suggested Prioritization

| Priority | Change | Effort | Impact |
|---|---|---|---|
| P0 | Canonicalize install/docs, fix stale references, clarify upstream/canonical repo | Low | High |
| P0 | Add lesson metadata and stable/draft status | Low-Med | High |
| P1 | Standard lesson template + hardware/prereq index | Medium | High |
| P1 | CI for docs links/images and GRC load/generate smoke checks | Medium | High |
| P1 | Simulation-first variants for hardware-heavy lessons | Medium-High | High |
| P2 | Per-lesson directory restructure with redirects/aliases | High | Medium-High |
| P2 | Containerized/pinned SDR environment | Medium | Medium-High |
| P3 | Docs platform migration and generated lesson pages | High | Medium |
| P3 | Reusable hier blocks + captured IQ datasets | High | Medium |

## Risks to Manage During Redesign

- **Link stability**: Restructuring will break existing URLs; plan redirects and stable aliases.
- **Pedagogy vs abstraction**: Hier blocks improve reuse but can hide signal-processing details; keep teaching-first flowgraphs.
- **Hardware reality**: Over-the-air lessons are valuable but hard to CI-test; use simulation/captured IQ for reproducibility.
- **Scope control**: Lessons 24-38 expand coverage quickly; a review/promotion process will prevent quality drift.
