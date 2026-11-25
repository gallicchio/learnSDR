#!/usr/bin/env python3
"""Seed and render lesson metadata / flowgraph sections.

Usage:
  python3 tools/lesson_metadata.py extract      # write metadata/lessons.yml from docs
  python3 tools/lesson_metadata.py render       # update flowgraph blocks in docs from metadata
  python3 tools/lesson_metadata.py check        # validate metadata/files/images/links/assets
  python3 tools/lesson_metadata.py enrich       # add inferred flowgraph metadata fields
  python3 tools/lesson_metadata.py generate-index   # generate lesson list in docs/index.md
  python3 tools/lesson_metadata.py generate-summary # generate docs/SUMMARY.md
  python3 tools/lesson_metadata.py generate         # generate index + summary
"""

from __future__ import annotations

import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlparse

import yaml

try:
    import tomllib
except Exception:  # pragma: no cover
    tomllib = None

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
FLOWGRAPHS = ROOT / "flowgraphs"
META = ROOT / "metadata" / "lessons.yml"
BOOK_TOML = ROOT / "book.toml"


def load_repo_config() -> dict[str, str]:
    repo_url = "https://github.com/gallicchio/learnSDR"
    edit_url_template = "https://github.com/gallicchio/learnSDR/edit/main/docs/{path}"
    if BOOK_TOML.exists() and tomllib:
        data = tomllib.loads(BOOK_TOML.read_text())
        html = data.get("output", {}).get("html", {})
        repo_url = html.get("git-repository-url", repo_url).rstrip("/")
        edit_url_template = html.get("edit-url-template", edit_url_template)
    return {
        "repo_url": repo_url,
        "blob_base": f"{repo_url}/blob/main",
        "edit_url_template": edit_url_template,
    }


REPO_CFG = load_repo_config()
REPO_BLOB = REPO_CFG["blob_base"]


def lesson_files() -> list[Path]:
    return sorted(DOCS.glob("lesson*.md"))


def parse_title(text: str) -> str:
    m = re.search(r"^#\s+(.+)$", text, re.M)
    return m.group(1).strip() if m else ""


def parse_video(text: str) -> str | None:
    m = re.search(r"https://www\.youtube\.com/embed/([A-Za-z0-9_-]+)", text)
    if m:
        return f"https://www.youtube.com/watch?v={m.group(1)}"
    m = re.search(r"https://youtu\.be/([A-Za-z0-9_-]+)", text)
    if m:
        return f"https://www.youtube.com/watch?v={m.group(1)}"
    return None


def parse_status(name: str, text: str) -> str:
    if "No video for this lesson" in text or "drafted in October 2026" in text:
        return "draft"
    return "stable"


def parse_hardware(text: str) -> list[str]:
    hw = []
    t = text.lower()
    if "rtl-sdr" in t or "rtl sdr" in t:
        hw.append("rtl-sdr")
    if "pluto" in t or "adalm" in t:
        hw.append("pluto")
    if "b210" in t or "usrp" in t:
        hw.append("b210")
    if "hackrf" in t:
        hw.append("hackrf")
    out = []
    for h in hw:
        if h not in out:
            out.append(h)
    return out


def infer_variant(name: str) -> str | None:
    n = name.lower()
    variants = []
    if "sim" in n or "simulation" in n:
        variants.append("simulation")
    if "hw" in n or "hardware" in n:
        variants.append("hardware")
    if "pluto_to_rtl" in n or "plutotortl" in n:
        variants.append("pluto-to-rtl")
    if "pluto" in n and "rtl" not in n and "pluto-to-rtl" not in variants:
        variants.append("pluto")
    if "rtl" in n and "pluto" not in n:
        variants.append("rtl-sdr")
    if "b210" in n or "usrp" in n:
        variants.append("b210")
    if "old" in n:
        variants.append("legacy")
    # de-dupe
    out = []
    for v in variants:
        if v not in out:
            out.append(v)
    return "-".join(out) if out else None


def infer_hardware(name: str) -> list[str]:
    n = name.lower()
    hw = []
    if "pluto" in n:
        hw.append("pluto")
    if "rtl" in n:
        hw.append("rtl-sdr")
    if "b210" in n or "usrp" in n:
        hw.append("b210")
    if "hackrf" in n:
        hw.append("hackrf")
    return hw


