---
title: "State Management"
slug: "exp-pd-state-management"
doc_source: "AUTOSAR_AP_EXP_PlatformDesign"
doc_version: "R25-11"
doc_type: "EXP"
page_range: "40-42"
section_ids: ["7"]
cluster: "PlatformDesign"
tags: ["State-Management", "ara::sm", "FunctionGroup", "StateMachine", "SMControlApplication", "IAM", "Platform-Health-Management", "partial-network", "sleep-mode", "degradation", "UCM"]
related: ["exp-pd-execution-management", "exp-pd-architecture-overview", "exp-pd-safety", "exp-pd-identity-access-management"]
depends_on: ["exp-pd-execution-management"]
implements: []
arxml_refs: []
uml_artifacts: [{"figure": "Figure 7.1", "description": "State Management interactions", "extraction_method": "pending_vision"}, {"figure": "Figure 7.2", "description": "Overview of lightweight StateMachine concept", "extraction_method": "pending_vision"}, {"figure": "Figure 7.3", "description": "StateMachine concept - Big picture", "extraction_method": "pending_vision"}]
status: "extracted"
extraction_date: "2026-02-28"
confidence: "high"
notes: ""
---

# State Management

## Purpose
State Management (SM) is the central controller of the operational state of the AUTOSAR Adaptive Platform on a given machine. It handles incoming events, prioritises requests, and sets the appropriate internal states of the system by commanding [[exp-pd-execution-management|Execution Management]] and other Functional Clusters. Because its logic is inherently project-specific, the final SM implementation is performed by the system integrator, aided by a standardised lightweight StateMachine framework.

## Scope & Boundaries
Covers SM's role as the system controller (§7), the effects SM can request, the lightweight StateMachine approach, and the SMControlApplication concept. Does not cover the project-specific state machine logic itself (that is integrator-defined). SM supervision is performed by Platform Health Management; IAM secures access to SM. Detailed normative specification is in AUTOSAR_AP_SWS_StateManagement.

## Key Concepts
| Term | Definition |
|------|------------|
| **State Management (SM)** | Unique FC responsible for all aspects of the operational state of the AP on a machine |
| **FunctionGroup** | A group of applications managed together; SM requests state changes via EM |
| **FunctionGroupState** | A named state within a FunctionGroup; governs which processes are running |
| **StateMachine** | Lightweight framework provided by AP to ease SM development for standard use-cases |
| **SMControlApplication** | Project-specific Adaptive Application that provides input to the StateMachine; contains the project-specific decision logic |
| **TransitionTable** | Configuration inside a StateMachine that defines allowed state transitions |
| **ErrorRecoveryTable** | Configuration inside a StateMachine that defines reactions to errors reported by EM or PHM |
| **IAM** | Identity and Access Management — secures access to SM interfaces |
| **PHM** | Platform Health Management — supervises SM; SM receives recovery notifications from PHM |
| **UCM** | Update and Configuration Management — requests SM to prepare/verify software clusters for update |
| **Partial Network** | A subset of ECUs/nodes on the vehicle network that can be independently managed (activated/deactivated) |
| **Suspend-to-RAM** | A sleep mode where system state is preserved in RAM; SM coordinates applications before entering and after resuming |

## Architecture
Figure 7.1 (pending vision extraction) shows SM's interactions with other FCs. SM is the **policy owner** for system state; it commands EM to change FunctionGroup states, requests Network Management to activate/deactivate networks, coordinates with PHM for error recovery, and interacts with UCM during software updates.

SM itself must use only **standard ARA interfaces** (not implementation-specific APIs) so that it remains portable across different AP stack implementations. Access to SM from other FCs or Applications is secured by [[exp-pd-identity-access-management|IAM]].

Figures 7.2 and 7.3 (pending vision extraction) illustrate the lightweight StateMachine concept and how multiple StateMachine instances, interfaces, TransitionTables, and ErrorRecoveryTables interact.

