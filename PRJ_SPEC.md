# AUTOSAR Adaptive Platform — Knowledge Wiki
## Technical Specification & Implementation Plan for Claude Code

**Version:** 1.0  
**Status:** Ready for Implementation  
**Target Executor:** Claude Code (agentic mode)  
**Human Author:** Project Owner  
**Document Purpose:** Complete implementation blueprint — Claude Code should be able to execute this end-to-end with minimal clarification.

---

## 1. Project Overview

### 1.1 Objective

Transform AUTOSAR Adaptive Platform PDF specifications and related artifacts into a structured, navigable knowledge base that serves two simultaneous purposes:

1. **Human wiki** — A navigable, searchable reference for engineers working with AUTOSAR Adaptive Platform, rendered in Obsidian.
2. **Machine-readable knowledge base** — Structured input for Claude Code follow-up projects, including state machine implementation in C++, API scaffolding, and architecture validation.

### 1.2 Source Material

| Type | Format | Source | Notes |
|------|--------|--------|-------|
| Specification documents | PDF | AUTOSAR Adaptive Platform release | Primary source |
| Explanatory documents | PDF | AUTOSAR Adaptive Platform release | Design rationale |
| UML figures | Rasterized images embedded in PDFs | Extracted during processing | Must be reconstructed |
| ARXML schemas | XML | AUTOSAR release package | Canonical model data — preferred over vision extraction |
| Other XML/JSON | Various | Release package | Supplementary |

**Input location (local):** `./input/` — provided by user per processing batch.  
**Release version:** To be confirmed per batch. Extract from document headers during Phase 1.

### 1.3 Non-Goals

- Processing AUTOSAR Classic Platform (separate project)
- Real-time synchronization with AUTOSAR.org
- Automatic publishing to web (Obsidian vault is the final artifact)
- Full formal verification of extracted requirements

---

## 2. Output Format Specification

### 2.1 Format Stack

| Layer | Format | Purpose |
|-------|--------|---------|
| Articles | Markdown (`.md`) + YAML frontmatter | Human readable, Claude readable |
| UML artifacts | PlantUML (`.puml`) + embedded Mermaid | Structured model data + visual render |
| Machine index | JSON (`.json`) | Fast lookup for Claude Code follow-up |
| Metadata | YAML frontmatter per article | Queryable without parsing body |

**Do NOT use:** LaTeX, HTML, AsciiDoc, Confluence markup, or plain text.

### 2.2 Vault Directory Structure

```
autosar-wiki/
├── README.md                          ← Project overview + navigation guide
├── _index/
│   ├── master-glossary.md             ← All AUTOSAR terms defined
│   ├── document-registry.md           ← All source docs, versions, extraction status
│   ├── concept-map.md                 ← High-level cluster relationships
│   └── requirements-index.md         ← All requirement IDs with backlinks
├── _meta/
│   ├── extraction-log.json            ← Machine-readable audit trail per document
│   ├── link-graph.json                ← Full concept graph for Claude Code use
│   ├── uml-registry.json             ← All UML artifacts with locations + confidence
│   └── processing-stats.json         ← Token counts, costs, timestamps
├── _templates/
│   ├── article-template.md            ← Standard article template
│   ├── overview-template.md           ← Cluster overview page template
│   └── extraction-prompt.md           ← The prompts used (for reproducibility)
├── _uml/
│   ├── state-machines/
│   │   └── *.puml
│   ├── class-diagrams/
│   │   └── *.puml
│   ├── sequence-diagrams/
│   │   └── *.puml
│   └── component-diagrams/
│       └── *.puml
├── foundation/
│   ├── _overview.md
│   ├── execution-management.md
│   ├── state-management.md
│   ├── ...
├── communication/
│   ├── _overview.md
│   ├── someip.md
│   ├── ...
├── services/
│   ├── _overview.md
│   └── ...
├── methodology/
│   ├── _overview.md
│   └── ...
└── input/                             ← Source files (gitignored, not part of wiki)
    ├── pdfs/
    ├── arxml/
    └── other/
```

### 2.3 Document Cluster Mapping

