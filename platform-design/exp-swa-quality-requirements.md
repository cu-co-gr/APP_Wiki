---
title: "Quality Requirements of the AUTOSAR Adaptive Platform"
slug: "exp-swa-quality-requirements"
doc_source: "AUTOSAR_AP_EXP_SWArchitecture"
doc_version: "R25-11"
doc_type: "EXP"
page_range: "18-21"
section_ids: ["6"]
cluster: "PlatformDesign"
tags: ["quality-attributes", "ATAM", "functional-suitability", "reliability", "security", "maintainability", "portability", "usability", "performance", "compatibility"]
related: ["exp-swa-overview-and-goals", "exp-swa-architecture-constraints", "exp-swa-solution-strategy"]
depends_on: []
implements: []
arxml_refs: []
uml_artifacts: []
status: "extracted"
extraction_date: "2026-02-28"
confidence: "high"
notes: "Quality scenarios (§6.2) are explicitly stated as not yet defined. The attribute tree is the primary content."
---

# Quality Requirements of the AUTOSAR Adaptive Platform

## Purpose
This section defines quality attributes for the AUTOSAR Adaptive Platform organized using the Architecture Tradeoff Analysis Method (ATAM) quality attribute tree structure. Three stakeholder-aligned categories are used: the standard itself, the platform stack implementation, and Adaptive Applications. Quality scenarios (§6.2) are currently undefined.

## Scope & Boundaries
**Covers:** Quality attribute tree organized into three tiers (Standard, Stack, Application), with leaf-level quality attributes for each. The ATAM-based framework for identifying trade-offs and sensitivity points.

**Does NOT cover:** Concrete quality scenarios with measurable thresholds (§6.2 is explicitly empty). Mapping of quality attributes to specific architecture decisions (this is done implicitly through the solution strategy in §8).

## Key Concepts
| Term | Definition |
|------|------------|
| **ATAM** | Architecture Tradeoff Analysis Method — a systematic approach to architecture evaluation using quality attribute trees and scenarios. |
| **Quality Attribute Tree** | A hierarchical decomposition of quality concerns into specific, assessable attributes, one tree per stakeholder category. |
| **Quality Scenario** | A concrete, measurable description of how a system reacts to a stimulus in a given situation; used to operationalize quality attributes. |
| **Freedom from Interference** | Safety concept requiring that one component's failure cannot propagate to corrupt another; relevant to the reliability quality attribute. |
| **Source Code Compatibility** | The property that an Adaptive Application can be recompiled and run on a different stack implementation without modifying source code. |

## Architecture
Quality attributes are organized by stakeholder impact:

- **Standard quality attributes** may directly affect the AP architecture.
- **Stack quality attributes** may indirectly affect the AP architecture (through implementation requirements).
- **Application quality attributes** transitively affect the AP architecture.

This three-tier model acknowledges that the standard, a concrete stack, and applications built on that stack all have distinct quality concerns that must be tracked separately.

## Requirements
Not specified in source.

## API / Interface
Not specified in source.

## Behavior & Constraints

### 6.1.1 AUTOSAR Adaptive Platform Standard Quality Attributes

**Functional Suitability**
- Architecture shall reflect project objectives (POs) and be the consistent source for all specifications (completeness).
- Standard shall not contain elements not traceable to POs, CRs, or concepts.
- Standard shall contain at least one element derived from each PO, CR, or concept.

**Performance Efficiency**
- Specification shall allow for a run-time efficient implementation (CPU, RAM, ROM).

**Compatibility**
- Standard shall retain older versions of its elements in the face of change.
- Standard shall be interoperable with pre-existing standards, especially AUTOSAR Classic Platform and existing network protocols.
- Standard shall adopt new versions of pre-existing standards only after an impact analysis.

