---
title: "Safety"
slug: "exp-pd-safety"
doc_source: "AUTOSAR_AP_EXP_PlatformDesign"
doc_version: "R25-11"
doc_type: "EXP"
page_range: "85-90"
section_ids: ["17", "17.1", "17.2", "17.3", "17.4"]
cluster: "PlatformDesign"
tags: ["Safety", "ISO-26262", "functional-safety", "E2E", "Platform-Health-Management", "PHM", "alive-supervision", "deadline-supervision", "logical-supervision", "watchdog", "SEooC", "Safe-Hardware-Acceleration", "ara::phm", "ara::shwa", "ASIL", "RS_Safety", "EXP_SafetyOverview"]
related: ["exp-pd-execution-management", "exp-pd-state-management", "exp-pd-communication-management", "exp-pd-core-types"]
depends_on: []
implements: []
arxml_refs: []
uml_artifacts: [{"figure": "Figure 17.1", "description": "PHM interface with other components", "extraction_method": "pending_vision"}, {"figure": "Figure 17.2", "description": "Safe Hardware Acceleration integration to AUTOSAR AP", "extraction_method": "pending_vision"}]
status: "extracted"
extraction_date: "2026-02-28"
confidence: "high"
notes: ""
---

# Safety

## Purpose
This section describes the safety architecture and safety-relevant mechanisms of the AUTOSAR Adaptive Platform. It covers: the functional safety architecture and supporting documents (§17.1), E2E (End-to-End) communication protection (§17.2), Platform Health Management supervision (§17.3), and Safe Hardware Acceleration (§17.4). Together these mechanisms support the integration of AP in projects requiring ISO 26262 compliance.

## Scope & Boundaries
Covers safety architecture overview, E2E protection supported profiles and limitations, Platform Health Management (PHM) supervision modes, and Safe Hardware Acceleration API. Does not constitute a complete safety case — use of AP does not imply ISO 26262 compliance; AP can at best be considered a **Safety Element out of Context (SEooC)**. Detailed safety requirements are in AUTOSAR_FO_RS_Safety and AUTOSAR_FO_EXP_SafetyOverview.

## Key Concepts
| Term | Definition |
|------|------------|
| **ISO 26262** | Road Vehicles — Functional Safety; the automotive functional safety standard |
| **ASIL** | Automotive Safety Integrity Level (A–D); characterises the safety risk reduction required |
| **SEooC** | Safety Element out of Context — a safety element designed without knowledge of the specific application context; must be integrated safely |
| **E2E** | End-to-End protection — detects communication faults (data corruption, lost messages, repeated messages) in transmitted data |
| **E2E profile** | A specific E2E configuration (counter width, CRC algorithm, etc.) for a particular use case |
| **E2E state machine** | Monitors communication reliability; used by the receiver to assess channel quality |
| **Platform Health Management (PHM)** | AP Foundation FC supervising execution of software; triggers watchdog and notifies SM on failure |
| **Alive supervision** | PHM check that a supervised entity reports within a configured time window (not too fast, not too slow) |
| **Deadline supervision** | PHM check that execution steps complete within configured minimum and maximum time limits |
| **Logical supervision** | PHM check that the actual control flow during execution matches the designed control flow |
| **ReportCheckpoint** | PHM API called by applications and FCs to report supervision checkpoints |
| **RecoveryHandler / RecoveryAction** | PHM API for notifying State Management of detected supervision failures |
| **Safe Hardware Acceleration (SHWA)** | AP FC providing safe API for interacting with hardware accelerators |
| **ara::shwa** | C++ namespace for Safe Hardware Acceleration API |
| **ara::phm** | C++ namespace for Platform Health Management API |

## Architecture
Safety in AP is achieved through a combination of architectural, functional, and procedural mechanisms:
- **Architectural**: Distributed SOA with process isolation inherently reduces unintended interferences
- **Functional**: PHM (supervision), E2E (communication fault detection), SHWA (safe accelerator access), EM Trusted Platform (code authentication)
- **Procedural**: C++ coding guidelines, safety documentation (EXP_SafetyOverview, RS_Safety)

