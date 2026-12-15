# learnSDR: Learning Software-Defined Radios

Lessons to learn about Software Defined Radios (SDR) through GNU Radio.

- **Website**: <https://esmaeelE.github.io/learnSDR/>
- **YouTube playlist**: <https://www.youtube.com/watch?v=tj_9p_rXULM&list=PLywxmTaHNUNyKmgF70q8q3QHYIw_LFbrX&index=1>

## Repository layout

- `docs/` — mdBook source for the lesson site (`SUMMARY.md`, lesson markdown, figures).
- `flowgraphs/` — GNU Radio Companion `.grc` flowgraphs.
- `flowgraphs/GPScacodes.py` — GPS C/A code data used by GPS lessons.
- `notebooks/SpectrumDemo.ipynb` — Spectrum analyzer demo notebook.
- `metadata/lessons.yml` — Lesson metadata (status, hardware, video, flowgraphs, screenshot policy).
- `tools/lesson_metadata.py` — Extract/render/check lesson metadata and flowgraph sections.
- `.github/workflows/links.yml` — Optional external link checker (Lychee, manual/scheduled).
- `book.toml` — mdBook configuration.

## Build the docs

This project uses [mdBook](https://rust-lang.github.io/mdBook/).

```bash
mdbook build
mdbook serve
```

The generated site is written to `book/` (ignored by git).

## Lesson metadata

Lesson metadata lives in `metadata/lessons.yml`. Flowgraph sections in `docs/lesson*.md` are generated from this metadata.

Key fields per lesson: `id`, `title`, `doc`, `status`, `video`, `hardware`, `prereqs`, `topics`, `difficulty`, `estimated_time`, `last_tested_gr`, `flowgraphs`.

Screenshot policy: set `flowgraphs.screenshots` and `flowgraphs.others[].screenshots` to `required`, `optional`, or `none` to control `check` severity for missing flow/run images.

```bash
python3 tools/lesson_metadata.py extract            # refresh/merge metadata from docs
python3 tools/lesson_metadata.py enrich             # infer variant/hardware for flowgraph entries
python3 tools/lesson_metadata.py render             # regenerate flowgraph sections in docs
python3 tools/lesson_metadata.py generate           # generate index, SUMMARY, dashboard
python3 tools/lesson_metadata.py check              # validate metadata, links/assets, generated blocks, GRC smoke
python3 tools/lesson_metadata.py check-grc          # static GRC smoke validation only
python3 tools/lesson_metadata.py generate-dashboard # generate docs/dashboard.md coverage report
```

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for the metadata-first workflow, generated blocks, and validation commands.

## License

MIT — see [LICENSE](LICENSE).