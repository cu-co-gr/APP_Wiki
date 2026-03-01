---
title: "Introduction to AUTOSAR Adaptive Platform Software Architecture"
slug: "exp-swa-introduction"
doc_source: "AUTOSAR_AP_EXP_SWArchitecture"
doc_version: "R25-11"
doc_type: "EXP"
page_range: "8-9"
section_ids: ["1"]
cluster: "PlatformDesign"
tags: ["adaptive-platform", "architecture", "ISO42010", "stakeholders", "objectives", "arc42"]
related: ["exp-swa-overview-and-goals", "exp-swa-architecture-constraints", "exp-swa-related-documentation"]
depends_on: []
implements: []
arxml_refs: []
uml_artifacts: []
status: "extracted"
extraction_date: "2026-02-28"
confidence: "high"
notes: ""
---

# Introduction to AUTOSAR Adaptive Platform Software Architecture

## Purpose
This document is an architecture description of the AUTOSAR Adaptive Platform conformant to ISO/IEC 42010. It describes the original architectural design of the platform with emphasis on how building blocks should interact, serving as a reference example for stack implementers while explicitly preserving their freedom to deviate from the described internal design.

## Scope & Boundaries
**Covers:** Objectives, document scope, and structure. Applies to the AUTOSAR Adaptive Platform and is recommended reading for working group members, stack vendors, and application developers.

**Does NOT cover:** Detailed module-level structural or behavioral architecture (unlike AUTOSAR Classic Platform). Internal interface specifications below the architectural level. Deep per-decision rationale — that is deferred to [[AUTOSAR_FO_EXP_SWArchitecturalDecisions]].

## Key Concepts
| Term | Definition |
|------|------------|
| **AUTOSAR Adaptive Platform** | A second AUTOSAR software platform targeting high-performance computing, flexible configuration, and OTA updates — complementary to Classic Platform. |
| **Architecture Description** | A description conformant to ISO/IEC 42010, addressing stakeholder concerns via defined viewpoints and architecture models. |
| **Stack Vendor** | An implementer of the AUTOSAR Adaptive Platform standard; free to choose internal designs as long as they comply with the binding specifications. |
| **Architecture Rationale** | Explanation and justification of key architectural decisions; high-level rationale is in this document, in-depth decisions are in EXP_SWArchitecturalDecisions. |
| **Functional Cluster** | The primary decomposition unit of the Adaptive Platform; each cluster encapsulates a coherent technical functionality. |

## Architecture
The Adaptive Platform is described as an automotive middleware standard — not a concrete implementation. The architecture deliberately provides degrees of freedom to stack vendors, unlike the more prescriptive AUTOSAR Classic Platform. Building blocks ([[Functional Clusters]]) and their interactions are described as recommendations reflecting the original design intent. The document follows an arc42-like structure:

- §4 — Overview and goals, quality goals, stakeholders
- §5 — Architecture constraints
- §6 — Quality requirements (ATAM-structured attribute tree)
- §7 — System context
- §8 — Solution strategy (SOA approach, design principles, patterns)
- §9–12 — Architecture views (building block, runtime/use-case, deployment)
- §13 — Cross-cutting concepts and patterns

## Requirements
| Req ID | Requirement | Rationale |
|--------|-------------|-----------|
| ISO/IEC 42010 | Architecture description shall conform to this standard | Ensures systematic coverage of stakeholder concerns, viewpoints, and correspondences |

## API / Interface
Not specified in source.

## Behavior & Constraints
The document explicitly acknowledges deliberate ambiguity in the term "architecture." For the Adaptive Platform, architecture refers to guidelines for applying the standard to concrete development projects, not to module-level definitions. A stack vendor may deviate from the internal designs described here as long as the binding AUTOSAR Adaptive Platform standard is met.

## Rationale & Design Notes
The tension between freedom and compatibility is a central theme. The Classic Platform chose strict layering to maximize exchangeability across implementations. The Adaptive Platform launched with a less strict approach to enable competition among stack vendors and broader property choices for users. This is a deliberate trade-off: more freedom in internals, standardized public APIs only.

The document serves as the record of "original design intent" so that even with freedom, vendors understand the intended coherence of the platform. The ISO/IEC 42010 framing ensures stakeholder concerns are systematically mapped to viewpoints, architecture rationale is preserved (critical for a distributed, multi-organization standardization effort), and known inconsistencies and gaps are tracked openly rather than hidden.

## Implementation Notes for C++
Not specified in source.

## Open Points / TBDs
- Quality Goals (§4.2) are deferred to a future version of the document; the currently un-prioritized list of quality attributes is in §6.1.

## Cross-References
- **Source:** AUTOSAR_AP_EXP_SWArchitecture R25-11, §1
- **Related specs:** AUTOSAR_FO_EXP_SWArchitecturalDecisions, ISO/IEC 42010:2011
- **Implements:**
- **ARXML:**