def enrich_flowgraph_entry(entry: dict) -> dict:
    name = entry.get("file") or entry.get("primary")
    if not name:
        return entry
    if not entry.get("variant"):
        v = infer_variant(name)
        if v:
            entry["variant"] = v
    if not entry.get("hardware"):
        hw = infer_hardware(name)
        if hw:
            entry["hardware"] = hw
    return entry


def parse_flowgraph_block(text: str) -> dict | None:
    m = re.search(r"<!-- flowgraphs:begin -->(.*?)<!-- flowgraphs:end -->", text, re.S)
    if not m:
        return None
    block = m.group(1)

    primary = None
    primary_run_caption = None
    primary_run_image = None
    others = []

    grc_links = re.findall(r"\[`([^`]+\.grc)`\]\(([^)]+)\)(?:\s+---\s+(.*))?", block)
    if grc_links:
        primary = grc_links[0][0]

    run_m = re.search(r"^(Running\b[^\n]*)$", block, re.M)
    if run_m:
        cap = run_m.group(1).strip()
        rest = re.sub(r"^Running\b[: ,]*", "", cap).strip()
        if rest and not re.match(r"^\[!\[", rest):
            primary_run_caption = cap

    run_img = re.search(r"\[!\[[^\]]*running\]\((figs/run/[^)]+)\)\]\([^)]+\)", block)
    if run_img:
        primary_run_image = run_img.group(1)

    for name, url, desc in grc_links[1:]:
        item = {"file": name}
        if desc:
            desc = re.sub(r"\s*\*\([^)]*\)\*\s*$", "", desc.strip()).strip()
            item["description"] = desc
        enrich_flowgraph_entry(item)
        others.append(item)

    if not others:
        for lm in re.finditer(r"^-\s+\[`([^`]+\.grc)`\]\([^)]+\)(?:\s+---\s+(.*))?$", block, re.M):
            item = {"file": lm.group(1)}
            if lm.group(2):
                desc = re.sub(r"\s*\*\([^)]*\)\*\s*$", "", lm.group(2).strip()).strip()
                item["description"] = desc
            if primary and item["file"] == primary:
                continue
            enrich_flowgraph_entry(item)
            others.append(item)

    fg = {
        "primary": primary,
        "running_caption": primary_run_caption,
        "running_image": primary_run_image,
        "others": others,
    }
    return fg


SCHEMA_FIELDS = [
    "id", "title", "doc", "status", "video", "hardware",
    "prereqs", "topics", "difficulty", "estimated_time", "last_tested_gr",
    "flowgraphs",
]


def default_lesson_fields(p: Path, text: str) -> dict:
    title = parse_title(text)
    topics = infer_topics(title, text)
    prereqs = infer_prereqs(p.stem)
    return {
        "id": p.stem,
        "title": title,
        "doc": f"docs/{p.name}",
        "status": parse_status(p.name, text),
        "video": parse_video(text),
        "hardware": parse_hardware(text),
        "prereqs": prereqs,
        "topics": topics,
        "difficulty": infer_difficulty(p.stem, text),
        "estimated_time": None,
        "last_tested_gr": "3.10",
    }


def infer_topics(title: str, text: str) -> list[str]:
    t = f"{title}\n{text}".lower()
    mapping = [
        ("fm", "fm"), ("am", "am"), ("ask", "ask"), ("ook", "ook"), ("bpsk", "bpsk"), ("qpsk", "qpsk"),
        ("psk", "psk"), ("qam", "qam"), ("fsk", "fsk"), ("gfsk", "gfsk"), ("gmsk", "gmsk"), ("msk", "msk"),
        ("ofdm", "ofdm"), ("gps", "gps"), ("cdma", "cdma"), ("lfsr", "lfsr"), ("radar", "radar"),
        ("chirp", "chirp"), ("fmcw", "fmcw"), ("fft", "fft"), ("filter", "filters"), ("sampling", "sampling"),
        ("noise", "noise"), ("snr", "snr"), ("equalizer", "equalization"), ("costas", "costas-loop"),
        ("symbol sync", "symbol-sync"), ("timing", "timing-recovery"), ("fll", "fll"), ("pll", "pll"),
        ("constellation", "constellation"), ("correlation", "correlation"), ("viterbi", "fec"),
        ("convolutional", "fec"), ("dvb-s2", "dvb-s2"), ("preamble", "preamble"), ("doppler", "doppler"),
    ]
    out = []
    for needle, topic in mapping:
        if needle in t and topic not in out:
            out.append(topic)
    return out


