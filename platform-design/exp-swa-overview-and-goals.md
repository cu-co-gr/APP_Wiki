---
title: "Overview and Goals of the AUTOSAR Adaptive Platform"
slug: "exp-swa-overview-and-goals"
doc_source: "AUTOSAR_AP_EXP_SWArchitecture"
doc_version: "R25-11"
doc_type: "EXP"
page_range: "13-15"
section_ids: ["4"]
cluster: "PlatformDesign"
tags: ["adaptive-platform", "requirements", "quality-goals", "stakeholders", "OTA", "safety", "security", "HPC", "diagnostics"]
related: ["exp-swa-introduction", "exp-swa-quality-requirements", "exp-swa-architecture-constraints"]
depends_on: ["AUTOSAR_AP_RS_General"]
implements: []
arxml_refs: []
uml_artifacts:
  - figure: "Table 4.1 Stakeholder table"
    extraction_method: "pending_vision"
status: "extracted"
extraction_date: "2026-02-28"
confidence: "high"
notes: ""
---

# Overview and Goals of the AUTOSAR Adaptive Platform

## Purpose
This section explains why the AUTOSAR Adaptive Platform exists (the gap left by Classic Platform), provides a structured overview of its top-level requirements with requirement identifiers, lists its quality goals (currently deferred to §6.1), and identifies the stakeholders of the architecture description along with their expectations.

## Scope & Boundaries
**Covers:** Motivation (Classic Platform limitations), top-level functional requirements grouped by theme, stakeholder table.

**Does NOT cover:** Detailed quality scenarios (§6.2), solution strategies (§8), or implementation specifics. Quality Goals (§4.2) are intentionally left for a future version.

## Key Concepts
| Term | Definition |
|------|------------|
| **AUTOSAR Classic Platform** | Existing AUTOSAR platform targeting deeply embedded, resource-constrained ECUs with fixed control software; does not address HPC, OTA, or complex external connectivity needs. |
| **AUTOSAR Adaptive Platform** | Second AUTOSAR platform providing high-performance computing, communication, and flexible software configuration for advanced functions like automated driving. |
| **OTA (Over-The-Air) Update** | Mechanism to update vehicle software remotely during vehicle lifetime; a key requirement driver for the Adaptive Platform. |
| **SMControlApplication** | Application-specific implementation of state management logic; unique among Functional Clusters in that its logic may be provided by a customer/OEM. |
| **Project Objective (PO)** | Formally tracked goal within AUTOSAR standardization that elements of the standard must be traceable to. |

## Architecture
The Adaptive Platform exists because recent and future vehicle functions — highly automated driving, environment perception, behavior planning, backend interaction — demand computing resources and flexibility that Classic Platform cannot provide. The Adaptive Platform fills this gap by providing:

- High-performance computing and communication mechanisms
- Flexible software configuration (including runtime change of software)
- OTA update support
- Security and safety mechanisms for complex, connected systems

Classic Platform features (e.g., signal-level access, CAN bus) can be integrated into the Adaptive Platform via bridging but are not the standardization focus. See [[exp-swa-system-scope-and-context]] for the system context.

## Requirements
| Req ID | Requirement | Rationale |
|--------|-------------|-----------|
| RS_Main_00002 | Support high-performance computing platforms | Advanced functions require significant CPU/memory resources |
| RS_Main_00511 | Support virtualized environments | Enables isolation and flexible resource partitioning |
| RS_Main_00049 | Run multiple applications in parallel | Service-oriented architecture requires concurrent processes |
| RS_Main_00050 | Support concurrent internal control flows per application | Multi-threaded application model |
| RS_Main_00650 | Support up/download of update packages | OTA update is a key differentiator from Classic Platform |
| RS_Main_00503 | Support runtime change of communication and application software | Dynamic deployment model |
| RS_Main_00161 | Unified description for systems deployed to Adaptive and/or Classic platforms | Single modelling language across platforms |
| RS_Main_00150 | Support deployment and reallocation of AUTOSAR Application Software | Flexible deployment topology |
| RS_Main_00160 | Describe interfaces of the entire system | System-level interface modelling |
| RS_Main_00514 | Support development of secure systems | Security is a top-level concern |
| RS_Main_00170 | Secure access to ECU data and services | Service-level access control |
| RS_Main_00510 | Secure onboard communication | Protection against in-vehicle network attacks |
| RS_Main_00010 | Support development of safety-related systems | Automotive safety requirements |
| RS_Main_00011 | Reliable platform | Dependability in safety-critical contexts |
| RS_Main_00012 | Highly available platform | Availability constraint for critical functions |
| RS_Main_00350 | Analyzable specs supporting demonstration of safety properties | Enables safety certification of stack implementations |
| RS_Main_00190 | Standardized interoperability with non-AUTOSAR software | Openness to third-party platforms |
| RS_AP_00111 | Source code portability of Adaptive Applications across stack implementations | Applications must be portable without source modification |
| RS_Main_00080 | Component model for application software | Enables modular application development |
| RS_Main_00513 | Bindings for different programming languages | Extensibility beyond C++ |
| RS_Main_00280 | Standardized automotive communication protocols | Interoperability with existing vehicle networks |
| RS_Main_01001 | Intra-ECU communication | Local IPC between applications on the same machine |
| RS_Main_00230 | Different network topologies | Support for heterogeneous vehicle network architectures |
| RS_Main_00260 | Diagnostics means during runtime | Production and service diagnostics |

## API / Interface
Not specified in source.

## Behavior & Constraints
Not specified in source.

## Rationale & Design Notes
The existence of the Adaptive Platform reflects the automotive industry's shift from fixed-function embedded control toward software-defined vehicles where software must evolve over the vehicle lifetime. Classic Platform's strength — deterministic, deeply integrated signal-based ECUs — becomes a constraint when facing OTA updates, cloud connectivity, and complex AI/ML workloads.

The stakeholder table (Table 4.1) is notable for its explicit recognition of the Project Leader's need for technical risk visibility, the Working Group Architecture's need for rationale documentation, and the Integrator's need for extension point documentation. This shapes the document structure: it is simultaneously a design rationale document, a usage guide, and a risk register.

The Stakeholders and their expectations from the source:

| Role | Expectation |
|------|-------------|
| Project Leader | Overview of technical risks and technical debt |
| Working Group Architecture | Concise yet thorough documentation of goals and driving forces; original architectural design; identified technical risks/debt |
| Working Group | Consolidated overview; cross-cluster use-case realization; interface usage; design patterns |
| Stack Developer | Consolidated overview of original design; cross-cluster use-case realization; interface usage |
| Application Developer | Overview of building blocks, their purpose and functionality; explanation of concepts |
| Integrator | Overview and explanation of original architectural design; extension points |

## Implementation Notes for C++
Not specified in source.

## Open Points / TBDs
- §4.2 Quality Goals: "This section will list the top quality goals for the architecture whose fulfillment is of highest importance to the major stakeholders in a future version of this document." Currently un-prioritized list deferred to §6.1.

## Cross-References
- **Source:** AUTOSAR_AP_EXP_SWArchitecture R25-11, §4
- **Related specs:** AUTOSAR_AP_RS_General (RS_Main_* and RS_AP_* requirement details and rationale)
- **Implements:**
- **ARXML:**