Claude Code must classify each source document into one of these clusters:

| Cluster | Folder | Typical Doc Types |
|---------|--------|-------------------|
| Foundation | `foundation/` | SWS_ExecutionManagement, SWS_StateManagement, SWS_Watchdog, SWS_CoreTypes |
| Communication | `communication/` | SWS_SOMEIP, SWS_COM, SWS_NetworkManagement |
| Services | `services/` | SWS_LogAndTrace, SWS_DiagnosticManagement, SWS_TimeSync |
| Methodology | `methodology/` | MOD_*, TPS_ManifestSpecification |
| Security | `security/` | SWS_CryptoInterface, SWS_IAM |
| Platform Design | `platform-design/` | EXP_PlatformDesign, EXP_SWArchitecture |

If a document does not clearly fit, create a new cluster folder and log it in `_meta/extraction-log.json`.

---

## 3. Article Schema

### 3.1 Standard Article — YAML Frontmatter

Every article MUST begin with this YAML block. All fields are required unless marked optional.

```yaml
---
# Identity
title: "<Human-readable concept name>"
slug: "<kebab-case-filename-without-extension>"

# Source traceability
doc_source: "<AUTOSAR document filename without extension>"
doc_version: "<release tag e.g. R22-11>"
doc_type: "<SWS | EXP | TPS | MOD | TR>"
page_range: "<e.g. 45-67>"
section_ids: ["<e.g. 4.3>", "<4.3.1>"]   # sections this article covers

# Classification
cluster: "<Foundation | Communication | Services | Methodology | Security | PlatformDesign>"
tags: []              # AUTOSAR concepts, C++ types, protocol names, etc.

# Knowledge graph
related: []           # slugs of related articles in this wiki
depends_on: []        # articles this concept requires to understand
implements: []        # standard or abstract concept this realizes
arxml_refs: []        # ARXML element names or schema paths (optional)

# UML artifacts (optional — omit section if none)
uml_artifacts: []
# Each entry:
#   - type: <state_machine | class_diagram | sequence_diagram | component_diagram>
#     id: "<unique_id>"
#     puml_file: "_uml/<type>/<id>.puml"
#     source_figure: "<e.g. Fig 4.3, p.47>"
#     extraction_method: "<vision | arxml | manual>"
#     confidence: "<high | medium | low | unverified>"

# Quality
status: "<extracted | reviewed | verified>"
extraction_date: "<ISO 8601 date>"
confidence: "<high | medium | low>"   # overall article confidence
notes: ""             # extraction issues, ambiguities, review flags (optional)
---
```

### 3.2 Standard Article — Body Template

```markdown
# {title}

## Purpose
*One to three sentences. What does this module/concept do and why does it exist in the Adaptive Platform? Write for an engineer encountering this for the first time.*

## Scope & Boundaries
What this module is responsible for. Explicitly state what it is NOT responsible for — AUTOSAR specs often have non-obvious boundary decisions.

## Key Concepts
Domain terms introduced or central to this section. Keep definitions precise.

| Term | Definition |
|------|------------|
| **Deterministic Client** | A process whose execution timing is... |

## Architecture
*How this fits into the broader Adaptive Platform. Reference related articles with [[WikiLinks]].*

Include the Mermaid diagram here if a UML artifact exists for this article:

```mermaid
stateDiagram-v2
    [*] --> Idle
    Idle --> Running : start
```

*Full PlantUML with guards/actions is in `_uml/state-machines/{id}.puml`.*

## Requirements
*Extract all requirement statements. Use the exact Requirement ID from the source.*

| Req ID | Requirement | Rationale |
|--------|-------------|-----------|
| [SWS_EM_00101] | The Execution Management shall... | |

## API / Interface
*For SWS documents — extract key API elements.*

| Element | Kind | Description |
|---------|------|-------------|
| `ara::exec::ExecutionClient` | Class | Provides lifecycle reporting to EM |

## Behavior & Constraints
Timing constraints, error handling, platform assumptions. Include any SHALL/SHOULD/MAY constraints not captured as formal requirements.

## Rationale & Design Notes
*Why key decisions were made. This is often in EXP documents — cross-reference them here.*

## Implementation Notes for C++
*Guidance relevant when implementing this concept in C++. Populated during enrichment phase or manually.*

## Open Points / TBDs
Anything marked as TBD, open, or unresolved in the source document.

## Cross-References
- **Source:** {doc_source} {doc_version}, §{section_ids}
- **Related specs:** [[{related_article_slug}]], ...
- **Implements:** [[{implements}]]
- **ARXML:** `{arxml_refs}`
```