def infer_prereqs(stem: str) -> list[str]:
    # Conservative default: previous lesson in numeric sequence when obvious.
    m = re.match(r"lesson(\d+)([a-z]?)", stem)
    if not m:
        return []
    n = int(m.group(1))
    suffix = m.group(2)
    if n <= 1:
        return []
    if suffix and suffix != "a":
        prev = f"lesson{n:02d}{chr(ord(suffix)-1)}"
        return [prev]
    prev_n = n - 1
    # special cases where previous has a/b
    if prev_n in {3, 8}:
        return [f"lesson{prev_n:02d}b"]
    return [f"lesson{prev_n:02d}"]


def infer_difficulty(stem: str, text: str) -> str:
    m = re.match(r"lesson(\d+)", stem)
    n = int(m.group(1)) if m else 0
    if "simulation" in text.lower() and n >= 24:
        return "intermediate"
    if n <= 7:
        return "beginner"
    if n <= 23:
        return "intermediate"
    return "advanced"


def extract() -> list[dict]:
    existing = {}
    if META.exists():
        for item in yaml.safe_load(META.read_text()) or []:
            existing[item.get("id")] = item
    lessons = []
    for p in lesson_files():
        text = p.read_text()
        base = default_lesson_fields(p, text)
        old = existing.get(p.stem, {})
        # preserve curated fields if present
        for k in ["prereqs", "topics", "difficulty", "estimated_time", "last_tested_gr"]:
            if k in old and old[k] not in (None, [], ""):
                base[k] = old[k]
        # preserve hardware if manually curated richer than inferred
        if old.get("hardware"):
            base["hardware"] = old["hardware"]
        fg = parse_flowgraph_block(text)
        if fg:
            old_fg = old.get("flowgraphs", {}) if isinstance(old.get("flowgraphs"), dict) else {}
            fg.setdefault("screenshots", old_fg.get("screenshots", "required"))
            # preserve primary-level extra fields
            for k, v in old_fg.items():
                if k not in fg:
                    fg[k] = v
            # merge other flowgraph entry metadata
            old_others = {o.get("file"): o for o in old_fg.get("others", []) if isinstance(o, dict)}
            for o in fg.get("others", []):
                o.setdefault("screenshots", "optional")
                prev = old_others.get(o.get("file"), {})
                for k, v in prev.items():
                    if k not in o and v not in (None, [], ""):
                        o[k] = v
            base["flowgraphs"] = fg
        # preserve any unknown extra fields
        for k, v in old.items():
            if k not in base:
                base[k] = v
        lessons.append(base)
    return lessons


def _lesson_doc_by_id(data: list[dict]) -> dict[str, str]:
    return {l["id"]: Path(l["doc"]).name for l in data}


def render_lesson_meta(lesson: dict, data: list[dict] | None = None) -> str:
    status = lesson.get("status", "unknown")
    difficulty = lesson.get("difficulty", "unknown")
    hardware = lesson.get("hardware") or []
    prereqs = lesson.get("prereqs") or []
    tested = lesson.get("last_tested_gr") or "unknown"
    video = lesson.get("video")
    by_id = _lesson_doc_by_id(data or [])

    status_html = f'<span class="badge badge-status-{status}">{status}</span>'
    diff_html = f'<span class="badge badge-difficulty-{difficulty}">{difficulty}</span>'
    hw_html = " ".join(f'<span class="badge badge-hw">{h}</span>' for h in hardware) or '<span class="meta-muted">none / simulation</span>'
    if prereqs:
        pre_links = []
        for p in prereqs:
            href = by_id.get(p, f"{p}.md")
            pre_links.append(f'<a href="{href}">{p}</a>')
        prereq_html = ", ".join(pre_links)
    else:
        prereq_html = '<span class="meta-muted">none</span>'
    video_html = f'<a href="{video}">YouTube</a>' if video else '<span class="meta-muted">No video</span>'
    topics = (lesson.get("topics") or [])[:6]
    topics_html = " ".join(f'<span class="badge badge-topic">{t}</span>' for t in topics)

    items = [
        ("Status", status_html),
        ("Difficulty", diff_html),
        ("Hardware", hw_html),
        ("Prereqs", prereq_html),
        ("Tested GR", tested),
        ("Video", video_html),
    ]
    lines = ["<!-- lesson-meta:begin -->", '<div class="lesson-meta">']
    for label, value in items:
        lines.append(f'  <div class="meta-item"><span class="meta-label">{label}</span><span class="meta-value">{value}</span></div>')
    lines.append("</div>")
    if topics_html:
        lines.append(f'<div class="lesson-topics"><strong>Topics:</strong> {topics_html}</div>')
    lines.append("<!-- lesson-meta:end -->")
    return "\n".join(lines)


