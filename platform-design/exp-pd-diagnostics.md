---
title: "Diagnostics"
slug: "exp-pd-diagnostics"
doc_source: "AUTOSAR_AP_EXP_PlatformDesign"
doc_version: "R25-11"
doc_type: "EXP"
page_range: "48-52"
section_ids: ["9", "9.1", "9.2", "9.3", "9.4", "9.5", "9.6", "9.7", "9.8"]
cluster: "PlatformDesign"
tags: ["Diagnostics", "Diagnostic-Management", "UDS", "DoIP", "SOVD", "ISO-14229", "ISO-13400", "SoftwareCluster", "DiagnosticAddress", "DTC", "DiagnosticPortInterface", "DiagnosticEvent", "DEXT", "ODX", "ara::diag", "multi-client"]
related: ["exp-pd-update-config-management", "exp-pd-communication-management", "exp-pd-architecture-overview"]
depends_on: []
implements: []
arxml_refs: ["DiagnosticContributionSet", "SoftwareCluster"]
uml_artifacts: [{"figure": "Figure 9.1", "description": "One Diagnostic Address Per SWCL", "extraction_method": "pending_vision"}, {"figure": "Figure 9.2", "description": "Single Diagnostic Address Per Machine", "extraction_method": "pending_vision"}, {"figure": "Figure 9.3", "description": "Deployment Overview of Diagnostics", "extraction_method": "pending_vision"}]
status: "extracted"
extraction_date: "2026-02-28"
confidence: "high"
notes: "Some figure text corrupted by CID character encoding; key content extracted from readable text."
---

# Diagnostics

## Purpose
The Diagnostic Management (DM) Functional Cluster realises vehicle diagnostics for the AUTOSAR Adaptive Platform. It implements ISO 14229-5 (UDS on IP), based on ISO 14229-1 (UDS) and ISO 13400-2 (DoIP), and also supports SOVD (Service Oriented Vehicle Diagnostics per ASAM / ISO 17978-3). DM handles communication with off-board diagnostic clients (workshop testers, production testers, backend), dispatches diagnostic requests to Adaptive Applications, and manages Diagnostic Trouble Codes.

## Scope & Boundaries
Covers DM overview (§9.1), Software Cluster diagnostic addressing (§9.2), diagnostic communication sub-cluster (§9.3), diagnostic dispatch to AA (§9.4), typed vs. generic DiagnosticPortInterfaces (§9.5), diagnostic conversations (§9.6), event memory (DTC management) sub-cluster (§9.7), and SOVD (§9.8). Does not cover detailed UDS service implementations or DEXT modelling — those are in the AUTOSAR Classic Platform diagnostic toolchain. Does not cover in-vehicle remote diagnostics via custom transport layers (API is provided but not specified).

## Key Concepts
| Term | Definition |
|------|------------|
| **Diagnostic Management (DM)** | AP Foundation FC implementing UDS on IP (DoIP) and SOVD diagnostics |
| **UDS** | Unified Diagnostic Services (ISO 14229-1) — the vehicle diagnostic protocol standard |
| **DoIP** | Diagnostics over IP (ISO 13400-2) — transport layer for UDS over Ethernet |
| **SOVD** | Service Oriented Vehicle Diagnostics (ASAM SOVD 1.1 / ISO 17978-3) — modern diagnostic approach for HPCs |
| **DEXT** | Diagnostic Extract Template — AUTOSAR CP format used to configure DM |
| **SoftwareCluster (SWCL)** | Atomically updateable/deployable unit of software; each can have its own DiagnosticAddress and Diagnostic Server instance |
| **DiagnosticAddress** | A target address used by a UDS diagnostic client to identify a diagnostic server |
| **DiagnosticContributionSet** | ARXML model element grouping diagnostic contributions (DIDs, DTCs) for a SoftwareCluster |
| **DiagnosticPortInterface** | The interface an AA provides to receive dispatched diagnostic requests from DM |
| **Typed interface** | DiagnosticPortInterface variant where DM handles serialisation; API uses strongly-typed parameters |
| **Generic interface** | DiagnosticPortInterface variant where AA handles serialisation; API uses byte vectors |
| **DataElement individual** | Highest-abstraction DiagnosticPortInterface; each request/response parameter has its own interface |
| **Diagnostic Monitor** | Application-side logic that reports test results to DM for DTC status derivation |
| **DiagnosticEvent** | DM entity that receives test results from a Diagnostic Monitor; UDS DTC status is derived from one or more DiagnosticEvents |
| **DTC** | Diagnostic Trouble Code — stored when a DiagnosticEvent detects a fault |
| **SnapshotRecord** | Environmental data captured at the time a DTC becomes active |
| **ExtendedDataRecord** | Statistical data associated with a DTC (e.g., occurrence count) |
| **Diagnostic Conversation** | A distinct session between one Diagnostic Client and one Diagnostic Server; dynamically allocated at runtime |
| **SOVD Gateway** | DM component providing SOVD protocol handling and bridging to UDS |

## Architecture
DM is a Functional Cluster in the **Adaptive Platform Foundation** layer. It acts as a **Diagnostic Server** dispatching requests from off-board clients (via DoIP or SOVD) to the appropriate Adaptive Application via the DiagnosticPortInterface. The configuration is based on AUTOSAR **DEXT** format (from CP toolchain) mapped to AP deployment.

Diagnostic addressing can be deployed in two models (Figures 9.1 and 9.2, pending vision extraction):
1. **One DiagnosticAddress per SoftwareCluster** — each SWCL has its own Diagnostic Server instance; enables independent ODX files per SWCL.
2. **Shared DiagnosticAddress for the whole Machine** — all SWCLs share a single Diagnostic Server; simpler but less independent.

