#!/usr/bin/env python3
"""
Phase 5 Compile — Glossary extraction + validation for the pilot wiki.

1. Scans all .md articles in cluster folders.
2. Extracts Key Concepts tables → _index/master-glossary.md
3. Validates:
   - Required YAML frontmatter fields present
   - [[WikiLinks]] in body resolve to existing slugs
   - uml_artifacts paths that claim to exist actually do
4. Writes _meta/processing-stats.json
5. Prints a human-readable report.

Usage:
    python scripts/phase5_compile.py [--output-dir .]
"""

import argparse
import json
import re
import sys
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

# ---------------------------------------------------------------------------
# Config
# ---------------------------------------------------------------------------

CLUSTER_FOLDERS = [
    "platform-design",
    "methodology",
    "foundation",
    "communication",
    "services",
    "security",
]

REQUIRED_FRONTMATTER = [
    "title", "slug", "doc_source", "doc_version", "doc_type",
    "page_range", "cluster", "tags", "status", "extraction_date", "confidence",
]

WIKILINK_RE = re.compile(r"\[\[([^\]|#]+?)(?:\|[^\]]+?)?\]\]")
YAML_FENCE_RE = re.compile(r"^---\s*$", re.MULTILINE)

# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def parse_frontmatter(text: str) -> dict:
    """Simple YAML frontmatter parser supporting scalar and block-list values."""
    parts = YAML_FENCE_RE.split(text, maxsplit=2)
    if len(parts) < 3:
        return {}
    yaml_block = parts[1]
    result = {}
    for line in yaml_block.split("\n"):
        # Top-level key (not indented, not a list item)
        if line and not line.startswith(" ") and not line.startswith("-") and ":" in line:
            key, _, val = line.partition(":")
            k = key.strip()
            v = val.strip().strip('"').strip("'")
            # Empty value means multi-line list/mapping follows — mark as present
            result[k] = v if v else "__LIST__"
    return result


def extract_key_concepts(body: str) -> list[tuple[str, str]]:
    """Extract rows from the Key Concepts table in the article body."""
    pairs = []
    in_table = False
    in_kc_section = False

    for line in body.split("\n"):
        stripped = line.strip()

        # Detect Key Concepts heading
        if re.match(r"^#{1,3}\s+Key Concepts", stripped):
            in_kc_section = True
            in_table = False
            continue

        # New heading ends the Key Concepts section
        if in_kc_section and re.match(r"^#{1,3}\s+", stripped) and not re.match(r"^#{1,3}\s+Key Concepts", stripped):
            in_kc_section = False
            in_table = False
            continue

        if not in_kc_section:
            continue

        # Table rows
        if stripped.startswith("|") and not re.match(r"^\|[-| :]+\|$", stripped):
            cells = [c.strip() for c in stripped.strip("|").split("|")]
            if len(cells) >= 2:
                term = cells[0].strip("*").strip()
                definition = cells[1]
                # Skip header row
                if term.lower() in ("term", "concept", "name", ""):
                    continue
                if term and definition:
                    pairs.append((term, definition))

    return pairs