def render_flowgraph_block(fg: dict) -> str:
    primary = fg.get("primary")
    if not primary:
        return ""
    lines = ["<!-- flowgraphs:begin -->", "## Flowgraphs", ""]
    lines.append(f"[`{primary}`]({REPO_BLOB}/flowgraphs/{primary})")
    lines.append("")
    stem = Path(primary).stem
    flow_img = f"figs/flow/{stem}.png"
    lines.append(f"[![{stem} flowgraph]({flow_img})]({flow_img})")
    lines.append("")
    cap = fg.get("running_caption")
    run_img = fg.get("running_image") or f"figs/run/{stem}.png"
    if cap:
        lines.append(cap if cap.startswith("Running") else f"Running: {cap}")
        lines.append("")
        lines.append(f"[![{stem} running]({run_img})]({run_img})")
        lines.append("")
    elif fg.get("running_image"):
        lines.append(f"[![{stem} running]({run_img})]({run_img})")
        lines.append("")
    others = fg.get("others") or []
    if others:
        lines.append("Other flowgraphs for this lesson:")
        lines.append("")
        for o in others:
            name = o["file"]
            desc = o.get("description")
            variant = o.get("variant")
            hw = o.get("hardware") or []
            tags = []
            if variant:
                tags.append(variant)
            for h in hw:
                if h not in tags:
                    tags.append(h)
            line = f"- [`{name}`]({REPO_BLOB}/flowgraphs/{name})"
            if desc:
                line += f" --- {desc}"
            if tags:
                line += f" *({', '.join(tags)})*"
            lines.append(line)
        lines.append("")
    lines.append("<!-- flowgraphs:end -->")
    return "\n".join(lines)


def cmd_extract() -> int:
    META.parent.mkdir(parents=True, exist_ok=True)
    lessons = extract()
    META.write_text(yaml.safe_dump(lessons, sort_keys=False, allow_unicode=True, width=120))
    print(f"wrote {META} ({len(lessons)} lessons)")
    return 0


def cmd_enrich() -> int:
    data = yaml.safe_load(META.read_text())
    changed = 0
    for lesson in data:
        fg = lesson.get("flowgraphs")
        if not fg:
            continue
        for o in fg.get("others", []):
            before = dict(o)
            enrich_flowgraph_entry(o)
            if o != before:
                changed += 1
    META.write_text(yaml.safe_dump(data, sort_keys=False, allow_unicode=True, width=120))
    print(f"enriched {changed} flowgraph entries")
    return 0


def render_lesson_nav(lesson: dict, data: list[dict]) -> str:
    ids = [l["id"] for l in data]
    if lesson["id"] not in ids:
        return "<!-- lesson-nav:begin -->\n<!-- lesson-nav:end -->"
    idx = ids.index(lesson["id"])
    prev_l = data[idx - 1] if idx > 0 else None
    next_l = data[idx + 1] if idx < len(data) - 1 else None
    parts = ['<!-- lesson-nav:begin -->', '<nav class="lesson-nav" aria-label="Lesson navigation">']
    if prev_l:
        parts.append(f'  <a class="lesson-nav-prev" href="{Path(prev_l["doc"]).name}">← {prev_l["title"]}</a>')
    else:
        parts.append('  <span></span>')
    if next_l:
        parts.append(f'  <a class="lesson-nav-next" href="{Path(next_l["doc"]).name}">{next_l["title"]} →</a>')
    else:
        parts.append('  <span></span>')
    parts.append('</nav>')
    parts.append('<!-- lesson-nav:end -->')
    return "\n".join(parts)


