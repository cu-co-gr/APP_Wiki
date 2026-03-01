---
title: "Adaptive Methodology Library — High Level Architecture and System Design"
slug: "tr-meth-methodology-library-pp83-92"
doc_source: "AUTOSAR_AP_TR_Methodology"
doc_version: "R25-11"
doc_type: "TR"
page_range: "83-92"
section_ids: ["3", "3.1", "3.1.1", "3.1.2", "3.2", "3.2.1", "3.2.2"]
cluster: "Methodology"
tags: ["methodology-library", "high-level-architecture", "system-design", "task-definition", "work-product", "function-architecture", "abstract-platform-specification", "vehicle-software-architecture", "vehicle-hardware-architecture", "global-time-description", "network-management-description", "system-topology-description", "signal-to-service-translation", "function-group-description", "network-endpoint-description", "service-topology-description", "ARXML", "SPEM"]
related: ["tr-meth-use-cases-pp15-24", "tr-meth-use-cases-pp25-34", "tr-meth-methodology-library-pp93-102"]
depends_on: []
implements: []
arxml_refs: []
uml_artifacts: []
status: "extracted"
extraction_date: "2026-02-28"
confidence: "high"
notes: "Section 3 opens with the Adaptive Methodology Library overview. This chunk covers the formal task and work product definitions for High Level Architecture (§3.1) and System Design (§3.2) in tabular SPEM format."
---

# Adaptive Methodology Library — High Level Architecture and System Design

## Purpose

The Adaptive Methodology Library provides the formal, tabular definitions of all tasks (TaskDefinitions) and work products (Artifacts and Deliverables) referenced in the use case descriptions of Section 2. This chunk covers the library entries for **High Level Architecture** (§3.1) and **System Design** (§3.2), including all task-to-work-product relationships expressed using SPEM notation.

## Scope & Boundaries

Section 3 is the normative reference for all tasks and work products used throughout the methodology. Each entry specifies:
- The metamodel package path (AUTOSAR model namespace)
- A brief description and full description
- The artifact/deliverable kind (ARXML, non-AUTOSAR, source code, etc.)
- Relationship table (Produces, Consumes, In/out, ExtendedBy, Extends, Consumedby)

This chunk covers:
- **§3.1**: High Level Architecture — 5 tasks, 5 work products
- **§3.2**: System Design — 5 tasks, 6+ work products (including sub-artifacts of System Topology Description)

## Key Concepts

| Term | Definition |
|------|------------|
| TaskDefinition | SPEM element representing a reusable methodology task with defined inputs (Consumes) and outputs (Produces/In/out). |
| Deliverable | A work product that is a primary output — a formal artifact handed between organizations. |
| Artifact | A work product produced within a workflow step; may extend a Deliverable. |
| Produces | Relationship indicating a task creates a work product (1:1 multiplicity). |
| Consumes | Relationship indicating a task requires a work product as input. |
| In/out | Relationship indicating a task reads and potentially modifies a work product (bidirectional). |
| ExtendedBy | Relationship indicating which Artifacts refine or contribute to a Deliverable. |
| Extends | Relationship indicating an Artifact is a specialization of a Deliverable. |
| Consumedby | Relationship indicating which tasks consume a given work product. |

## Architecture

**High Level Architecture — Task hierarchy:**

