#!/usr/bin/env python3
"""
Phase 1 — Document Ingestion & Classification
AUTOSAR Adaptive Platform Knowledge Wiki

Scans ./input/pdfs/ and ./input/arxml/, extracts document metadata from
the first 3 pages of each PDF, classifies into clusters, and writes
_meta/document-registry.md with a full manifest.

Usage:
    python scripts/phase1_ingest.py [--input ./input/] [--limit N] [--output-dir .]
"""

import argparse
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

# Ensure Unicode output works on Windows terminals
if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

import pdfplumber

# ---------------------------------------------------------------------------
# Cluster classification rules
# ---------------------------------------------------------------------------

CLUSTER_RULES = [
    # (pattern_in_docname, cluster_folder, cluster_display_name)
    (r"SWS_ExecutionManagement|SWS_EM\b",         "foundation",       "Foundation"),
    (r"SWS_StateManagement|SWS_SM\b",             "foundation",       "Foundation"),
    (r"SWS_Watchdog",                              "foundation",       "Foundation"),
    (r"SWS_CoreTypes|SWS_Core\b",                  "foundation",       "Foundation"),
    (r"SWS_OS\b|SWS_OperatingSystem",             "foundation",       "Foundation"),
    (r"SWS_SOMEIP|SWS_SomeIp",                    "communication",    "Communication"),
    (r"SWS_COM\b|SWS_Communication",              "communication",    "Communication"),
    (r"SWS_NetworkManagement|SWS_NM\b",           "communication",    "Communication"),
    (r"SWS_UDPNm|SWS_IPNM",                       "communication",    "Communication"),
    (r"SWS_LogAndTrace|SWS_Log",                  "services",         "Services"),
    (r"SWS_Diagnostic|SWS_DM\b",                  "services",         "Services"),
    (r"SWS_TimeSync|SWS_TS\b",                    "services",         "Services"),
    (r"SWS_PersistencyManagement|SWS_PER\b",      "services",         "Services"),
    (r"SWS_Update|SWS_UCM",                       "services",         "Services"),
    (r"SWS_CryptoInterface|SWS_Crypto",           "security",         "Security"),
    (r"SWS_IAM\b|SWS_IdentityAccess",            "security",         "Security"),
    (r"SWS_SecOC",                                "security",         "Security"),
    (r"MOD_|TPS_Manifest",                        "methodology",      "Methodology"),
    (r"TPS_|TR_",                                 "methodology",      "Methodology"),
    (r"EXP_PlatformDesign|EXP_SWArch",            "platform-design",  "PlatformDesign"),
    (r"EXP_",                                     "platform-design",  "PlatformDesign"),
]

# Doc type detection
DOC_TYPE_PATTERNS = {
    "SWS": r"\bSWS\b|Software Specification",
    "EXP": r"\bEXP\b|Explanatory",
    "TPS": r"\bTPS\b|Template Specification",
    "MOD": r"\bMOD\b|Model",
    "TR":  r"\bTR\b|Technical Report",
}

# Cost estimates per page (USD) — from spec §10.1
COST_PER_PAGE = {
    "phase2_haiku":   0.0024,
    "phase3_sonnet":  0.0105,  # ~15% of pages have UML
    "phase4_haiku":   0.0007,
    "phase5_sonnet":  0.0114,  # foundation cluster only
}

# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def extract_header_text(pdf_path: Path, max_pages: int = 3) -> str:
    """Extract text from the first N pages of a PDF."""
    try:
        with pdfplumber.open(str(pdf_path)) as pdf:
            pages = pdf.pages[:max_pages]
            texts = []
            for page in pages:
                t = page.extract_text()
                if t:
                    texts.append(t)
            return "\n".join(texts)
    except Exception as e:
        return f"EXTRACTION_ERROR: {e}"