def upsert_lesson_meta(text: str, lesson: dict, data: list[dict]) -> str:
    meta = render_lesson_meta(lesson, data)
    meta_pat = re.compile(r"<!-- lesson-meta:begin -->.*?<!-- lesson-meta:end -->", re.S)
    if meta_pat.search(text):
        return meta_pat.sub(meta, text, count=1)
    lines = text.splitlines()
    out = []
    i = 0
    inserted = False
    while i < len(lines):
        out.append(lines[i])
        if not inserted and lines[i].startswith("# "):
            i += 1
            while i < len(lines) and (lines[i].strip() == "" or lines[i].lstrip().startswith("<iframe")):
                out.append(lines[i])
                i += 1
            out.append("")
            out.append(meta)
            out.append("")
            inserted = True
            continue
        i += 1
    return "\n".join(out) + ("\n" if text.endswith("\n") else "")


def upsert_lesson_nav(text: str, lesson: dict, data: list[dict]) -> str:
    nav = render_lesson_nav(lesson, data)
    nav_pat = re.compile(r"<!-- lesson-nav:begin -->.*?<!-- lesson-nav:end -->", re.S)
    if nav_pat.search(text):
        return nav_pat.sub(nav, text, count=1)
    # append at end
    stripped = text.rstrip()
    return stripped + "\n\n" + nav + "\n"


def cmd_render() -> int:
    data = yaml.safe_load(META.read_text())
    changed = 0
    for lesson in data:
        doc = ROOT / lesson["doc"]
        text = doc.read_text()
        new_text = upsert_lesson_meta(text, lesson, data)
        new_text = upsert_lesson_nav(new_text, lesson, data)
        fg = lesson.get("flowgraphs")
        if fg and fg.get("primary"):
            new_block = render_flowgraph_block(fg)
            pattern = re.compile(r"<!-- flowgraphs:begin -->.*?<!-- flowgraphs:end -->", re.S)
            if pattern.search(new_text):
                new_text, _ = pattern.subn(new_block, new_text, count=1)
        if new_text != text:
            doc.write_text(new_text)
            changed += 1
            print(f"updated {doc}")
    print(f"changed {changed} files")
    return 0


def iter_markdown_files() -> list[Path]:
    files = sorted(DOCS.glob("*.md"))
    return files


def check_local_target(doc: Path, target: str, errors: list[str], warnings: list[str]) -> None:
    raw = target.strip()
    if not raw or raw.startswith("#"):
        return
    if raw.startswith("mailto:") or raw.startswith("javascript:"):
        return
    parsed = urlparse(raw)
    if parsed.scheme in {"http", "https", "data"}:
        if parsed.scheme in {"http", "https"}:
            # check GitHub blob links to this repo for local existence
            prefix = f"{REPO_BLOB}/"
            url = raw
            if url.startswith(prefix):
                rel = unquote(url[len(prefix):])
                p = ROOT / rel
                if not p.exists():
                    errors.append(f"broken repo link: {doc.relative_to(ROOT)} -> {raw}")
        return
    path_part = unquote(parsed.path)
    if not path_part:
        return
    if path_part.startswith("/"):
        p = ROOT / path_part.lstrip("/")
    else:
        p = (doc.parent / path_part).resolve()
    # allow links into repo
    try:
        p.relative_to(ROOT)
    except Exception:
        warnings.append(f"external-local path: {doc.relative_to(ROOT)} -> {raw}")
        return
    if not p.exists():
        errors.append(f"missing local asset/link: {doc.relative_to(ROOT)} -> {raw}")


