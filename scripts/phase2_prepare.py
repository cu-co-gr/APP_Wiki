#!/usr/bin/env python3
"""
Phase 2 Prepare — Extract PDF chunks to text files for Claude Code processing.

Reads _meta/document-manifest.json, chunks each PDF, and writes plain-text
chunk files to _work/chunks/ along with a chunk manifest.

The chunk manifest is consumed by Claude Code (Option B mode) to drive
direct article generation without a separate API key.

Usage:
    python scripts/phase2_prepare.py [--limit N] [--output-dir .]
"""

import argparse
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

import pdfplumber

# ---------------------------------------------------------------------------
# Chunking — same logic as phase2_extract.py
# ---------------------------------------------------------------------------

TOP_LEVEL_HEADING_RE = re.compile(
    r"^(\d{1,2})\s+([A-Z][A-Za-z0-9 ,/\-&:()\u2013\u2014]*[A-Za-z)])$"
)
CHUNK_MAX_PAGES = 10
CHUNK_MIN_PAGES = 2


def detect_section_starts(pdf_path: Path) -> list[tuple[int, str]]:
    boundaries: list[tuple[int, str]] = []
    try:
        with pdfplumber.open(str(pdf_path)) as pdf:
            for i, page in enumerate(pdf.pages):
                text = page.extract_text() or ""
                for line in text.split("\n"):
                    line = line.strip()
                    if TOP_LEVEL_HEADING_RE.match(line) and len(line) < 100:
                        boundaries.append((i, line))
                        break
    except Exception as e:
        print(f"    [WARN] Section detection error: {e}")
    return boundaries


def build_chunks(total_pages: int, boundaries: list[tuple[int, str]]) -> list[dict]:
    if not boundaries:
        chunks = []
        for start in range(0, total_pages, CHUNK_MAX_PAGES):
            end = min(start + CHUNK_MAX_PAGES, total_pages)
            chunks.append({"start": start, "end": end,
                           "heading": f"pages {start + 1}-{end}"})
        return chunks

    section_starts  = [b[0] for b in boundaries] + [total_pages]
    section_headings = [b[1] for b in boundaries] + [""]

    chunks = []
    for i, (start, heading) in enumerate(zip(section_starts[:-1], section_headings[:-1])):
        next_start = section_starts[i + 1]
        pos = start
        first = True
        while pos < next_start:
            chunk_end = min(pos + CHUNK_MAX_PAGES, next_start)
            chunks.append({
                "start":   pos,
                "end":     chunk_end,
                "heading": heading if first else f"{heading} (cont.)",
            })
            first = False
            pos = chunk_end
    return chunks


def extract_chunk_text(pdf_path: Path, start: int, end: int) -> str:
    texts: list[str] = []
    try:
        with pdfplumber.open(str(pdf_path)) as pdf:
            for page in pdf.pages[start:end]:
                t = page.extract_text()
                if t:
                    texts.append(t)
    except Exception as e:
        return f"TEXT_EXTRACTION_ERROR: {e}"
    return "\n\n--- PAGE BREAK ---\n\n".join(texts)


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main() -> None:
    parser = argparse.ArgumentParser(description="Phase 2 Prepare — extract chunk text files")
    parser.add_argument("--limit",      type=int,  default=None, help="Pilot: first N documents")
    parser.add_argument("--output-dir", type=Path, default=Path("."), help="Vault root")
    parser.add_argument("--manifest",   type=Path, default=None)
    args = parser.parse_args()

    manifest_path = args.manifest or (args.output_dir / "_meta" / "document-manifest.json")
    if not manifest_path.exists():
        print(f"[ERROR] Manifest not found: {manifest_path}")
        sys.exit(1)

    manifest  = json.loads(manifest_path.read_text(encoding="utf-8"))
    documents = manifest["documents"]
    if args.limit:
        documents = documents[: args.limit]
        print(f"[PILOT] Limiting to {args.limit} documents.")

    work_dir = args.output_dir / "_work" / "chunks"
    work_dir.mkdir(parents=True, exist_ok=True)

    all_chunks: list[dict] = []
    today = datetime.now(timezone.utc).date().isoformat()

    for doc in documents:
        pdf_path  = args.output_dir / "input" / "pdfs" / doc["filename"]
        stem      = doc["stem"]
        doc_type  = doc["doc_type"]
        release   = doc["release"]
        cluster   = doc["cluster_folder"]
        cluster_d = doc["cluster_display"]
        total_pp  = doc["page_count"]

        print(f"\n  [{stem}]  {total_pp} pages  cluster={cluster_d}")

        doc_dir = work_dir / stem
        doc_dir.mkdir(exist_ok=True)

        print(f"    Detecting sections ... ", end="", flush=True)
        boundaries = detect_section_starts(pdf_path)
        chunks = build_chunks(total_pp, boundaries)
        chunks = [c for c in chunks if (c["end"] - c["start"]) >= CHUNK_MIN_PAGES]
        print(f"{len(boundaries)} sections -> {len(chunks)} chunks")

        for ci, chunk in enumerate(chunks):
            chunk_id  = f"{stem}_{ci + 1:04d}"
            start, end = chunk["start"], chunk["end"]
            page_range = f"{start + 1}-{end}"
            heading    = chunk["heading"]

            print(f"    chunk {ci + 1:>2}/{len(chunks)} pp {page_range:<8} extracting text ... ", end="", flush=True)
            text = extract_chunk_text(pdf_path, start, end)

            txt_path  = doc_dir / f"chunk_{ci + 1:04d}.txt"
            meta_path = doc_dir / f"chunk_{ci + 1:04d}.meta.json"

            txt_path.write_text(text, encoding="utf-8")

            meta = {
                "chunk_id":       chunk_id,
                "doc_stem":       stem,
                "doc_type":       doc_type,
                "doc_version":    release,
                "cluster_folder": cluster,
                "cluster_display": cluster_d,
                "page_range":     page_range,
                "heading":        heading,
                "text_file":      str(txt_path.relative_to(args.output_dir)),
                "output_folder":  cluster,
                "today":          today,
                "status":         "pending",
                "output_slug":    None,
            }
            meta_path.write_text(json.dumps(meta, indent=2, ensure_ascii=False), encoding="utf-8")
            all_chunks.append(meta)
            print(f"ok  ({len(text)} chars)")

    # Write master chunk manifest
    manifest_out = work_dir / "chunk-manifest.json"
    manifest_out.write_text(
        json.dumps({"generated": today, "total_chunks": len(all_chunks), "chunks": all_chunks},
                   indent=2, ensure_ascii=False),
        encoding="utf-8",
    )

    print(f"\n[OK] {len(all_chunks)} chunks written to {work_dir}")
    print(f"[OK] Chunk manifest: {manifest_out}")
    print()
    print("Next step: Claude Code reads chunk-manifest.json and generates articles.")


if __name__ == "__main__":
    main()