### 3.3 Cluster Overview Page Template

Each cluster folder contains `_overview.md` with:

```markdown
---
title: "{Cluster} — Overview"
cluster: "{cluster}"
type: overview
articles:
  - slug: article-one
  - slug: article-two
---

# {Cluster} Cluster

## Cluster Purpose
...

## Module Map
```mermaid
graph TD
    A[Module A] --> B[Module B]
```

## Articles in this Cluster
| Article | Status | Key Concepts |
|---------|--------|--------------|
| [[article-one]] | extracted | ... |
```

---

## 4. UML Artifact Specification

### 4.1 PlantUML File Convention

Every `.puml` file must include a header block:

```plantuml
@startuml {artifact_id}
' Source: {doc_source} {doc_version}, {source_figure}
' Extraction method: {vision | arxml | manual}
' Confidence: {high | medium | low | unverified}
' Extracted: {ISO 8601 date}
' 
' AUTOSAR Adaptive Platform — {artifact_type}
' Module: {module_name}

' --- CONTENT BELOW THIS LINE ---

[*] --> Idle
Idle --> Running : ignition_detected / notify_em()
...

@enduml
```

### 4.2 Mermaid Embed Convention

Every article with a UML artifact MUST include a simplified Mermaid version inline for Obsidian rendering. Mermaid is a subset — omit guards and actions if syntax is unsupported:

```
```mermaid
stateDiagram-v2
    [*] --> Idle
    Idle --> Running : ignition_detected
```
```

**Rule:** If Mermaid cannot represent the full semantics, add a note: `*See _uml/{type}/{id}.puml for full model with guards and actions.*`

### 4.3 UML Extraction Decision Tree

```
For each figure in source PDF:
│
├── Is the figure a UML diagram? (state machine, class, sequence, component)
│   ├── NO  → Skip (architecture block diagrams are described in prose)
│   └── YES →
│       ├── Does a corresponding ARXML element exist?
│       │   ├── YES → Parse ARXML → generate PlantUML (preferred, high confidence)
│       │   └── NO  → Use Claude Vision extraction (see Section 7.2)
│       │
│       └── Save to _uml/{type}/{artifact_id}.puml
│           Add entry to article YAML frontmatter
│           Add Mermaid embed to article body
│           Log to _meta/uml-registry.json
```

### 4.4 UML Confidence Levels

| Level | Meaning | Action required |
|-------|---------|-----------------|
| `high` | From ARXML or very clean figure, all elements captured | None |
| `medium` | Vision extraction, figure legible, minor elements uncertain | Flag for human review |
| `low` | Figure complex or degraded, likely missing elements | Must be human-verified before use in codegen |
| `unverified` | Extracted but not cross-checked against source | Do not use for C++ generation |

---

## 5. Machine Index Specification

### 5.1 `_meta/link-graph.json`

This is the primary input for Claude Code follow-up projects.

```json
{
  "version": "1.0",
  "generated": "<ISO 8601>",
  "release": "<AUTOSAR release tag>",
  "nodes": [
    {
      "slug": "execution-management",
      "title": "Execution Management",
      "cluster": "Foundation",
      "doc_source": "AUTOSAR_AP_SWS_ExecutionManagement",
      "tags": ["execution", "lifecycle", "ara::exec"],
      "uml_artifacts": ["em_lifecycle_sm", "em_class_diagram"],
      "status": "extracted"
    }
  ],
  "edges": [
    {
      "from": "execution-management",
      "to": "state-management",
      "type": "depends_on"
    },
    {
      "from": "execution-management",
      "to": "application-lifecycle",
      "type": "implements"
    }
  ]
}
```