def cmd_check(screenshot_warnings: str = "all") -> int:
    data = yaml.safe_load(META.read_text())
    errors: list[str] = []
    warnings: list[str] = []

    allowed_difficulty = {"beginner", "intermediate", "advanced"}
    required = ["id", "title", "doc", "status", "hardware", "prereqs", "topics", "difficulty", "last_tested_gr"]
    # metadata checks
    for lesson in data:
        for k in required:
            if k not in lesson:
                errors.append(f"missing field {k}: {lesson.get('id')}")
        diff = lesson.get("difficulty")
        if diff and diff not in allowed_difficulty:
            errors.append(f"invalid difficulty {diff}: {lesson.get('id')}")
        for pre in lesson.get("prereqs", []) or []:
            if not any(x.get("id") == pre for x in data):
                errors.append(f"missing prereq {pre}: {lesson.get('id')}")
        doc = ROOT / lesson["doc"]
        if not doc.exists():
            errors.append(f"missing doc: {doc}")
        fg = lesson.get("flowgraphs")
        if not fg:
            continue
        names = []
        if fg.get("primary"):
            names.append(fg["primary"])
        names.extend(o["file"] for o in fg.get("others", []) if o.get("file"))
        for name in names:
            f = FLOWGRAPHS / name
            if not f.exists():
                errors.append(f"missing flowgraph: {f} ({lesson['id']})")
        primary = fg.get("primary")
        primary_policy = fg.get("screenshots", "required")
        if primary:
            stem = Path(primary).stem
            flow_img = DOCS / f"figs/flow/{stem}.png"
            run_img = DOCS / (fg.get("running_image") or f"figs/run/{stem}.png")
            need_run = bool(fg.get("running_caption") or fg.get("running_image"))
            for kind, img, needed in [("flow", flow_img, True), ("run", run_img, need_run)]:
                if not needed or primary_policy == "none":
                    continue
                if not img.exists():
                    msg = f"missing {kind} image: {img.relative_to(ROOT)} ({lesson['id']})"
                    if primary_policy == "required":
                        errors.append(msg)
                    elif screenshot_warnings == "all":
                        warnings.append(msg)
        for o in fg.get("others", []):
            name = o.get("file")
            if not name:
                continue
            policy = o.get("screenshots", "optional")
            if policy == "none":
                continue
            stem = Path(name).stem
            flow_img = DOCS / f"figs/flow/{stem}.png"
            run_img = DOCS / f"figs/run/{stem}.png"
            for kind, img in [("flow", flow_img), ("run", run_img)]:
                if not img.exists():
                    msg = f"missing other {kind} image: {img.relative_to(ROOT)} ({lesson['id']}:{name})"
                    if policy == "required":
                        errors.append(msg)
                    elif screenshot_warnings == "all":
                        warnings.append(msg)

    # generated block checks
    for lesson in data:
        doc = ROOT / lesson["doc"]
        if not doc.exists():
            continue
        text = doc.read_text()
        expected_meta = render_lesson_meta(lesson, data)
        m = re.search(r"<!-- lesson-meta:begin -->.*?<!-- lesson-meta:end -->", text, re.S)
        if not m:
            errors.append(f"missing lesson-meta block: {doc.relative_to(ROOT)}")
        elif m.group(0) != expected_meta:
            errors.append(f"stale lesson-meta block: {doc.relative_to(ROOT)}")
        expected_nav = render_lesson_nav(lesson, data)
        n = re.search(r"<!-- lesson-nav:begin -->.*?<!-- lesson-nav:end -->", text, re.S)
        if not n:
            errors.append(f"missing lesson-nav block: {doc.relative_to(ROOT)}")
        elif n.group(0) != expected_nav:
            errors.append(f"stale lesson-nav block: {doc.relative_to(ROOT)}")

    idx = DOCS / "index.md"
    if idx.exists():
        t = idx.read_text()
        m = re.search(r"<!-- lessons:begin -->.*?<!-- lessons:end -->", t, re.S)
        if m and m.group(0) != generate_index_block(data):
            errors.append("stale generated lessons block: docs/index.md")
    summ = DOCS / "SUMMARY.md"
    if summ.exists() and summ.read_text() != generate_summary_text(data):
        errors.append("stale generated SUMMARY.md")

    # markdown asset/link checks
    link_re = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
    for doc in iter_markdown_files():
        text = doc.read_text()
        # ignore HTML comments for link checking
        scan_text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
        for m in link_re.finditer(scan_text):
            target = m.group(1).strip()
            # handle optional title
            if target.startswith("<") and target.endswith(">"):
                target = target[1:-1]
            if " " in target and not target.startswith("http"):
                # possible title; keep first token if file-like
                target = target.split()[0]
            check_local_target(doc, target, errors, warnings)

    # SUMMARY checks
    summary = DOCS / "SUMMARY.md"
    if summary.exists():
        for m in re.finditer(r"\(([^)]+\.md)\)", summary.read_text()):
            target = m.group(1)
            p = (DOCS / target).resolve()
            if not p.exists():
                errors.append(f"missing SUMMARY target: {target}")

    # orphan/coverage checks
    referenced_grc = set()
    for lesson in data:
        fg = lesson.get("flowgraphs") or {}
        if fg.get("primary"):
            referenced_grc.add(fg["primary"])
        for o in fg.get("others", []):
            if o.get("file"):
                referenced_grc.add(o["file"])
    for p in FLOWGRAPHS.glob("*.grc"):
        if p.name not in referenced_grc:
            warnings.append(f"orphan flowgraph not referenced by metadata: {p.relative_to(ROOT)}")

    # screenshot coverage: find image files under docs/figs referenced nowhere
    referenced_figs = set()
    for doc in iter_markdown_files():
        text = doc.read_text()
        scan_text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
        for m in link_re.finditer(scan_text):
            target = unquote(m.group(1).strip().split()[0].strip("<>"))
            if target.startswith("figs/"):
                referenced_figs.add((DOCS / target).resolve())
        for m in re.finditer(r"""(?:src|href)=["']([^"']+)["']""", scan_text):
            target = unquote(m.group(1).strip())
            if target.startswith("figs/"):
                referenced_figs.add((DOCS / target).resolve())
    # also include metadata-implied figs
    for lesson in data:
        fg = lesson.get("flowgraphs") or {}
        primary = fg.get("primary")
        if primary:
            stem = Path(primary).stem
            referenced_figs.add((DOCS / f"figs/flow/{stem}.png").resolve())
            referenced_figs.add((DOCS / (fg.get("running_image") or f"figs/run/{stem}.png")).resolve())
        for o in fg.get("others", []):
            name = o.get("file")
            if name:
                stem = Path(name).stem
                referenced_figs.add((DOCS / f"figs/flow/{stem}.png").resolve())
                referenced_figs.add((DOCS / f"figs/run/{stem}.png").resolve())

    for p in DOCS.glob("figs/**/*"):
        if not p.is_file():
            continue
        if p.suffix.lower() not in {".png", ".jpg", ".jpeg", ".gif", ".svg", ".webp", ".pdf"}:
            continue
        if p.resolve() not in referenced_figs:
            warnings.append(f"unreferenced figure/asset: {p.relative_to(ROOT)}")

    for w in warnings:
        print(f"WARNING: {w}")
    if errors:
        for e in errors:
            print(f"ERROR: {e}")
        print(f"{len(errors)} errors, {len(warnings)} warnings")
        return 1
    print(f"ok: {len(data)} lessons checked, {len(warnings)} warnings")
    return 0