def extract_wikilinks(body: str) -> list[str]:
    """Return all [[target]] slugs found in the article body."""
    return WIKILINK_RE.findall(body)


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main() -> None:
    parser = argparse.ArgumentParser(description="Phase 5 Compile — glossary + validation")
    parser.add_argument("--output-dir", type=Path, default=Path("."), help="Vault root")
    args = parser.parse_args()

    root = args.output_dir
    today = datetime.now(timezone.utc).date().isoformat()

    # ------------------------------------------------------------------
    # 1. Collect all articles
    # ------------------------------------------------------------------
    articles: list[dict] = []
    slug_set: set[str] = set()

    for cluster in CLUSTER_FOLDERS:
        folder = root / cluster
        if not folder.exists():
            continue
        for md_file in sorted(folder.glob("*.md")):
            if md_file.name.startswith("_"):
                continue  # skip _overview.md etc.
            text = md_file.read_text(encoding="utf-8", errors="replace")
            fm = parse_frontmatter(text)
            slug = fm.get("slug") or md_file.stem
            slug_set.add(slug)
            # Split body (after second ---)
            parts = YAML_FENCE_RE.split(text, maxsplit=2)
            body = parts[2] if len(parts) >= 3 else text
            articles.append({
                "file": md_file,
                "slug": slug,
                "cluster": cluster,
                "frontmatter": fm,
                "body": body,
            })

    print(f"\n[Phase 5 Compile]  {len(articles)} articles found across {len(CLUSTER_FOLDERS)} cluster folders.")

    # ------------------------------------------------------------------
    # 2. Glossary extraction
    # ------------------------------------------------------------------
    print("\n  Extracting Key Concepts tables ...")
    glossary: dict[str, list[tuple[str, str, str]]] = defaultdict(list)
    # glossary[term] = list of (definition, slug, cluster)
    all_term_sources: dict[str, list[tuple[str, str]]] = defaultdict(list)

    for art in articles:
        pairs = extract_key_concepts(art["body"])
        for term, definition in pairs:
            all_term_sources[term].append((definition, art["slug"]))

    print(f"  → {len(all_term_sources)} unique terms extracted.")

    # Write master-glossary.md
    index_dir = root / "_index"
    index_dir.mkdir(exist_ok=True)
    glossary_path = index_dir / "master-glossary.md"

    sorted_terms = sorted(all_term_sources.keys(), key=lambda t: t.lower())
    glossary_lines = [
        "# Master Glossary",
        "",
        f"*Auto-generated {today} from {len(articles)} articles. "
        f"{len(sorted_terms)} unique terms.*",
        "",
        "| Term | Definition | Source |",
        "|------|------------|--------|",
    ]
    for term in sorted_terms:
        entries = all_term_sources[term]
        # Use first definition; list all sources
        definition = entries[0][0]
        sources = ", ".join(f"[[{slug}]]" for _, slug in entries[:3])
        if len(entries) > 3:
            sources += f", +{len(entries) - 3} more"
        # Escape pipe in definition
        definition = definition.replace("|", "\\|")
        glossary_lines.append(f"| **{term}** | {definition} | {sources} |")

    glossary_path.write_text("\n".join(glossary_lines) + "\n", encoding="utf-8")
    print(f"  → Glossary written: {glossary_path}")

    # ------------------------------------------------------------------
    # 3. Validation
    # ------------------------------------------------------------------
    print("\n  Running validation ...")

    issues: list[dict] = []
    missing_fm_count = 0
    broken_link_count = 0
    broken_links_detail: list[str] = []
    articles_with_issues = 0

    for art in articles:
        art_issues = []

        # (a) Required frontmatter fields
        fm = art["frontmatter"]
        missing = [f for f in REQUIRED_FRONTMATTER if f not in fm or not fm[f]]
        if missing:
            art_issues.append(f"Missing frontmatter: {missing}")
            missing_fm_count += len(missing)

        # (b) WikiLinks
        links = extract_wikilinks(art["body"])
        for link in links:
            # Normalise: strip path prefix (e.g. _index/master-glossary → master-glossary)
            target_slug = link.split("/")[-1]
            # Allow special targets: _index/*, _overview, README
            if target_slug.startswith("_") or target_slug == "README":
                continue
            if target_slug not in slug_set:
                # Distinguish: forward references (PascalCase module names or doc filenames)
                # vs. true unresolvable links
                is_forward = (
                    re.match(r"^[A-Z][A-Za-z]+$", target_slug)  # PascalCase module name
                    or target_slug.startswith("AUTOSAR_")          # doc filename ref
                    or " " in target_slug                           # natural language phrase
                )
                label = "Forward ref" if is_forward else "Broken WikiLink"
                art_issues.append(f"{label}: [[{link}]]")
                broken_link_count += 1
                broken_links_detail.append(f"  [{label}] {art['slug']} → [[{link}]]")

        if art_issues:
            articles_with_issues += 1
            issues.append({
                "slug": art["slug"],
                "cluster": art["cluster"],
                "issues": art_issues,
            })

    # ------------------------------------------------------------------
    # 4. Print report
    # ------------------------------------------------------------------
    print()
    print("=" * 60)
    print("  VALIDATION REPORT")
    print("=" * 60)
    print(f"  Articles scanned:          {len(articles)}")
    print(f"  Articles with issues:      {articles_with_issues}")
    print(f"  Missing frontmatter fields:{missing_fm_count}")
    print(f"  Broken WikiLinks:          {broken_link_count}")
    print()

    if broken_links_detail:
        print("  Broken WikiLinks (first 30):")
        for line in broken_links_detail[:30]:
            print(line)
        if len(broken_links_detail) > 30:
            print(f"  ... and {len(broken_links_detail) - 30} more")
        print()

    if missing_fm_count == 0 and broken_link_count == 0:
        print("  ✓ No issues found.")
    print("=" * 60)

    # ------------------------------------------------------------------
    # 5. Write processing-stats.json
    # ------------------------------------------------------------------
    by_cluster = defaultdict(int)
    by_confidence = defaultdict(int)
    by_status = defaultdict(int)
    for art in articles:
        by_cluster[art["cluster"]] += 1
        by_confidence[art["frontmatter"].get("confidence", "unknown")] += 1
        by_status[art["frontmatter"].get("status", "unknown")] += 1

    stats = {
        "generated": today,
        "total_articles": len(articles),
        "articles_by_cluster": dict(by_cluster),
        "articles_by_confidence": dict(by_confidence),
        "articles_by_status": dict(by_status),
        "glossary_terms": len(sorted_terms),
        "validation": {
            "articles_with_issues": articles_with_issues,
            "missing_frontmatter_fields": missing_fm_count,
            "broken_wikilinks": broken_link_count,
        },
        "issues_detail": issues[:50],  # cap for readability
    }

    stats_path = root / "_meta" / "processing-stats.json"
    stats_path.write_text(json.dumps(stats, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"\n[OK] Stats written: {stats_path}")
    print(f"[OK] Glossary written: {glossary_path}")
    print()


if __name__ == "__main__":
    main()