### 5.2 `_meta/uml-registry.json`

```json
{
  "artifacts": [
    {
      "id": "em_lifecycle_sm",
      "type": "state_machine",
      "module": "execution-management",
      "puml_file": "_uml/state-machines/em_lifecycle_sm.puml",
      "source_figure": "Fig 4.3, p.47",
      "source_doc": "AUTOSAR_AP_SWS_ExecutionManagement",
      "extraction_method": "vision",
      "confidence": "medium",
      "states": ["Idle", "Running", "Terminating", "Fault"],
      "extracted": "<ISO 8601 date>"
    }
  ]
}
```

### 5.3 `_meta/extraction-log.json`

Append one entry per processed document chunk:

```json
{
  "log": [
    {
      "timestamp": "<ISO 8601>",
      "source_doc": "AUTOSAR_AP_SWS_ExecutionManagement",
      "pages_processed": "40-67",
      "articles_created": ["execution-management", "function-group"],
      "uml_extracted": 2,
      "uml_skipped": 1,
      "model_used": "claude-haiku-4-5-20251001",
      "tokens_in": 16400,
      "tokens_out": 8200,
      "cost_usd": 0.046,
      "issues": ["Fig 4.7 too small to extract reliably — marked low confidence"]
    }
  ]
}
```

---

## 6. Implementation Phases

### Phase 0 — Environment Setup
**Executor:** Claude Code  
**Inputs:** This specification document  
**Outputs:** Project scaffold, dependency check, template files

Tasks:
1. Create full vault directory structure as defined in Section 2.2
2. Install Python dependencies: `pip install pdfplumber pymupdf lxml pillow anthropic --break-system-packages`
3. Verify `plantuml.jar` is available or install via `apt`
4. Write `_templates/article-template.md` from Section 3.2
5. Write `_templates/extraction-prompt.md` containing the Phase 2 extraction prompt verbatim
6. Initialize `_meta/extraction-log.json`, `_meta/link-graph.json`, `_meta/uml-registry.json` with empty structures
7. Print dependency status report

**Success criterion:** All directories exist, all dependencies importable, template files written.

---

### Phase 1 — Document Ingestion & Classification
**Executor:** Claude Code (Python script)  
**Inputs:** `./input/pdfs/`, `./input/arxml/`  
**Outputs:** `_meta/document-registry.md`, classified document manifest

Tasks:
1. Scan `./input/pdfs/` for all PDF files
2. For each PDF:
   - Extract first 3 pages as text (document header contains doc type, version, release)
   - Parse: document name, doc type (SWS/EXP/TPS/MOD/TR), release version, page count
   - Assign to cluster (see Section 2.3 mapping table)
   - Extract page count and estimate processing cost
3. Scan `./input/arxml/` — list all ARXML files and attempt to match to PDF documents
4. Write `_meta/document-registry.md` with full manifest
5. Print summary: document count by cluster, total pages, estimated cost at Haiku rates

**Script:** `scripts/phase1_ingest.py`

---

### Phase 2 — First-Pass Extraction (Haiku)
**Executor:** Claude Code (Python script calling Anthropic API)  
**Model:** `claude-haiku-4-5-20251001`  
**Inputs:** Classified document manifest from Phase 1  
**Outputs:** Raw `.md` article files in cluster folders

Processing strategy:
- Chunk PDF by section headings (detected via font size change or explicit heading patterns)
- Each chunk = one API call
- Target chunk size: 8–12 pages or one major section, whichever is smaller
- System prompt: See Section 7.1
- Output: One `.md` file per major concept/section

For each chunk:
1. Extract text with `pdfplumber`
2. Extract page images with `pymupdf` (300dpi, for vision pass)
3. Call Haiku with extraction system prompt
4. Parse response into YAML frontmatter + body
5. Write to `{cluster}/{slug}.md`
6. Append to extraction log

**Script:** `scripts/phase2_extract.py`  
**Error handling:** If API call fails, log and continue. Write a stub article with `status: failed` for retry.

---