def lesson_link_text(lesson: dict) -> str:
    title = lesson.get("title", lesson["id"])
    # strip "Lesson N --- " prefix style differences? keep as-is
    return title


def lesson_md_link(lesson: dict) -> str:
    doc = Path(lesson["doc"]).name
    return f"[{lesson_link_text(lesson)}]({doc})"


def _lesson_table_rows(lessons: list[dict]) -> list[str]:
    rows = [
        '<div class="lesson-table-wrap">',
        '<table class="lesson-table">',
        '<thead><tr><th>Lesson</th><th>Status</th><th>Difficulty</th><th>Hardware</th><th>Video</th></tr></thead>',
        '<tbody>',
    ]
    for l in lessons:
        doc = Path(l["doc"]).name
        title = l["title"]
        status = l.get("status", "")
        diff = l.get("difficulty", "")
        hw_items = l.get("hardware") or []
        hw = " ".join(f'<span class="badge badge-hw">{h}</span>' for h in hw_items) or '<span class="meta-muted">simulation/none</span>'
        video = f'<a href="{l["video"]}">YouTube</a>' if l.get("video") else '<span class="meta-muted">—</span>'
        status_html = f'<span class="badge badge-status-{status}">{status}</span>'
        diff_html = f'<span class="badge badge-difficulty-{diff}">{diff}</span>'
        rows.append(
            f'<tr><td><a href="{doc}">{title}</a></td><td>{status_html}</td><td>{diff_html}</td><td>{hw}</td><td>{video}</td></tr>'
        )
    rows.append('</tbody></table></div>')
    return rows