| Task (Table #) | Produces | Relation |
|---|---|---|
| Define High Level Architecture (3.1) | Aggregates sub-tasks below | — |
| Develop Function Architecture (3.2) | Function Architecture | 1 |
| Develop Abstract Platform Specification (3.3) | Abstract Platform Specification | 1 |
| Develop Vehicle Software Architecture (3.4) | Vehicle Software Architecture | 1 |
| Develop Vehicle Hardware Architecture (3.5) | Vehicle Hardware Architecture | 1 |

**High Level Architecture — Work product hierarchy:**

| Work Product (Table #) | Kind | Extended By | Consumed By |
|---|---|---|---|
| High Level Architecture (3.6) | ARXML + non-AUTOSAR | Abstract Platform Specification, Function Architecture, Vehicle Hardware Architecture, Vehicle Software Architecture | Define System Topology, Identify Software Cluster |
| Function Architecture (3.7) | non-AUTOSAR artifacts | — | (Produced by Develop Function Architecture) |
| Abstract Platform Specification (3.8) | ARXML | Extends High Level Architecture | — |
| Vehicle Software Architecture (3.9) | ARXML | Extends High Level Architecture | — |
| Vehicle Hardware Architecture (3.10) | ARXML + non-AUTOSAR | Extends High Level Architecture | — |

**System Design — Task hierarchy:**

| Task (Table #) | Produces / In/out | Relation |
|---|---|---|
| Define Global Time (3.11) | Global Time Description | 1 |
| Define Network Management (3.12) | Network Management Description | 1 |
| Identify Software Cluster (3.13) | SW Cluster Design Description | 1; Consumes High Level Architecture |
| Define System Topology (3.14) | In/out: Function Group Description, Network Endpoint Description, Service Topology Description, System Topology Description | 1 each; Consumes High Level Architecture |
| Define Signal to Service Translation (3.15) | Signal to Service Translation Description | 1; Consumes Service Interface Description |

**System Design — Work product hierarchy:**

| Work Product (Table #) | Kind | Extended By | Notes |
|---|---|---|---|
| System Design (3.16) | ARXML | Global Time Description, Network Management Description, Signal to Service Translation Description, System Topology Description | — |
| Global Time Description (3.17) | ARXML | Extends System Design | Produced by Define Global Time |
| Network Management Description (3.18) | ARXML | Extends System Design | Produced by Define Network Management |
| System Topology Description (3.19) | ARXML | Function Group Description, Machine Design, Network Endpoint Description, Service Topology Description | Extends System Design; In/out by Define System Topology |
| Function Group Description (3.20) | ARXML | Extends System Topology Description | In/out by Define System Topology |
| Network Endpoint Description (3.21) | ARXML | Extends System Topology Description | In/out by Define System Topology; Consumed by Define Machine Design |
| Service Topology Description (3.22) | ARXML | Extends System Topology Description | In/out by Define System Topology; Consumed by Define provided and required service instances |
| Signal to Service Translation Description (3.23) | ARXML | Extends System Design | Produced by Define Signal to Service Translation |

## Requirements

| Req ID | Requirement | Rationale |
|--------|-------------|-----------|
| (implicit: TR_AMETH_00201) | Develop Function Architecture produces Function Architecture (kind: non-AUTOSAR artifacts). An E/E system architect evaluates and specifies vehicle functions, features, and requirements for a specific E/E vehicle project/family. | Formal library entry establishing the task-to-artifact traceability for Function Architecture. |
| (implicit: TR_AMETH_00202) | Develop Vehicle Software Architecture produces Vehicle Software Architecture (kind: ARXML). A software architect analyzes Function Architecture and/or Abstract Platform Specification and derives the Vehicle Software Architecture considering all AUTOSAR software entities and their interactions. | Formal library entry establishing the task-to-artifact traceability for Vehicle Software Architecture. |
| (implicit: §3.2) | System Design work products are all of kind ARXML and extend the System Design deliverable. The System Topology Description is the most structurally complex, being extended by Function Group Description, Machine Design, Network Endpoint Description, and Service Topology Description. | Establishes the complete artifact inheritance hierarchy for System Design, enabling toolchain validation of model completeness. |

## API / Interface

**AUTOSAR model package paths:**

| Work Product | Package Path |
|---|---|
| High Level Architecture tasks | AUTOSARRoot::M2::Methodology::AdaptiveMethodology::HighLevelArchitecture |
| System Design tasks | AUTOSARRoot::M2::Methodology::AdaptiveMethodology::SystemDesign |
| High Level Architecture deliverables | AUTOSARRoot::M2::Methodology::AdaptiveMethodology::HighLevelArchitecture |
| System Design deliverables | AUTOSARRoot::M2::Methodology::AdaptiveMethodology::SystemDesign |

## Behavior & Constraints

**High Level Architecture library constraints:**
- `High Level Architecture` Deliverable is consumed by two tasks: `Define System Topology` and `Identify Software Cluster`.
- All four sub-artifacts (Function Architecture, Abstract Platform Specification, Vehicle Software Architecture, Vehicle Hardware Architecture) extend `High Level Architecture`.
- Function Architecture is the only non-ARXML artifact in the High Level Architecture group.

**System Design library constraints:**
- `Identify Software Cluster` consumes `High Level Architecture` (1:1) and produces `SW Cluster Design Description` (1:1).
- `Define System Topology` has four In/out relationships: Function Group Description, Network Endpoint Description, Service Topology Description, and System Topology Description — all with multiplicity 1.
- `Network Endpoint Description` is consumed by `Define Machine Design` (1:1), linking System Design to Machine Design.
- `Service Topology Description` is consumed by `Define provided and required service instances` (1:1), linking System Design to Software Cluster Design.
- `Define Signal to Service Translation` consumes `Service Interface Description` (1:1) and produces `Signal to Service Translation Description` (1:1), linking Service Interface Design to System Design.

## Rationale & Design Notes

**Why does the Methodology Library use a separate tabular format from the use case descriptions in Section 2?**
The use case descriptions in Section 2 describe the "why" and "how" of methodology activities in narrative form, suitable for understanding context and rationale. The Methodology Library in Section 3 provides the normative "what" — formal, machine-readable (or at least tool-processable) definitions of every task and work product with their relationships. This separation allows toolchains to implement the methodology model programmatically without having to parse natural language text.

**Why is Function Architecture classified as "non-AUTOSAR artifacts"?**
Function Architecture is intentionally platform-agnostic — it describes vehicle functions without reference to AUTOSAR models. It may be expressed in any notation (UML, SysML, domain-specific modeling languages) that the OEM or E/E architect uses. Classifying it as non-AUTOSAR acknowledges that AUTOSAR does not standardize its format, while still including it formally in the methodology as a required input artifact.

**Why does System Topology Description have four sub-artifacts extending it?**
The System Topology Description is the aggregating container for all system-level topology concerns. Separating it into Function Group Description, Network Endpoint Description, and Service Topology Description (plus Machine Design, which also extends it) allows different engineers or organizations to contribute their part of the topology independently. A network engineer may contribute Network Endpoint Description without needing to understand function group structure, and vice versa.

## Implementation Notes for C++

Not applicable — this section describes model-level artifacts (ARXML), not C++ code.

## Open Points / TBDs

- The multiplicity of `Define System Topology` relationships (all 1:1) implies that in any given System Design scope there is exactly one instance of each topology sub-artifact. Projects with multiple partial topology contributions may need to aggregate these at toolchain level.

## Cross-References

- **Source:** AUTOSAR_AP_TR_Methodology R25-11, §3, §3.1, §3.2 (pp. 83–92)
- **Related specs:**
  - Tables 3.1–3.23 in the source document (formal task and work product definitions)
  - [4] SPEM — Software Process Engineering Meta-Model Specification
- **Implements:** All TR_AMETH items in §3.1 and §3.2 (see cross-references to §2.1 and §2.2)
- **ARXML:** All System Design artifacts (kind: ARXML); Function Architecture and Vehicle Hardware Architecture (kind: ARXML + non-AUTOSAR)