def detect_doc_type(filename: str, header_text: str) -> str:
    """Infer document type from filename and header text.

    AUTOSAR filenames follow the convention AUTOSAR_AP_<TYPE>_<Name>.pdf,
    so we check for the explicit type token first (most reliable), then
    fall back to header text scanning.
    """
    name_upper = filename.upper()
    # Priority 1: explicit token in filename (e.g. _SWS_, _EXP_, _TR_)
    for dtype in ["SWS", "EXP", "TPS", "MOD", "TR"]:
        if f"_{dtype}_" in name_upper or name_upper.endswith(f"_{dtype}"):
            return dtype
    # Priority 2: regex against header text
    for dtype, pattern in DOC_TYPE_PATTERNS.items():
        if re.search(pattern, header_text, re.IGNORECASE):
            return dtype
    return "UNKNOWN"


def detect_release_version(header_text: str, filename: str) -> str:
    """Extract AUTOSAR release version from header text or filename."""
    # Patterns: R22-11, R23-11, R24-11, R19-03, 22-11, AUTOSAR_R22-11, etc.
    patterns = [
        r"\bR(\d{2}-\d{2})\b",           # R22-11
        r"Release\s+(\d{2}-\d{2})\b",    # Release 22-11
        r"(\d{2}-\d{2})\s*\n",           # 22-11 on a line
        r"AUTOSAR_(\d+\.\d+)",           # AUTOSAR_22.11
        r"Version[:\s]+(\d+\.\d+\.\d+)", # Version x.y.z
    ]
    for p in patterns:
        m = re.search(p, header_text + "\n" + filename, re.IGNORECASE)
        if m:
            ver = m.group(1)
            # Normalize: if it looks like "22.11" -> "R22-11"
            if re.match(r"\d+\.\d+", ver) and not ver.startswith("R"):
                parts = ver.split(".")
                ver = f"R{parts[0]}-{parts[1]}"
            elif not ver.startswith("R"):
                ver = f"R{ver}"
            return ver
    return "UNKNOWN"


def classify_document(filename: str, header_text: str) -> tuple[str, str]:
    """Return (cluster_folder, cluster_display_name)."""
    for pattern, folder, display in CLUSTER_RULES:
        if re.search(pattern, filename, re.IGNORECASE):
            return folder, display
    # Fallback: check header text for SWS/EXP prefix clues
    for pattern, folder, display in CLUSTER_RULES:
        if re.search(pattern, header_text, re.IGNORECASE):
            return folder, display
    return "misc", "Misc"


def get_page_count(pdf_path: Path) -> int:
    """Return the number of pages in the PDF."""
    try:
        with pdfplumber.open(str(pdf_path)) as pdf:
            return len(pdf.pages)
    except Exception:
        return 0


def estimate_cost(page_count: int, cluster: str) -> dict:
    """Estimate processing costs for all phases."""
    p2 = page_count * COST_PER_PAGE["phase2_haiku"]
    p3 = page_count * 0.15 * COST_PER_PAGE["phase3_sonnet"]  # ~15% pages have UML
    p4 = page_count * COST_PER_PAGE["phase4_haiku"]
    p5 = page_count * COST_PER_PAGE["phase5_sonnet"] if cluster == "foundation" else 0.0
    return {
        "phase2_usd": round(p2, 4),
        "phase3_usd": round(p3, 4),
        "phase4_usd": round(p4, 4),
        "phase5_usd": round(p5, 4),
        "total_usd":  round(p2 + p3 + p4 + p5, 4),
    }


def match_arxml(doc_stem: str, arxml_files: list[Path]) -> list[str]:
    """Find ARXML files that likely correspond to this document."""
    matches = []
    doc_key = doc_stem.upper().replace("_", "").replace("-", "")
    for ax in arxml_files:
        ax_key = ax.stem.upper().replace("_", "").replace("-", "")
        # Simple heuristic: shared long prefix or doc_key in ax_key
        if doc_key[:12] in ax_key or ax_key[:12] in doc_key:
            matches.append(ax.name)
    return matches


# ---------------------------------------------------------------------------
# Main ingestion logic
# ---------------------------------------------------------------------------