Figure 9.3 (pending vision extraction) shows the overall deployment overview connecting diagnostic clients, DM, and AAs.

## Requirements
| Req ID | Requirement | Rationale |
|--------|-------------|-----------|
| — | DM must implement ISO 14229-5 (UDS on IP) | Compliance with vehicle diagnostic standards enables integration with existing tester infrastructure |
| — | DM must support DoIP as the transport layer | DoIP is the standardised off-board diagnostic transport over Ethernet |
| — | DM must support multi-client handling per ISO 14229-1 | Modern vehicles have multiple diagnostic clients (backend, tester, production, workshop) |
| — | Each SoftwareCluster may have its own DiagnosticAddress | Independent SWCL development including independent ODX file creation |
| — | DM must dispatch diagnostic requests to AA via DiagnosticPortInterface | AAs implement diagnostic functionality; DM only routes and serialises |
| — | DM must support SOVD (ASAM SOVD 1.1 / ISO 17978-3) | HPCs require modern service-oriented diagnostic approaches beyond UDS |

## API / Interface
| Element | Kind | Description |
|---------|------|-------------|
| `DiagnosticPortInterface` (typed) | C++ interface | DM dispatches requests with strongly-typed parameters; DM handles serialisation |
| `DiagnosticPortInterface` (generic) | C++ interface | DM dispatches requests as byte vectors; AA handles serialisation |
| `DiagnosticPortInterface` (DataElement individual) | C++ interface | Each DID parameter has its own interface; highest abstraction level |
| `ReportCheckpoint` API | C++ call | Applications call this to report test results to DM (Diagnostic Monitor) |
| Custom transport layer API | Extension API | Allows adding non-DoIP transport protocols (e.g., for in-vehicle remote diagnostics) |

## Behavior & Constraints

### Software Cluster Addressing (§9.2)
- Each **SoftwareCluster** may have its own `DiagnosticAddress` and corresponding `Diagnostic Server` instance.
- Alternatively, multiple SWCLs may share a single `DiagnosticAddress` (the Diagnostic Server is automatically extended by other SWCLs in this case).
- SWCL categories: `PLATFORM_CORE`, `PLATFORM`, `APPLICATION_LAYER`.
- SWCLs are coupled with UCM Software Packages for update/install/remove operations.

### Diagnostic Communication Sub-cluster (§9.3)
- Realises the Diagnostic Server (analogous to DCM in CP).
- Supports a subset of UDS services (to be extended in future releases).
- Supports **multi-client handling** (ISO 14229-1): multiple diagnostic clients (workshop tester, production, backend) can be served.
- Specific services can be authenticated using certificates.

### DiagnosticPortInterfaces (§9.5)
- **RoutineControl**: available as typed or generic interface.
- **DataIdentifier (DID)**: available as typed, generic, or DataElement-individual interface.
  - DataElement-individual provides the highest abstraction: DID parameter changes do not affect the API, and parameters may be spread across different processes.

### Diagnostic Conversations (§9.6)
- Each `Diagnostic Conversation` represents a distinct session between one Diagnostic Client and one Diagnostic Server.
- Conversations are dynamically allocated at runtime; the server is identified by the target address in the UDS request.
- Supports pseudo-parallel handling of multiple conversations.

### Event Memory / DTC Management (§9.7)
- DM manages DTC storage with `PrimaryMemory` and configurable `UserMemories`.
- Supports `SnapshotRecords` and `ExtendedDataRecords` per DTC.
- Debouncing: Counter-based and time-based debouncing are both supported.
- Notifications: DM notifies interested parties about DTC status byte changes, monitor re-initialisation needs, and SnapshotRecord/ExtendedDataRecord changes.
- A DTC is removed from memory if it remains inactive for a configured number of Operation Cycles.
- `EnableConditions` allow disabling DTC updates under specific conditions (e.g., disabling network-related DTCs during under-voltage).

### SOVD (§9.8, R22-11 onwards, updated R25-11)
- Introduced in R22-11: SOVD gateway, SOVD-to-UDS translation, backend connectivity, authorisation, proximity challenge.
- Added later: SOVD logging and bulk data features.
- R25-11: Aligned with released ASAM SOVD 1.1 / ISO 17978-3; newly introduced SOVD operations, fault handling, and improved UDS/SOVD co-existence design.

## Rationale & Design Notes
The SWCL-per-DiagnosticAddress model reflects the AP philosophy of independent, incremental software deployment: each software cluster can be developed, maintained, and diagnosed independently, including with its own ODX file. This is analogous to how UCM manages software updates at SWCL granularity.

The three levels of DiagnosticPortInterface abstraction (typed, generic, DataElement-individual) allow different trade-offs between API stability and implementation complexity. The DataElement-individual level is the most future-proof: changes to the DID structure (adding or removing parameters) do not require API changes, and diagnostic data can be distributed across processes.

SOVD was introduced because UDS was designed for legacy workshop tooling and is not well-suited to modern HPC architectures. SOVD uses REST/HTTP and is more aligned with web service paradigms, enabling better integration with backend systems and remote diagnostics.

## Implementation Notes for C++
Not specified in source.

## Open Points / TBDs
- Dependency on the Diagnostic Manager is not yet defined (for PHM release).
- Future UDS service support to be extended.

## Cross-References
- **Source:** AUTOSAR_AP_EXP_PlatformDesign R25-11, §9
- **Related specs:**
  - ISO 14229-1 (UDS), ISO 14229-5 (UDS on IP), ISO 13400-2 (DoIP)
  - ASAM SOVD 1.1 / ISO 17978-3
  - AUTOSAR_AP_SWS_DiagnosticManagement (normative DM specification)
- **Implements:** N/A
- **ARXML:** DiagnosticContributionSet, SoftwareCluster
