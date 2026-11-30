# Contributing to learnSDR

## Workflow

1. **Edit content**
   - Lesson docs: `docs/lesson*.md`
   - Flowgraphs: `flowgraphs/*.grc`
   - Lesson metadata: `metadata/lessons.yml`

2. **Regenerate derived content**
   ```bash
   python3 tools/lesson_metadata.py render    # lesson-meta, nav, flowgraph blocks
   python3 tools/lesson_metadata.py generate  # docs/index.md, docs/SUMMARY.md, docs/dashboard.md
   ```

3. **Validate**
   ```bash
   python3 tools/lesson_metadata.py check
   mdbook build
   ```

## Lesson metadata

`metadata/lessons.yml` is the source of truth for lesson metadata. Key fields:

- `id`, `title`, `doc`, `status` (`stable`/`draft`)
- `video`, `hardware`, `prereqs`, `topics`
- `difficulty` (`beginner`/`intermediate`/`advanced`)
- `estimated_time`, `last_tested_gr`
- `flowgraphs.primary`, `flowgraphs.running_caption`, `flowgraphs.running_image`
- `flowgraphs.screenshots`: `required|optional|none`
- `flowgraphs.others[]`: `file`, `description`, `variant`, `hardware`, `screenshots`

## Flowgraph conventions

- Put `.grc` files in `flowgraphs/`.
- Keep flowgraph screenshots in `docs/figs/flow/` and run screenshots in `docs/figs/run/`.
- Use `screenshots: none` for known-missing optional screenshots to keep checks actionable.
- Run `python3 tools/lesson_metadata.py enrich` to infer `variant`/`hardware` tags for other flowgraphs.

## Repository URLs

Canonical repo/edit URLs are read from `book.toml` (`[output.html].git-repository-url` and `edit-url-template`). Update `book.toml` first, then run `render`/`generate`.

## Generated blocks

Do not hand-edit generated blocks; update metadata and re-render:

- `<!-- lesson-meta:begin/end -->`
- `<!-- lesson-nav:begin/end -->`
- `<!-- flowgraphs:begin/end -->`
- `<!-- lessons:begin/end -->` in `docs/index.md`
- `docs/SUMMARY.md`
- `docs/dashboard.md`

`python3 tools/lesson_metadata.py check` fails on stale generated blocks. It also reports issues by severity (error/warning/info), including static GRC smoke validation.