def ingest(input_dir: Path, limit: int | None) -> list[dict]:
    pdf_dir = input_dir / "pdfs"
    arxml_dir = input_dir / "arxml"

    # Collect PDFs
    pdf_files = sorted(pdf_dir.glob("*.pdf")) if pdf_dir.exists() else []
    arxml_files = sorted(arxml_dir.glob("*.arxml")) if arxml_dir.exists() else []

    if not pdf_files:
        print(f"[WARN] No PDF files found in {pdf_dir}")

    if limit:
        pdf_files = pdf_files[:limit]
        print(f"[PILOT] Limiting to {limit} document(s).")

    documents = []

    for pdf_path in pdf_files:
        print(f"  Processing: {pdf_path.name} ... ", end="", flush=True)

        header_text = extract_header_text(pdf_path, max_pages=3)
        page_count  = get_page_count(pdf_path)
        doc_type    = detect_doc_type(pdf_path.stem, header_text)
        release     = detect_release_version(header_text, pdf_path.stem)
        cluster_folder, cluster_display = classify_document(pdf_path.stem, header_text)
        arxml_matches = match_arxml(pdf_path.stem, arxml_files)
        cost = estimate_cost(page_count, cluster_folder)

        doc = {
            "filename":       pdf_path.name,
            "stem":           pdf_path.stem,
            "doc_type":       doc_type,
            "release":        release,
            "page_count":     page_count,
            "cluster_folder": cluster_folder,
            "cluster_display": cluster_display,
            "arxml_matches":  arxml_matches,
            "cost_estimate":  cost,
            "status":         "pending",
        }
        documents.append(doc)
        print(f"{doc_type} | {release} | {cluster_display} | {page_count}pp | ${cost['total_usd']:.3f}")

    # Also list ARXML files
    arxml_docs = [
        {"filename": ax.name, "stem": ax.stem}
        for ax in arxml_files
    ]

    return documents, arxml_docs


def write_document_registry(documents: list[dict], arxml_docs: list[dict],
                             output_dir: Path, pilot_limit: int | None) -> None:
    """Write _meta/document-registry.md"""
    now = datetime.now(timezone.utc).isoformat()

    lines = [
        "---",
        f"generated: \"{now}\"",
        f"pilot_limit: {pilot_limit}",
        "---",
        "",
        "# Document Registry",
        "",
        f"Generated: {now}",
        "",
    ]

    if pilot_limit:
        lines += [
            f"> **PILOT MODE** — Limited to {pilot_limit} document(s).",
            "",
        ]

    # Group by cluster
    from collections import defaultdict
    by_cluster = defaultdict(list)
    for doc in documents:
        by_cluster[doc["cluster_display"]].append(doc)

    total_pages = sum(d["page_count"] for d in documents)
    total_cost  = sum(d["cost_estimate"]["total_usd"] for d in documents)

    lines += [
        "## Summary",
        "",
        f"| Item | Count |",
        f"|------|-------|",
        f"| Total documents (this batch) | {len(documents)} |",
        f"| Total pages (this batch) | {total_pages} |",
        f"| Estimated total cost (this batch) | ${total_cost:.3f} |",
        f"| ARXML files found | {len(arxml_docs)} |",
        "",
        "## Documents by Cluster",
        "",
    ]

    for cluster_name in sorted(by_cluster.keys()):
        docs = by_cluster[cluster_name]
        cluster_pages = sum(d["page_count"] for d in docs)
        cluster_cost  = sum(d["cost_estimate"]["total_usd"] for d in docs)

        lines += [
            f"### {cluster_name}",
            "",
            f"| Filename | Type | Release | Pages | ARXML | Est. Cost |",
            f"|----------|------|---------|-------|-------|-----------|",
        ]
        for doc in docs:
            arxml_str = ", ".join(doc["arxml_matches"]) if doc["arxml_matches"] else "—"
            lines.append(
                f"| `{doc['filename']}` | {doc['doc_type']} | {doc['release']} "
                f"| {doc['page_count']} | {arxml_str} | ${doc['cost_estimate']['total_usd']:.3f} |"
            )
        lines += [
            f"",
            f"**Cluster total:** {len(docs)} docs, {cluster_pages} pages, ${cluster_cost:.3f}",
            "",
        ]

    # ARXML section
    lines += [
        "## ARXML Files",
        "",
    ]
    if arxml_docs:
        lines += [
            "| Filename |",
            "|----------|",
        ]
        for ax in arxml_docs:
            lines.append(f"| `{ax['filename']}` |")
    else:
        lines.append("_No ARXML files found in input/arxml/_")
    lines.append("")

    # Cost breakdown table
    lines += [
        "## Cost Breakdown by Phase",
        "",
        "| Document | Ph2 Haiku | Ph3 Sonnet | Ph4 Haiku | Ph5 Sonnet | Total |",
        "|----------|-----------|------------|-----------|------------|-------|",
    ]
    for doc in documents:
        c = doc["cost_estimate"]
        lines.append(
            f"| `{doc['stem']}` | ${c['phase2_usd']:.4f} | ${c['phase3_usd']:.4f} "
            f"| ${c['phase4_usd']:.4f} | ${c['phase5_usd']:.4f} | ${c['total_usd']:.4f} |"
        )

    # Write
    registry_path = output_dir / "_meta" / "document-registry.md"
    registry_path.parent.mkdir(parents=True, exist_ok=True)
    registry_path.write_text("\n".join(lines), encoding="utf-8")
    print(f"\n[OK] Written: {registry_path}")