### Phase 3 — UML Figure Extraction
**Executor:** Claude Code (Python script calling Anthropic API with vision)  
**Model:** `claude-sonnet-4-6` (vision quality needed)  
**Inputs:** Page images from Phase 2, ARXML files  
**Outputs:** `.puml` files in `_uml/`, updated article frontmatter

Processing strategy:
- **ARXML first:** For every UML figure, check if a matching ARXML element exists. Parse it directly. Skip vision for these.
- **Vision for remainder:** Send page image to Claude with UML extraction prompt (Section 7.2)
- Write `.puml` file with header block per Section 4.1
- Insert Mermaid embed into article body per Section 4.2
- Update article YAML `uml_artifacts` array
- Append to `_meta/uml-registry.json`

**Script:** `scripts/phase3_uml.py`

---

### Phase 4 — Cross-Linking Pass
**Executor:** Claude Code (Python script calling Anthropic API)  
**Model:** `claude-haiku-4-5-20251001`  
**Inputs:** All extracted `.md` articles  
**Outputs:** Updated articles with `[[WikiLinks]]`, populated `related` and `depends_on` YAML fields, `_meta/link-graph.json`

Tasks:
1. Build a concept index: for each article, extract title + tags
2. Scan every article body for mentions of other article titles or slugs
3. Inject `[[slug]]` Obsidian wiki links where references appear
4. Update `related:` YAML field for bidirectional linking
5. Call Haiku once per cluster with the concept index to infer non-obvious `depends_on` relationships
6. Write final `_meta/link-graph.json`
7. Build `_index/requirements-index.md` by scanning all `[SWS_*]` requirement IDs

**Script:** `scripts/phase4_crosslink.py`

---

### Phase 5 — Quality Enrichment (Selective Sonnet)
**Executor:** Claude Code (Python script calling Anthropic API)  
**Model:** `claude-sonnet-4-6`  
**Inputs:** All articles, `_meta/extraction-log.json` (for confidence scores)  
**Scope:** Top 15–20 articles by importance + all `confidence: low` articles

Tasks:
1. Identify articles in `foundation/` cluster — these get enrichment pass
2. For each: re-read source PDF section, improve Purpose, add Implementation Notes for C++, deepen Rationale
3. For `confidence: low` articles: attempt re-extraction with better chunking
4. Generate cluster `_overview.md` pages per Section 3.3
5. Generate `_index/master-glossary.md` from all Key Concepts tables
6. Generate `README.md` for the vault

**Script:** `scripts/phase5_enrich.py`

---

### Phase 6 — Validation & Publishing
**Executor:** Claude Code  
**Inputs:** Complete vault  
**Outputs:** Validated vault + `_meta/processing-stats.json`

Tasks:
1. Check all `[[WikiLinks]]` resolve to existing articles — log broken links
2. Check all `puml_file` paths in YAML frontmatter exist
3. Check all articles have required frontmatter fields
4. Validate `_meta/link-graph.json` references only existing slugs
5. Run `plantuml -syntax` on all `.puml` files — log syntax errors
6. Write `_meta/processing-stats.json`: total articles, total UML artifacts, total tokens, total cost, broken links count
7. Print final report

**Script:** `scripts/phase6_validate.py`

---

## 7. Extraction Prompts

### 7.1 Phase 2 — Article Extraction Prompt (System)

```
You are extracting structured knowledge from AUTOSAR Adaptive Platform specification documents.
Your output will be used as a wiki article and as machine-readable input for C++ code generation.

DOCUMENT CONTEXT:
- Document: {doc_name}
- Doc type: {doc_type} (SWS=Software Specification, EXP=Explanatory, TPS=Template, MOD=Model)
- Release: {doc_version}
- Pages: {page_range}
- Cluster: {cluster}

OUTPUT FORMAT:
Produce a single Markdown file matching EXACTLY the template below.
Do not add sections not in the template.
Do not omit required sections — write "Not specified in source." if absent.

YAML FRONTMATTER RULES:
- slug: kebab-case, derived from the primary concept name
- tags: include ara:: namespace if relevant, protocol names, C++ type names
- related: leave empty [] — will be populated in cross-linking pass
- confidence: high if all requirements and API elements captured; medium if some figures unclear; low if major sections ambiguous

REQUIREMENT EXTRACTION RULES:
- Capture every SHALL, SHOULD, MAY statement with its [SWS_XX_NNNNN] ID
- If a requirement has no ID, note it as [NO_ID] in the table
- Do not paraphrase requirements — use the exact text from the source

UML RULES:
- If the chunk contains UML figures, note each one in the YAML uml_artifacts array
- Set extraction_method to "pending_vision" — the UML pass will handle these separately
- Do NOT attempt to describe UML content in prose

ARTICLE TEMPLATE:
{insert full template from Section 3.2}
```