The three safety-critical FCs — **EM**, **SM**, and **PHM** — are highly inter-dependent and coordinate their activities:
- EM manages process lifecycle
- SM responds to error recovery requests from PHM
- PHM supervises EM and SM; if their failure is detected, PHM triggers a **watchdog reset** (the last resort recovery mechanism)

Figure 17.1 (pending vision extraction) shows PHM's interfaces with other components. Figure 17.2 (pending vision extraction) shows SHWA integration into AP.

## Requirements
| Req ID | Requirement | Rationale |
|--------|-------------|-----------|
| — | E2E protection must detect corruption, lost, and repeated messages | ISO 26262-compliant communication requires detection of these communication faults |
| — | PHM must support alive, deadline, and logical supervision independently | Different supervised entities have different supervision needs; flexibility is required |
| — | PHM must notify SM of supervision failures via RecoveryHandler/RecoveryAction | SM coordinates recovery (e.g., restarting FunctionGroups); PHM only detects |
| — | PHM must trigger watchdog reset if EM or SM fail | EM and SM are the recovery mechanisms themselves; their failure requires hardware-level reset |
| — | Safe Hardware Acceleration API must be exception-less | ASIL applications cannot rely on C++ exceptions |

## API / Interface
| Element | Kind | Description |
|---------|------|-------------|
| `ara::phm` | C++ namespace | Platform Health Management API for applications |
| `ReportCheckpoint(checkpoint_id)` | PHM API call | Application/FC reports a supervision checkpoint to PHM |
| `RecoveryHandler` | PHM callback | SM registers this with PHM to receive failure notifications |
| `RecoveryAction` | PHM API | Specifies what SM should do in response to a detected failure |
| `ara::shwa` | C++ namespace | Safe Hardware Acceleration API |
| E2E Proxy/Skeleton | `ara::com` extension | E2E-protected variants of CM proxies and skeletons |

## Behavior & Constraints

### Functional Safety Architecture (§17.1)
Supporting document structure mapped to ISO 26262:
- **AUTOSAR_FO_EXP_SafetyOverview [11]**: AP assumptions, objectives, use cases, system definition, fault considerations, hazard analysis, safety goals, functional safety concept (informative)
- **AUTOSAR_FO_RS_Safety [12]**: Functional safety requirements, technical safety requirements (normative)

Future planned content: technical safety concept, validation, safety analysis, and exemplary use-cases.

**Important caveat:** Use of AUTOSAR AP does not imply ISO 26262 compliance. AP can at best be considered an **SEooC** — the safety case for a specific project must be established by the system integrator using AP as a building block.

### E2E Communication Protection (§17.2)
E2E protection is supported for:
- **Events** (with limitations — see SWS Communication Management)
- **Methods** (with limitations)
- **Fields** (with limitations)

E2E provides detection of:
- **Data corruption** during transmission
- **Lost messages** (sequence counter gap)
- **Repeated messages** (duplicate sequence counter)
- **Channel reliability** assessment via the E2E state machine

E2E protection does **not** provide:
- Transmission acknowledgement
- Transmission security (authentication)
- Reaction to detected faults (only detection + result reporting)

Unsupported use cases (current release):
- Events in callout mode
- Non-periodic events
- Methods without constraints

E2E profiles are specified in AUTOSAR_FO_PRS_E2EProtocol [14]. E2E applies across AP-to-AP and AP-to-CP combinations.

### Platform Health Management (§17.3)
PHM supervision functions (all invocable independently):

1. **Alive Supervision**: Checks that a supervised entity is not running too frequently (below minimum period) and not too rarely (above maximum period). Reported via `ReportCheckpoint`.

2. **Deadline Supervision**: Checks that execution steps (between two checkpoints) complete within configured minimum and maximum time bounds. Reported via `ReportCheckpoint`.

3. **Logical Supervision**: Checks that the control flow during execution matches the designed control flow graph. Reported via `ReportCheckpoint`.

**Failure notification**: PHM notifies SM via `RecoveryHandler` / `RecoveryAction` API when a supervision failure is detected.

