---
title: "Related Documentation for AP Software Architecture"
slug: "exp-swa-related-documentation"
doc_source: "AUTOSAR_AP_EXP_SWArchitecture"
doc_version: "R25-11"
doc_type: "EXP"
page_range: "11-12"
section_ids: ["3"]
cluster: "PlatformDesign"
tags: ["references", "documentation", "SOME/IP", "SecOC", "E2E", "DDS", "diagnostics", "MACsec", "time-sync"]
related: ["exp-swa-introduction", "exp-swa-overview-and-goals"]
depends_on: []
implements: []
arxml_refs: []
uml_artifacts: []
status: "extracted"
extraction_date: "2026-02-28"
confidence: "high"
notes: "Reference list only — no architecture content. Useful as a dependency map for the broader document ecosystem."
---

# Related Documentation for AP Software Architecture

## Purpose
This section provides the normative and informative reference list for the AUTOSAR Adaptive Platform Software Architecture document. It maps this architecture description to the wider ecosystem of AUTOSAR specifications, protocol specifications, and external standards that the platform depends upon.

## Scope & Boundaries
**Covers:** The full reference list with document IDs, titles, and (where applicable) URLs. Each Functional Cluster is specified in separate RS, SWS, and EXP documents not individually listed here but referenced implicitly.

**Does NOT cover:** Content of the referenced documents. Architecture rationale for why specific standards were adopted.

## Key Concepts
| Term | Definition |
|------|------------|
| **RS document** | Requirements Specification — defines what a Functional Cluster must do. |
| **SWS document** | Software Specification — defines how a Functional Cluster's API and behavior shall be implemented. |
| **EXP document** | Explanatory document — provides rationale, examples, and guidance beyond the normative specs. |
| **FO document** | Foundation document — applies to both Classic and Adaptive Platforms (prefix AUTOSAR_FO). |
| **PRS document** | Protocol Specification — defines wire-level protocol formats. |

## Architecture
This document is a high-level overview closely related to:
- [[AUTOSAR_AP_RS_General]] — general requirements that shape the Adaptive Platform architecture
- [[AUTOSAR_FO_EXP_SWArchitecturalDecisions]] — in-depth rationale for individual architectural decisions

Each [[Functional Cluster]] has its own RS + SWS + EXP document set. This architecture document intentionally avoids duplicating interface details from those specs to keep redundancy manageable.

## Requirements
Not specified in source.

## API / Interface
Not specified in source.

## Behavior & Constraints
Not specified in source.

## Rationale & Design Notes
The separation of documentation into RS/SWS/EXP layers per Functional Cluster is a direct consequence of the distributed standardization model (§5.2): individual working groups own their cluster specifications independently. The architecture document remains at the architectural level only, deferring all interface operation details to the cluster-level SWS documents. This minimizes inter-document dependencies and change impact.

## Implementation Notes for C++
Not specified in source.

## Open Points / TBDs
Not specified in source.

## Cross-References
- **Source:** AUTOSAR_AP_EXP_SWArchitecture R25-11, §3
- **Related specs (full reference list from source):**
  - [1] ISO 42010:2011 — Systems and software engineering — Architecture description
  - [2] AUTOSAR_FO_EXP_SWArchitecturalDecisions — Explanation of Adaptive and Classic Platform SW Architectural Decisions
  - [3] AUTOSAR_FO_TR_Glossary — Glossary
  - [4] AUTOSAR_AP_RS_General — General Requirements specific to Adaptive Platform
  - [5] ATAM Method for Architecture Evaluation (SEI Technical Report)
  - [6] Agile Software Development: Principles, Patterns, and Practices (Robert C. Martin)
  - [7] Guide to the Software Engineering Body of Knowledge, Version 3.0 (SWEBOK)
  - [8] AUTOSAR_AP_SWS_CommunicationManagement — Specification of Communication Management
  - [9] AUTOSAR_AP_TPS_ManifestSpecification — Specification of Manifest
  - [10] AUTOSAR_AP_EXP_PlatformDesign — Explanation of Adaptive Platform Design
  - [11] AUTOSAR_AP_EXP_MACsec — Explanation of MACsec and MKA Protocols
  - [12] AUTOSAR_FO_PRS_TimeSyncOverEthernetProtocol — Time Synchronization over Ethernet Protocol Specification
  - [13] AUTOSAR_FO_PRS_SOMEIPProtocol — SOME/IP Protocol Specification
  - [14] AUTOSAR_FO_PRS_SOMEIPServiceDiscoveryProtocol — SOME/IP Service Discovery Protocol Specification
  - [15] AUTOSAR_FO_PRS_NetworkManagementProtocol — Specification of the AUTOSAR Network Management Protocol
  - [16] AUTOSAR_FO_PRS_LogAndTraceProtocol — Log and Trace Protocol Specification
  - [17] AUTOSAR_FO_PRS_SecOCProtocol — Specification of Secure Onboard Communication Protocol
  - [18] AUTOSAR_FO_PRS_IntrusionDetectionSystem — Specification of Intrusion Detection System Protocol
  - [19] AUTOSAR_FO_PRS_E2EProtocol — E2E Protocol Specification
  - [20] AUTOSAR_AP_EXP_SOVD — Explanation of Service-Oriented Vehicle Diagnostics
  - [21] AUTOSAR_FO_RS_DataDistributionService — Requirements on Data Distribution Service
  - [22] AUTOSAR_AP_SWS_Diagnostics — Specification of Diagnostics
  - [23] AUTOSAR_AP_SWS_AutomotiveAPIGateway — Specification of Automotive API Gateway
  - [24] AUTOSAR_AP_SWS_RawDataStream — Specification of Raw Data Stream
  - [25] AUTOSAR_AP_SWS_SensorInterfaces — Specification of Sensor Interfaces
- **Implements:**
- **ARXML:**