### 7.2 Phase 3 — UML Vision Extraction Prompt

```
You are extracting a UML diagram from an AUTOSAR specification figure.
Output ONLY valid PlantUML syntax. No explanation, no markdown fences, no prose.

DIAGRAM TYPE: {diagram_type}
SOURCE: {doc_name}, {source_figure}
MODULE: {module_name}

EXTRACTION RULES:
1. Capture ALL states, transitions, guards, and actions visible in the figure
2. Use exact AUTOSAR terminology — do not rename states or events
3. For state machines: use PlantUML stateDiagram syntax (@startuml ... @enduml)
4. For class diagrams: use PlantUML class syntax
5. For sequence diagrams: use PlantUML sequence syntax
6. If a label is illegible: write ' ILLEGIBLE: {position description} as a comment
7. If the figure is too complex for a single PlantUML block, split into sub-diagrams named {id}_part1, {id}_part2

Begin your output with @startuml and end with @enduml.
The first line after @startuml must be the header comment block:
' Source: {doc_name} {doc_version}, {source_figure}
' Extraction method: vision
' Confidence: {your assessment: high|medium|low}
```

### 7.3 Phase 5 — C++ Implementation Notes Enrichment Prompt

```
You are enriching an AUTOSAR wiki article with C++ implementation guidance.
The article describes: {title} from {doc_source}.

Add content to the "Implementation Notes for C++" section only.
Do not modify any other section.

Address these questions if the source material supports them:
1. What C++ standard library or Adaptive Platform ara:: types are used?
2. What concurrency patterns apply? (threads, executors, futures)
3. What RAII patterns are appropriate?
4. What are the common implementation pitfalls engineers encounter?
5. If a state machine exists: sketch the recommended C++ pattern (std::variant, sc::State, or table-driven)

Base your answer on the article content provided. Do not invent requirements.
```

---

## 8. C++ Code Generation Contract

This section defines how a follow-up Claude Code project consumes the wiki.

### 8.1 State Machine Generation Input Contract

A follow-up project generating C++ state machines SHALL:

1. Read `_meta/uml-registry.json` to find all state machine artifacts with `confidence: high` or `confidence: medium`
2. For each, read the corresponding `.puml` file
3. Read the parent article's `Implementation Notes for C++` section
4. Generate C++ using the pattern: `std::variant` for simple state machines, table-driven for machines with >10 states

### 8.2 Expected C++ Output Structure

For each state machine artifact `{id}`:

```
generated/
└── {module_slug}/
    ├── {id}_states.hpp        ← State enum + state data types
    ├── {id}_transitions.hpp   ← Transition table
    ├── {id}_machine.hpp       ← State machine class
    ├── {id}_machine.cpp       ← Implementation
    └── {id}_test.cpp          ← Basic unit test scaffold
```

### 8.3 Traceability

Every generated file SHALL include a header comment:

```cpp
/**
 * Generated from AUTOSAR wiki artifact: {id}
 * Source: {doc_source} {doc_version}, {source_figure}
 * PlantUML: _uml/state-machines/{id}.puml
 * Wiki article: {cluster}/{slug}.md
 * Confidence: {confidence}
 * Generated: {ISO 8601}
 *
 * DO NOT EDIT — regenerate from source PlantUML
 */
```

---

## 9. Running the Pipeline

### 9.1 Prerequisites

```bash
# Python packages
pip install pdfplumber pymupdf lxml pillow anthropic --break-system-packages

# PlantUML (for validation)
apt-get install plantuml   # or download plantuml.jar

# Set API key
export ANTHROPIC_API_KEY=<your key>
```

