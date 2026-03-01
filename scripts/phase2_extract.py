#!/usr/bin/env python3
"""
Phase 2 — First-Pass Extraction (Haiku)
AUTOSAR Adaptive Platform Knowledge Wiki

Reads _meta/document-manifest.json, chunks each PDF by section headings,
calls Claude Haiku to extract structured wiki articles, and writes .md files
to the appropriate cluster folders.

Usage:
    python scripts/phase2_extract.py [--limit N] [--model MODEL]
                                      [--incremental] [--dry-run]
"""

import argparse
import json
import os
import re
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

# Ensure Unicode output works on Windows terminals
if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

import pdfplumber
import anthropic


# ---------------------------------------------------------------------------
# .env loader — avoids python-dotenv dependency
# ---------------------------------------------------------------------------

def load_dotenv(env_file: str = ".env") -> None:
    env_path = Path(env_file)
    if not env_path.exists():
        return
    with open(env_path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, _, val = line.partition("=")
            val = val.strip().strip('"').strip("'")
            os.environ.setdefault(key.strip(), val)


# ---------------------------------------------------------------------------
# Extraction system prompt
# ---------------------------------------------------------------------------

SYSTEM_PROMPT_TEMPLATE = """\
You are extracting structured knowledge from AUTOSAR Adaptive Platform specification documents.
Your output will be used as a wiki article and as machine-readable input for C++ code generation.

DOCUMENT CONTEXT:
- Document: {doc_name}
- Doc type: {doc_type} (SWS=Software Spec, EXP=Explanatory, TPS=Template, MOD=Model, TR=Technical Report)
- Release: {doc_version}
- Pages: {page_range}
- Cluster: {cluster}
- Section: {section_title}

OUTPUT FORMAT:
Produce a single Markdown document: YAML frontmatter block (between --- delimiters) followed by article body.
Do NOT add sections not listed in the template.
Do NOT omit sections — write "Not specified in source." when a section has no applicable content.

YAML FRONTMATTER RULES:
- slug: kebab-case, derived from the primary concept in this chunk (not the document name)
- tags: include ara:: namespaces, protocol names, C++ type names where relevant
- related: leave empty [] — populated in the cross-linking pass
- confidence: "high" if all key content captured cleanly; "medium" if some figures or tables are ambiguous; "low" if major sections are unclear

REQUIREMENT EXTRACTION RULES (applies to SWS docs; for EXP/TR use [NO_ID]):
- Capture every SHALL, SHOULD, MAY statement with its [SWS_XX_NNNNN] ID verbatim
- If no formal ID, use [NO_ID]
- Do NOT paraphrase — use exact source text

UML RULES:
- If the chunk references or contains a UML figure (state machine, class diagram, sequence, component):
  add an entry to uml_artifacts with extraction_method: "pending_vision"
- Do NOT describe UML content in prose — Phase 3 handles figures

OUTPUT TEMPLATE — fill in every field:

---
title: "<Human-readable concept name>"
slug: "<kebab-case-slug>"
doc_source: "{doc_name}"
doc_version: "{doc_version}"
doc_type: "{doc_type}"
page_range: "{page_range}"
section_ids: []
cluster: "{cluster}"
tags: []
related: []
depends_on: []
implements: []
arxml_refs: []
uml_artifacts: []
status: "extracted"
extraction_date: "{today}"
confidence: "<high|medium|low>"
notes: ""
---

# <title>

## Purpose
<1–3 sentences: what this module/concept does and why it exists in the Adaptive Platform>

## Scope & Boundaries
<What this is responsible for, and explicitly what it is NOT responsible for>

## Key Concepts
| Term | Definition |
|------|------------|
| **Term** | Definition |

## Architecture
<How this fits into the broader Adaptive Platform — use [[WikiLinks]] for cross-references to related concepts>

## Requirements
| Req ID | Requirement | Rationale |
|--------|-------------|-----------|
| [ID] | exact requirement text | |

## API / Interface
| Element | Kind | Description |
|---------|------|-------------|
| `ara::namespace::Element` | Class/Function/Type | Description |

## Behavior & Constraints
<Timing constraints, error handling, platform assumptions, SHALL/SHOULD/MAY not captured as formal requirements>

## Rationale & Design Notes
<Why key design decisions were made — especially relevant for EXP documents>

## Implementation Notes for C++
Not specified in source.

## Open Points / TBDs
<Anything marked TBD, open, or unresolved in the source>

## Cross-References
- **Source:** {doc_name} {doc_version}, §<section_ids>
- **Related specs:**
- **Implements:**
- **ARXML:**
"""


# ---------------------------------------------------------------------------
# PDF chunking
# ---------------------------------------------------------------------------

# Top-level section heading: "4 Overview", "12 Constraints", etc.
# The title must end with a letter or ')' to exclude ToC entries like "4 Overview 47"
# where the trailing number is a page reference.
TOP_LEVEL_HEADING_RE = re.compile(
    r"^(\d{1,2})\s+([A-Z][A-Za-z0-9 ,/\-&:()\u2013\u2014]*[A-Za-z)])$"
)

CHUNK_MAX_PAGES = 10
CHUNK_MIN_PAGES = 2  # skip very short sections (ToC, refs pages, etc.)


def detect_section_starts(pdf_path: Path) -> list[tuple[int, str]]:
    """
    Return (page_index_0based, heading_text) for every top-level section start.
    Falls back to empty list (triggering fixed-window chunking) on error.
    """
    boundaries: list[tuple[int, str]] = []
    try:
        with pdfplumber.open(str(pdf_path)) as pdf:
            for i, page in enumerate(pdf.pages):
                text = page.extract_text() or ""
                for line in text.split("\n"):
                    line = line.strip()
                    if TOP_LEVEL_HEADING_RE.match(line) and len(line) < 100:
                        boundaries.append((i, line))
                        break  # at most one top-level heading per page
    except Exception as e:
        print(f"    [WARN] Section detection error: {e}")
    return boundaries


def build_chunks(total_pages: int, boundaries: list[tuple[int, str]]) -> list[dict]:
    """
    Build page-range chunks.  Each chunk covers at most CHUNK_MAX_PAGES pages.
    Returns list of dicts: {start, end, heading}  (start inclusive, end exclusive, 0-indexed).
    """
    if not boundaries:
        # Fixed-window fallback
        chunks = []
        for start in range(0, total_pages, CHUNK_MAX_PAGES):
            end = min(start + CHUNK_MAX_PAGES, total_pages)
            chunks.append({"start": start, "end": end,
                           "heading": f"pages {start + 1}–{end}"})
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
    """Return concatenated text for pages [start, end) (0-indexed)."""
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
# API
# ---------------------------------------------------------------------------

MAX_RETRIES = 3
RETRY_BASE_DELAY = 5  # seconds

# Haiku input/output token costs (USD per token)
HAIKU_COST_IN  = 0.0000008   # $0.80 / MTok
HAIKU_COST_OUT = 0.000004    # $4.00 / MTok


def call_claude(
    client: anthropic.Anthropic,
    system_prompt: str,
    chunk_text: str,
    model: str,
) -> tuple[str, int, int]:
    """
    Call Claude with the extraction prompt.
    Returns (response_text, input_tokens, output_tokens).
    Raises on unrecoverable failure.
    """
    user_msg = (
        "Extract a wiki article from the following AUTOSAR document chunk.\n\n"
        f"CHUNK TEXT:\n{chunk_text[:40000]}"   # hard cap for safety
    )
    for attempt in range(1, MAX_RETRIES + 1):
        try:
            msg = client.messages.create(
                model=model,
                max_tokens=4096,
                system=system_prompt,
                messages=[{"role": "user", "content": user_msg}],
            )
            text = msg.content[0].text if msg.content else ""
            return text, msg.usage.input_tokens, msg.usage.output_tokens
        except anthropic.RateLimitError:
            if attempt < MAX_RETRIES:
                delay = RETRY_BASE_DELAY * attempt
                print(f"    [RATE LIMIT] Retry {attempt}/{MAX_RETRIES} in {delay}s...")
                time.sleep(delay)
            else:
                raise
        except anthropic.APIError as e:
            if attempt < MAX_RETRIES:
                print(f"    [API ERROR] {e} — retry {attempt}/{MAX_RETRIES}")
                time.sleep(RETRY_BASE_DELAY)
            else:
                raise


# ---------------------------------------------------------------------------
# Article parsing & writing
# ---------------------------------------------------------------------------

SLUG_RE = re.compile(r"^slug:\s*[\"']?([a-z0-9][a-z0-9\-]*)[\"']?", re.MULTILINE)


def extract_slug(text: str, fallback: str) -> str:
    m = SLUG_RE.search(text)
    return m.group(1) if m else fallback


def normalize_frontmatter(text: str) -> str:
    """Ensure response begins with a YAML frontmatter block."""
    text = text.strip()
    if text.startswith("---"):
        return text
    idx = text.find("---")
    if idx != -1:
        return text[idx:]
    # Wrap with a minimal failed-extraction header
    return "---\ntitle: \"extraction-failed\"\nstatus: \"failed\"\n---\n\n" + text


def write_article(slug: str, content: str, cluster_folder: str, output_dir: Path) -> Path:
    """Write {cluster_folder}/{slug}.md.  Appends numeric suffix on collision."""
    dest = output_dir / cluster_folder
    dest.mkdir(parents=True, exist_ok=True)
    path = dest / f"{slug}.md"
    if path.exists():
        for i in range(2, 50):
            candidate = dest / f"{slug}-{i}.md"
            if not candidate.exists():
                path = candidate
                break
    path.write_text(content, encoding="utf-8")
    return path


# ---------------------------------------------------------------------------
# Extraction log helpers
# ---------------------------------------------------------------------------

def load_log(log_path: Path) -> dict:
    if log_path.exists():
        try:
            return json.loads(log_path.read_text(encoding="utf-8"))
        except Exception:
            pass
    return {"log": []}


def save_log(log: dict, log_path: Path) -> None:
    log_path.write_text(json.dumps(log, indent=2), encoding="utf-8")


def already_processed(doc_stem: str, log: dict) -> bool:
    return any(
        e.get("source_doc") == doc_stem and e.get("status") == "completed"
        for e in log.get("log", [])
    )


# ---------------------------------------------------------------------------
# Per-document processing
# ---------------------------------------------------------------------------

def process_document(
    doc_meta: dict,
    client: anthropic.Anthropic | None,
    output_dir: Path,
    model: str,
    dry_run: bool,
) -> dict:
    """Chunk, extract, and write articles for one document. Returns a log entry."""
    pdf_path  = output_dir / "input" / "pdfs" / doc_meta["filename"]
    stem      = doc_meta["stem"]
    doc_type  = doc_meta["doc_type"]
    release   = doc_meta["release"]
    cluster   = doc_meta["cluster_folder"]
    cluster_d = doc_meta["cluster_display"]
    total_pp  = doc_meta["page_count"]
    today     = datetime.now(timezone.utc).date().isoformat()

    print(f"\n  [{stem}]  {total_pp} pages  cluster={cluster_d}")

    # Detect section boundaries and build chunks
    print(f"    Detecting sections ... ", end="", flush=True)
    boundaries = detect_section_starts(pdf_path)
    chunks = build_chunks(total_pp, boundaries)
    chunks = [c for c in chunks if (c["end"] - c["start"]) >= CHUNK_MIN_PAGES]
    print(f"{len(boundaries)} section starts -> {len(chunks)} chunks")

    articles_created: list[str] = []
    tok_in_total = tok_out_total = 0
    issues: list[str] = []

    for ci, chunk in enumerate(chunks):
        start, end  = chunk["start"], chunk["end"]
        heading     = chunk["heading"]
        page_range  = f"{start + 1}-{end}"
        label       = f"    chunk {ci + 1:>2}/{len(chunks)} pp {page_range:<8}"

        print(f"{label} '{heading[:45]}' ... ", end="", flush=True)

        if dry_run:
            print("[DRY RUN]")
            continue

        # Extract text
        chunk_text = extract_chunk_text(pdf_path, start, end)
        if chunk_text.startswith("TEXT_EXTRACTION_ERROR"):
            print(f"[SKIP] {chunk_text}")
            issues.append(f"pp {page_range}: text extraction failed")
            continue

        # Build prompt
        system_prompt = SYSTEM_PROMPT_TEMPLATE.format(
            doc_name      = stem,
            doc_type      = doc_type,
            doc_version   = release,
            page_range    = page_range,
            cluster       = cluster_d,
            section_title = heading,
            today         = today,
        )

        # Call Claude
        try:
            response, tok_in, tok_out = call_claude(client, system_prompt, chunk_text, model)
            tok_in_total  += tok_in
            tok_out_total += tok_out
        except Exception as e:
            print(f"[API FAIL] {e}")
            issues.append(f"pp {page_range}: API failed — {e}")
            fallback_slug = f"{stem[:20].lower().replace('_', '-')}-p{start + 1}-stub"
            stub = (
                f"---\ntitle: \"extraction-stub\"\nslug: \"{fallback_slug}\"\n"
                f"doc_source: \"{stem}\"\nstatus: \"failed\"\n"
                f"notes: \"API call failed: {e}\"\n---\n\n# Extraction Failed\n"
            )
            path = write_article(fallback_slug, stub, cluster, output_dir)
            articles_created.append(fallback_slug)
            print(f"[STUB → {path.name}]")
            continue

        # Write article
        response = normalize_frontmatter(response)
        fallback_slug = f"{stem[:20].lower().replace('_', '-')}-p{start + 1}"
        slug = extract_slug(response, fallback_slug)
        path = write_article(slug, response, cluster, output_dir)
        articles_created.append(slug)

        cost = tok_in * HAIKU_COST_IN + tok_out * HAIKU_COST_OUT
        print(f"→ {path.name}  ({tok_in}in/{tok_out}out  ${cost:.4f})")

    cost_usd = round(tok_in_total * HAIKU_COST_IN + tok_out_total * HAIKU_COST_OUT, 4)

    return {
        "timestamp":        datetime.now(timezone.utc).isoformat(),
        "source_doc":       stem,
        "pages_processed":  f"1-{total_pp}",
        "articles_created": articles_created,
        "uml_extracted":    0,   # Phase 3 will populate
        "uml_skipped":      0,
        "model_used":       model,
        "tokens_in":        tok_in_total,
        "tokens_out":       tok_out_total,
        "cost_usd":         cost_usd,
        "issues":           issues,
        "status":           "completed" if not dry_run else "dry_run",
    }


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------

DEFAULT_MODEL = "claude-haiku-4-5-20251001"


def main() -> None:
    parser = argparse.ArgumentParser(description="Phase 2 — First-Pass Extraction")
    parser.add_argument("--model",       default=DEFAULT_MODEL,
                        help=f"Claude model (default: {DEFAULT_MODEL})")
    parser.add_argument("--limit",       type=int, default=None,
                        help="Pilot: process only first N documents")
    parser.add_argument("--incremental", action="store_true",
                        help="Skip documents already completed in extraction log")
    parser.add_argument("--dry-run",     action="store_true",
                        help="Detect chunks and print plan without calling the API")
    parser.add_argument("--output-dir",  type=Path, default=Path("."),
                        help="Vault root (default: current directory)")
    parser.add_argument("--manifest",    type=Path, default=None,
                        help="Override path to document-manifest.json")
    args = parser.parse_args()

    # Load API key from .env (vault root first, then CWD)
    load_dotenv(str(args.output_dir / ".env"))
    load_dotenv(".env")

    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key and not args.dry_run:
        print("[ERROR] ANTHROPIC_API_KEY not set.")
        print("        Copy .env.example to .env and add your key:")
        print("          ANTHROPIC_API_KEY=sk-ant-...")
        sys.exit(1)

    # Load document manifest
    manifest_path = args.manifest or (args.output_dir / "_meta" / "document-manifest.json")
    if not manifest_path.exists():
        print(f"[ERROR] Manifest not found: {manifest_path}")
        print("        Run phase1_ingest.py first.")
        sys.exit(1)

    manifest  = json.loads(manifest_path.read_text(encoding="utf-8"))
    documents = manifest["documents"]

    if args.limit:
        documents = documents[: args.limit]
        print(f"[PILOT] Limiting to {args.limit} document(s).")

    log_path       = args.output_dir / "_meta" / "extraction-log.json"
    extraction_log = load_log(log_path)

    if args.incremental:
        before    = len(documents)
        documents = [d for d in documents if not already_processed(d["stem"], extraction_log)]
        skipped   = before - len(documents)
        if skipped:
            print(f"[INCREMENTAL] Skipping {skipped} already-completed doc(s).")

    if not documents:
        print("Nothing to process.")
        sys.exit(0)

    print(f"\nPhase 2 — First-Pass Extraction")
    print(f"  Model     : {args.model}")
    print(f"  Documents : {len(documents)}")
    print(f"  Dry run   : {args.dry_run}")

    client = anthropic.Anthropic(api_key=api_key) if not args.dry_run else None

    total_articles = 0
    total_cost     = 0.0

    for doc in documents:
        entry = process_document(
            doc_meta   = doc,
            client     = client,
            output_dir = args.output_dir,
            model      = args.model,
            dry_run    = args.dry_run,
        )
        extraction_log["log"].append(entry)
        save_log(extraction_log, log_path)
        total_articles += len(entry["articles_created"])
        total_cost     += entry.get("cost_usd", 0.0)

    print()
    print("=" * 60)
    print("  Phase 2 — Complete")
    print("=" * 60)
    print(f"  Documents processed : {len(documents)}")
    print(f"  Articles created    : {total_articles}")
    print(f"  Total cost          : ${total_cost:.4f} USD")
    print()
    print("  Next step: python scripts/phase3_uml.py --limit <N>")
    print("=" * 60)


if __name__ == "__main__":
    main()