## Requirements
| Req ID | Requirement | Rationale |
|--------|-------------|-----------|
| — | SM must be the sole entity commanding EM to start/stop application groups | Centralised policy control; prevents conflicting start/stop commands |
| — | SM must use only standard ARA interfaces | Portability across AP implementations |
| — | Access to SM must be secured (e.g., by IAM) | SM is safety-critical; unauthorised state changes could compromise safety |
| — | SM must be monitored by PHM | SM itself is safety-relevant; its failure must be detectable and recoverable |

## API / Interface
| Element | Kind | Description |
|---------|------|-------------|
| `ara::sm` | C++ namespace | ARA interface for State Management interactions |
| FunctionGroup State API | Service interface | SM requests EM to set a FunctionGroup to a specific state |
| UpdateRequest | Service interface | UCM uses this SM interface to request update sessions |
| PrepareUpdate / VerifyUpdate | Methods | SM provides these for UCM to prepare and verify software cluster updates |
| RecoveryHandler / RecoveryAction | Callback/API | PHM notifies SM of supervision failures via this interface |

## Behavior & Constraints

### Effects SM Can Request
- Set a **FunctionGroup** to a dedicated state (via EM)
- Activate or deactivate **(Partial) Networks** (via Network Management)
- Request **machine shutdown or restart**
- **Recover from supervision errors** notified by PHM or EM
- **Prepare and verify software clusters** for installation, update, or removal (as requested by UCM)
- **Coordinate Suspend-to-RAM** — notify applications before sleep entry and after resume

### Lightweight StateMachine Approach
- The AP provides a **StateMachine** framework to reduce the effort for standard use-cases.
- StateMachines are **optional** and complementary; complex use-cases may still require custom source code.
- The StateMachine itself does **not** contain project-specific logic. Instead, it exposes an input interface consumed by the **SMControlApplication** (a project-specific AA).
- The SMControlApplication contains project-specific decision logic and requests state transitions from the StateMachine.
- **Error reactions** (to errors from EM and/or PHM) are configured **directly inside the StateMachine** (not in the SMControlApplication), via ErrorRecoveryTables.

### SM as a Project-Specific Component
State Management is explicitly described as "mostly an ECU development project specific" FC. The AUTOSAR standard provides the framework (StateMachine, TransitionTables, ErrorRecoveryTables) but the integrator defines:
- Which states exist
- Which events trigger transitions
- Which FunctionGroups are affected by each state

## Rationale & Design Notes
State Management occupies a unique position in AP: it is a standardised FC that is intended to be customised at the implementation level. This reflects the reality that the operational behaviour of a vehicle ECU is inherently OEM- and project-specific — no standard can fully prescribe it. The lightweight StateMachine framework is a pragmatic middle ground: it standardises the **structure** (states, transitions, error recovery) while leaving the **logic** to the integrator (SMControlApplication).

The separation of SM (which requests state changes) from EM (which executes them) is a deliberate separation of policy and mechanism. This makes it possible to implement SM portably using only ARA interfaces, while EM retains the implementation-specific OS privileges needed to actually start and stop processes.

Securing SM with IAM is essential: SM has authority over the entire machine's operational state. An adversary who can send arbitrary state change requests to SM could shut down safety-critical applications or put the system into an unsafe mode.

## Implementation Notes for C++
Not specified in source.

## Open Points / TBDs
Not specified in source.

## Cross-References
- **Source:** AUTOSAR_AP_EXP_PlatformDesign R25-11, §7
- **Related specs:**
  - AUTOSAR_AP_SWS_StateManagement [9] — normative SM specification
  - AUTOSAR_AP_SWS_ExecutionManagement [6] — FunctionGroup state interface
  - AUTOSAR_AP_SWS_PlatformHealthManagement [19] — PHM interaction
  - AUTOSAR_AP_EXP_IdentityAndAccessManagement [10] — IAM for SM access control
- **Implements:** N/A
- **ARXML:** N/A