**Usability**
- Use of the standard shall be as easy as possible for suppliers and application developers.
- Holistic approach shall not be broken (avoid different approaches within one standard).
- Standard shall contain application sample code for all its elements.
- Standard shall contain documentation of use cases for its elements.
- Standard shall document the semantics of its elements.
- Standard shall document decisions, consequences, and implementation restrictions including rationale.
- Standard elements shall be easy to use and hard to misuse.
- Standard shall stick to pre-existing standards where no functional requirements are compromised.
- Standard shall be as stable as possible; changes shall be evolutionary, not disruptive.
- Architecture shall be the consistent source for all specifications (consistency).

**Reliability**
- Standard shall classify its elements with respect to safety relevance.
- Standard shall specify control flow restrictions between elements to achieve freedom from interference.
- Standard shall contain use-case-driven argumentation for safety scenarios usable as input to a safety case.

**Security**
- Standard shall specify data flow restrictions between elements and between applications.
- Standard shall classify its elements with respect to security sensitivity.
- Standard shall contain use-case-driven argumentation for security scenarios usable as input to a security case.

**Maintainability**
- Standard shall be maintainable without preventing introduction of new technologies.
- Impact set of a change shall be available.
- Standard shall be structured to minimize change impact.
- It shall be possible to drop/deprecate elements.
- New features shall be addable without redesigning the architecture; changes shall be local with low side effects.
- Maturity of parts of the standard shall be visible.
- Process shall enforce architectural impact analysis early in the change process.
- Process shall enforce minimizing changes (no similar functionality added multiple times).

**Portability**
- Applications shall be portable between different stack implementations and different machines.
- Architecture shall be scalable to the given project needs.

### 6.1.2 AUTOSAR Adaptive Platform Stack Quality Attributes

**Compatibility**
- Stack shall be capable of offering multiple versions of the same service.
- Stack instance shall be able to co-exist with other instances on different machines within the same vehicle.

**Usability**
- Stack shall explicitly document restrictions on application development that go beyond the standard.

**Maintainability**
- Stack shall be traceable to the contents of the standard.
- Stack shall support multiple versions of the same service.

**Portability**
- Stack shall be portable to different custom hardware.
- Stack shall provide mechanisms to replace parts.

### 6.1.3 AUTOSAR Adaptive Application Quality Attributes

**Usability**
- No Goal: An application developer shall NOT be able to supply custom implementation for pre-defined platform functionality (explicitly stated as a non-goal).

**Maintainability**
- Application shall explicitly state which parts of the standard it uses.

**Portability**
- An application based entirely on AUTOSAR Adaptive Platform (without custom extensions) shall be portable to another AP stack of the same version without modifications to the application source code (source code compatibility).

### 6.2 Quality Scenarios
There are currently no quality scenarios defined for the AUTOSAR Adaptive Platform.

## Rationale & Design Notes
The ATAM-structured quality attribute tree is the analytical foundation for all trade-off analysis in the architecture. The explicit three-tier categorization is significant:

- It acknowledges that the standard, a stack, and an application have fundamentally different quality concerns that must not be conflated.
- The "No Goal" in Application Usability (cannot supply custom implementations for pre-defined platform functionality) directly constrains the platform extension model — OEMs extend via defined Platform Extension Interfaces (§8.5.5), not by replacing platform functionality.
- The source code portability goal for applications drives the standardization of the public API surface and the prohibition on unstandardized application-visible interfaces.
- The reliability requirement for freedom from interference, combined with the absence of standardized internal interfaces (§5.1), creates a known gap: stack implementers must perform their own interference analysis. This is an intentional acknowledgment of the standard's current limits.
- The absence of quality scenarios (§6.2) is a known gap — the attribute tree exists but has not yet been operationalized with concrete measurable scenarios.

## Implementation Notes for C++
Not specified in source.

## Open Points / TBDs
- §6.2: No quality scenarios are currently defined. This is a known gap in the standard.
- §4.2: The prioritized list of top quality goals is deferred to a future version.

## Cross-References
- **Source:** AUTOSAR_AP_EXP_SWArchitecture R25-11, §6
- **Related specs:** ATAM Method for Architecture Evaluation (SEI Technical Report)
- **Implements:**
- **ARXML:**