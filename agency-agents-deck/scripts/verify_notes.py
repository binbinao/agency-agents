#!/usr/bin/env python3
"""Verify exported PPTX speaker notes and titles against slide sources.

Checks:
1. Every slide source uses a YAML block scalar for `notes: |` so `##` and
   `#RRGGBB` cannot be parsed as YAML comments.
2. Every `claim:` is either quoted/block or free of a ` #` comment risk, and
   its raw YAML value is not truncated.
3. Each exported notesSlide XML text equals the parsed source notes
   (whitespace-normalized).
4. Each exported slide XML contains the source title, and slide/notes counts
   match the source slide count.

Usage:
    python3 scripts/verify_notes.py [--pptx dist/agency-agents-deck.pptx]
"""

from __future__ import annotations

import argparse
import re
import sys
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET

import yaml

ROOT = Path(__file__).resolve().parents[1]
FRONTMATTER_RE = re.compile(r"\A---\s*\n(.*?)\n---\s*\n?(.*)\Z", re.S)
NS = {
    "a": "http://schemas.openxmlformats.org/drawingml/2006/main",
    "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
}
REL_NS = "http://schemas.openxmlformats.org/package/2006/relationships"


def norm(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


def xml_texts(xml: bytes) -> str:
    root = ET.fromstring(xml)
    return "\n".join(node.text or "" for node in root.findall(".//a:t", NS))


def split_frontmatter(text: str) -> tuple[str, dict]:
    match = FRONTMATTER_RE.match(text)
    if not match:
        raise ValueError("missing YAML frontmatter")
    raw, body = match.group(1), match.group(2)
    meta = yaml.safe_load(raw) or {}
    if not isinstance(meta, dict):
        raise ValueError("frontmatter is not a mapping")
    return raw, meta


def raw_scalar(raw: str, key: str) -> str | None:
    """Return the literal source text of a single-line scalar, or None if block/quoted."""
    match = re.search(rf"^{re.escape(key)}:[ \t]*(.*)$", raw, re.M)
    if not match:
        return None
    value = match.group(1).strip()
    if not value or value[0] in "|>\"'":
        return None
    return value


def find_notes_target(zf: zipfile.ZipFile, slide_no: int) -> str:
    rels_path = f"ppt/slides/_rels/slide{slide_no}.xml.rels"
    rels = ET.fromstring(zf.read(rels_path))
    for rel in rels.findall(f"{{{REL_NS}}}Relationship"):
        target = rel.get("Target", "")
        if "notesSlide" in target:
            return "ppt/" + target.replace("../", "")
    raise ValueError(f"slide{slide_no} has no notes relationship")


def verify(pptx_path: Path) -> list[str]:
    errors: list[str] = []
    slide_files = sorted((ROOT / "slides").glob("*.md"))
    if not slide_files:
        return ["no slides found"]

    sources = []
    for path in slide_files:
        text = path.read_text(encoding="utf-8")
        try:
            raw, meta = split_frontmatter(text)
        except Exception as exc:  # noqa: BLE001
            errors.append(f"{path.name}: YAML parse failed: {exc}")
            continue
        notes_raw = re.search(r"^notes:[ \t]*(.*)$", raw, re.M)
        if not notes_raw or notes_raw.group(1).strip() != "|":
            errors.append(f"{path.name}: notes must use the `notes: |` block scalar")
        notes = str(meta.get("notes") or "")
        if not notes.strip():
            errors.append(f"{path.name}: notes is empty")
        claim = meta.get("claim")
        if claim is not None:
            claim = str(claim)
            claim_literal = raw_scalar(raw, "claim")
            if claim_literal is not None:
                if " #" in claim_literal:
                    errors.append(
                        f"{path.name}: plain claim contains ' #' and can be truncated by YAML comments"
                    )
                elif claim_literal != claim:
                    errors.append(
                        f"{path.name}: claim raw text differs from parsed value "
                        f"({len(claim_literal)} vs {len(claim)})"
                    )
        sources.append((path, meta, notes))

    if not pptx_path.exists():
        return [f"PPTX not found: {pptx_path}"]

    with zipfile.ZipFile(pptx_path) as zf:
        names = zf.namelist()
        slide_xmls = sorted(
            (n for n in names if re.fullmatch(r"ppt/slides/slide\d+\.xml", n)),
            key=lambda n: int(re.search(r"(\d+)\.xml$", n).group(1)),
        )
        if len(slide_xmls) != len(sources):
            errors.append(f"slide count mismatch: source {len(sources)} vs PPTX {len(slide_xmls)}")

        for idx, (path, meta, notes) in enumerate(sources, start=1):
            try:
                slide_text = norm(xml_texts(zf.read(f"ppt/slides/slide{idx}.xml")))
            except KeyError:
                errors.append(f"{path.name}: PPTX slide{idx}.xml missing")
                continue
            title = norm(str(meta.get("title") or meta.get("quote") or meta.get("value") or ""))
            if title and title not in slide_text:
                errors.append(f"{path.name}: title not found in slide{idx}.xml")
            try:
                notes_target = find_notes_target(zf, idx)
                pptx_notes = norm(xml_texts(zf.read(notes_target)))
            except Exception as exc:  # noqa: BLE001
                errors.append(f"{path.name}: cannot read exported notes: {exc}")
                continue
            if pptx_notes != norm(notes):
                errors.append(
                    f"{path.name}: exported notes differ from source "
                    f"({len(pptx_notes)} vs {len(norm(notes))} chars)"
                )
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--pptx",
        default=str(ROOT / "dist" / "agency-agents-deck.pptx"),
        help="path to exported PPTX",
    )
    args = parser.parse_args()
    errors = verify(Path(args.pptx))
    if errors:
        for err in errors:
            print(f"FAIL {err}")
        print(f"✗ notes integrity: {len(errors)} failure(s)")
        return 1
    total = len(list((ROOT / "slides").glob("*.md")))
    print(f"✓ notes integrity: all {total} slides match exported PPTX notes/titles")
    return 0


if __name__ == "__main__":
    sys.exit(main())
