# Phase 2 — Article Extraction System Prompt

This file contains the verbatim system prompt used in Phase 2 extraction (for reproducibility).

---

## System Prompt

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
[See _templates/article-template.md for the full template]
```

---

## Phase 3 — UML Vision Extraction Prompt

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

---

## Phase 5 — C++ Implementation Notes Enrichment Prompt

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