def generate_index_block(data: list[dict]) -> str:
    lines = ["<!-- lessons:begin -->"]
    lines.append("- [Installation --- Instructions for installing GNURadio](installation.md)")
    lines.append("")
    lines.append("## Core lessons")
    lines.append("")
    core = [l for l in data if int(re.match(r"lesson(\d+)", l["id"]).group(1)) <= 23]
    lines.extend(_lesson_table_rows(core))
    lines.append("")
    lines.append("- [Extra: Spectrum Analyzer Demo with USRP B210 or X310](SpectrumDemo.md)")
    lines.append("")
    lines.append("## Extra lessons (no videos)")
    lines.append("")
    lines.append("These were drafted in October 2026 with the help of an AI assistant, in the spirit of the lessons above, and tested on the same hardware. They are less polished than the video lessons; corrections are welcome.")
    lines.append("")
    extra = [l for l in data if int(re.match(r"lesson(\d+)", l["id"]).group(1)) >= 24]
    lines.extend(_lesson_table_rows(extra))
    lines.append("<!-- lessons:end -->")
    return "\n".join(lines)


def generate_summary_text(data: list[dict]) -> str:
    lines = ["# Summary", "", "[Introduction](index.md)", "", "- [Installation](installation.md)", "- [Key Concepts](concepts.md)", "", "# Core Lessons", ""]
    for l in data:
        n = re.match(r"lesson(\d+)", l["id"])
        num = int(n.group(1)) if n else 999
        if num <= 23:
            # SUMMARY uses em dash style
            title = l["title"]
            title = title.replace(" --- ", " — ", 1)
            lines.append(f"- [{title}]({Path(l['doc']).name})")
    lines.append("- [Extra: Spectrum Analyzer Demo](SpectrumDemo.md)")
    lines.append("")
    lines.append("# Extra Lessons (No Videos)")
    lines.append("")
    for l in data:
        n = re.match(r"lesson(\d+)", l["id"])
        num = int(n.group(1)) if n else 0
        if num >= 24:
            title = l["title"].replace(" --- ", " — ", 1)
            lines.append(f"- [{title}]({Path(l['doc']).name})")
    lines.append("")
    return "\n".join(lines)


def cmd_generate_index() -> int:
    data = yaml.safe_load(META.read_text())
    p = DOCS / "index.md"
    text = p.read_text()
    block = generate_index_block(data)
    pattern = re.compile(r"<!-- lessons:begin -->.*?<!-- lessons:end -->", re.S)
    if not pattern.search(text):
        print("no lessons markers in index.md")
        return 1
    new_text, n = pattern.subn(block, text, count=1)
    if n and new_text != text:
        p.write_text(new_text)
        print(f"updated {p}")
    else:
        print("index unchanged")
    return 0


def cmd_generate_summary() -> int:
    data = yaml.safe_load(META.read_text())
    p = DOCS / "SUMMARY.md"
    text = generate_summary_text(data)
    old = p.read_text() if p.exists() else ""
    if text != old:
        p.write_text(text)
        print(f"updated {p}")
    else:
        print("summary unchanged")
    return 0


def main() -> int:
    cmds = {"extract", "render", "check", "enrich", "generate-index", "generate-summary", "generate"}
    args = sys.argv[1:]
    if not args or args[0] not in cmds:
        print(__doc__)
        return 2
    cmd = args[0]
    screenshot_warnings = "all"
    for a in args[1:]:
        if a.startswith("--screenshot-warnings="):
            screenshot_warnings = a.split("=", 1)[1]
    if cmd == "extract":
        return cmd_extract()
    if cmd == "render":
        return cmd_render()
    if cmd == "enrich":
        return cmd_enrich()
    if cmd == "generate-index":
        return cmd_generate_index()
    if cmd == "generate-summary":
        return cmd_generate_summary()
    if cmd == "generate":
        rc1 = cmd_generate_index()
        rc2 = cmd_generate_summary()
        return rc1 or rc2
    return cmd_check(screenshot_warnings=screenshot_warnings)


if __name__ == "__main__":
    raise SystemExit(main())