### 9.2 Execution Order

```bash
# One-time setup
python scripts/phase0_setup.py

# Per batch of input documents
python scripts/phase1_ingest.py --input ./input/
python scripts/phase2_extract.py --model claude-haiku-4-5-20251001
python scripts/phase3_uml.py --model claude-sonnet-4-6
python scripts/phase4_crosslink.py --model claude-haiku-4-5-20251001
python scripts/phase5_enrich.py --model claude-sonnet-4-6 --scope foundation
python scripts/phase6_validate.py

# Review report
cat _meta/processing-stats.json
```

### 9.3 Incremental Processing

The pipeline supports incremental runs. Each script checks `_meta/extraction-log.json` before processing a document. If a document appears in the log with status `completed`, it is skipped unless `--force` is passed.

```bash
# Process only new documents added to ./input/
python scripts/phase2_extract.py --model claude-haiku-4-5-20251001 --incremental
```

### 9.4 Pilot Run (Recommended First Step)

Before full corpus processing, run a pilot on 2–3 documents:

```bash
python scripts/phase1_ingest.py --input ./input/ --limit 3
python scripts/phase2_extract.py --limit 3
python scripts/phase3_uml.py --limit 3
# Review output quality before committing to full run
```

---

## 10. Cost & Token Budget

### 10.1 Per-Document Estimates

| Phase | Model | Input tok/page | Output tok/page | Cost/page (USD) |
|-------|-------|---------------|-----------------|-----------------|
| Phase 2 extraction | Haiku | 700 | 450 | $0.0024 |
| Phase 3 UML (vision) | Sonnet | 1,500 | 400 | $0.0105 |
| Phase 4 cross-linking | Haiku | 200 | 100 | $0.0007 |
| Phase 5 enrichment | Sonnet | 800 | 600 | $0.0114 |

### 10.2 Full Corpus Budget (Estimated)

| Item | Estimate |
|------|----------|
| Total pages (AP Foundation subset) | 500–1,000 |
| Phase 2 (all pages, Haiku) | $1.20–$2.40 |
| Phase 3 (UML figures ~15% of pages, Sonnet) | $0.80–$1.60 |
| Phase 4 (all articles, Haiku) | $0.35–$0.70 |
| Phase 5 (foundation cluster only, Sonnet) | $0.90–$1.80 |
| Contingency (retries, re-runs) | $1.00 |
| **Total estimated** | **$4–8** |

Token usage is logged per-run in `_meta/extraction-log.json` and summarized in `_meta/processing-stats.json`.

---

## 11. Known Risks & Mitigations

| Risk | Likelihood | Mitigation |
|------|------------|------------|
| PDF text extraction fails (scanned pages) | Low for AUTOSAR PDFs | Fall back to pymupdf OCR mode |
| UML figure too small/complex for vision | Medium | Mark `confidence: low`, flag for manual |
| Section chunking splits a concept across calls | Medium | Overlap chunks by 1 page; deduplicate in post |
| Requirement IDs missing from extracted text | Low | Regex scan raw text as backup; log mismatches |
| ARXML schema version mismatch | Medium | Log ARXML parse errors; fall back to vision |
| PlantUML syntax error in generated file | Low | Phase 6 validation catches; log for review |

---

## 12. Glossary of Key Terms Used in This Spec

| Term | Meaning |
|------|---------|
| SWS | Software Specification — normative AUTOSAR spec document |
| EXP | Explanatory document — design rationale, non-normative |
| TPS | Template Specification |
| MOD | Model document |
| ARXML | AUTOSAR XML — machine-readable model format |
| PlantUML | Text-based UML tool; `.puml` files |
| Mermaid | Browser-native diagram format; renders in Obsidian |
| Slug | URL-safe article identifier (kebab-case) |
| Cluster | Top-level functional grouping of AUTOSAR modules |
| Confidence | Extraction quality assessment: high / medium / low / unverified |
| WikiLink | Obsidian `[[slug]]` syntax for inter-article links |