**Watchdog trigger**: If EM or SM themselves fail (detected by PHM), PHM triggers a **watchdog reset** — a hardware-level reset that does not depend on SM or EM being functional.

**Known limitations (current release):**
- Dependency on Diagnostic Manager not yet defined.

PHM is also described in foundation documents as "Health Monitoring" (RS_HealthMonitoring [16], ASWS_HealthMonitoring [17]) for shared CP/AP aspects; AP-specific parts are in RS_PlatformHealthManagement [18] and SWS_PlatformHealthManagement [19].

### Safe Hardware Acceleration (§17.4)
SHWA provides mechanisms for applications and FCs to perform tasks using hardware accelerators safely.

SHWA API capabilities:
- **Choice of hardware accelerator** from available list
- **Data buffer allocation** for hardware accelerator manipulation
- **Task collection and scheduling** on the hardware accelerator

Three functional groups in `ara::shwa` design:
1. **Data management** — buffer allocation, data transfer to/from accelerator
2. **Task execution** — submitting and scheduling tasks
3. **Device management and monitoring** — querying device state, monitoring health

SHWA requires implementation and integration by the AP vendor (tools, libraries, drivers for actual hardware accelerator interaction).

**Note:** SHWA is **not** intended for direct use by EM. AAs are recommended to use `ara::phm`, `ara::sm`, and `ara::exec` directly for lifecycle/health management; SHWA is for compute acceleration only.

Additional SHWA documentation: RS_SafeHardwareAcceleration [20], SWS_SafeHardwareAcceleration [21], EXP_SafeHardwareAccelerationAPI [22].

## Rationale & Design Notes
The decision to make E2E detection-only (no reaction) is architecturally clean: detection is a platform mechanism; the appropriate reaction is application-specific (e.g., switch to a fallback value, trigger a DTC, request a safe state via SM). Separating detection from reaction avoids one-size-fits-all safety responses that might be inappropriate for specific application contexts.

The three supervision types in PHM (alive, deadline, logical) cover complementary failure modes. Alive supervision catches liveness failures (process hung or running amok). Deadline supervision catches timing failures (exceeded worst-case execution time). Logical supervision catches control flow corruption (e.g., a bit flip that causes a jump to an unexpected code path). Together they provide comprehensive runtime integrity checking without requiring the application to be formally proven.

PHM triggering a watchdog when EM or SM fail is essential: if the normal recovery path (SM) is itself broken, there must be a last resort that does not depend on any software functioning correctly. Hardware watchdog reset fills this role.

## Implementation Notes for C++
- PHM API is in `ara::phm` namespace.
- Safe Hardware Acceleration is in `ara::shwa` namespace; API is exception-less (uses `ara::core::Result`).
- E2E-protected communication is used via special proxy/skeleton variants in `ara::com`; compatibility is maintained whether E2E is enabled or not.
- For ASIL applications: use `ara::core::Result` (exception-less) throughout; never use raw C++ exceptions.

## Open Points / TBDs
- PHM dependency on Diagnostic Manager not yet defined.
- Technical safety concept, validation, and safety analysis planned for future releases.

## Cross-References
- **Source:** AUTOSAR_AP_EXP_PlatformDesign R25-11, §17
- **Related specs:**
  - AUTOSAR_FO_EXP_SafetyOverview [11] — safety goals, hazard analysis
  - AUTOSAR_FO_RS_Safety [12] — functional and technical safety requirements
  - ISO 26262:2018 [13] — Road Vehicles Functional Safety standard
  - AUTOSAR_FO_PRS_E2EProtocol [14] — E2E profiles
  - AUTOSAR_FO_RS_HealthMonitoring [16] / AUTOSAR_FO_ASWS_HealthMonitoring [17]
  - AUTOSAR_AP_RS_PlatformHealthManagement [18] / AUTOSAR_AP_SWS_PlatformHealthManagement [19]
  - AUTOSAR_AP_RS_SafeHardwareAcceleration [20] / AUTOSAR_AP_SWS_SafeHardwareAcceleration [21]
  - AUTOSAR_AP_EXP_SafeHardwareAccelerationAPI [22]
- **Implements:** N/A
- **ARXML:** N/A
