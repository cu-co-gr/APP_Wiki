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

# {title}

## Purpose
*One to three sentences. What does this module/concept do and why does it exist in the Adaptive Platform? Write for an engineer encountering this for the first time.*

## Scope & Boundaries
What this module is responsible for. Explicitly state what it is NOT responsible for — AUTOSAR specs often have non-obvious boundary decisions.

## Key Concepts
Domain terms introduced or central to this section. Keep definitions precise.

| Term | Definition |
|------|------------|
| **Term** | Definition here |

## Architecture
*How this fits into the broader Adaptive Platform. Reference related articles with [[WikiLinks]].*

<!-- Include Mermaid diagram here if a UML artifact exists for this article -->

## Requirements
*Extract all requirement statements. Use the exact Requirement ID from the source.*

| Req ID | Requirement | Rationale |
|--------|-------------|-----------|
| [SWS_XX_NNNNN] | The module shall... | |

## API / Interface
*For SWS documents — extract key API elements.*

| Element | Kind | Description |
|---------|------|-------------|
| `ara::namespace::Class` | Class | Description |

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