def write_manifest_json(documents: list[dict], arxml_docs: list[dict],
                        output_dir: Path, pilot_limit: int | None) -> None:
    """Write _meta/document-manifest.json for use by downstream scripts."""
    manifest = {
        "generated": datetime.now(timezone.utc).isoformat(),
        "pilot_limit": pilot_limit,
        "documents": documents,
        "arxml_files": arxml_docs,
    }
    manifest_path = output_dir / "_meta" / "document-manifest.json"
    manifest_path.write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    print(f"[OK] Written: {manifest_path}")


def print_summary(documents: list[dict], arxml_docs: list[dict]) -> None:
    from collections import Counter
    cluster_counts = Counter(d["cluster_display"] for d in documents)
    total_pages = sum(d["page_count"] for d in documents)
    total_cost  = sum(d["cost_estimate"]["total_usd"] for d in documents)

    print()
    print("=" * 60)
    print("  Phase 1 — Ingestion Summary")
    print("=" * 60)
    print(f"  Documents processed : {len(documents)}")
    print(f"  Total pages         : {total_pages}")
    print(f"  ARXML files         : {len(arxml_docs)}")
    print()
    print("  By cluster:")
    for cluster, count in sorted(cluster_counts.items()):
        pages = sum(d["page_count"] for d in documents if d["cluster_display"] == cluster)
        print(f"    {cluster:<20} {count:>3} docs  {pages:>5} pages")
    print()
    print(f"  Estimated total cost: ${total_cost:.3f} USD")
    print(f"    (Phase 2 Haiku + Phase 3 Sonnet UML + Phase 4 Haiku + Phase 5 Sonnet foundation)")
    print()
    print("  Next step: python scripts/phase2_extract.py --limit <N>")
    print("=" * 60)


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------

def main():
    parser = argparse.ArgumentParser(description="Phase 1 — Document Ingestion & Classification")
    parser.add_argument("--input",      type=Path, default=Path("./input"),      help="Input directory (default: ./input)")
    parser.add_argument("--output-dir", type=Path, default=Path("."),            help="Vault root (default: .)")
    parser.add_argument("--limit",      type=int,  default=None,                 help="Pilot mode: process only first N documents")
    args = parser.parse_args()

    print(f"Phase 1 — Document Ingestion & Classification")
    print(f"Input  : {args.input.resolve()}")
    print(f"Output : {args.output_dir.resolve()}")
    if args.limit:
        print(f"Limit  : {args.limit} documents (PILOT MODE)")
    print()

    documents, arxml_docs = ingest(args.input, args.limit)

    if not documents:
        print("[WARN] No documents to process. Exiting.")
        sys.exit(0)

    write_document_registry(documents, arxml_docs, args.output_dir, args.limit)
    write_manifest_json(documents, arxml_docs, args.output_dir, args.limit)
    print_summary(documents, arxml_docs)


if __name__ == "__main__":
    main()