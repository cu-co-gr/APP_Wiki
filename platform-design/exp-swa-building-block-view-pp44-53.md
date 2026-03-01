---
title: "Building Block View — Overview, Execution Management, State Management"
slug: "exp-swa-building-block-view-pp44-53"
doc_source: "AUTOSAR_AP_EXP_SWArchitecture"
doc_version: "R25-11"
doc_type: "EXP"
page_range: "44-53"
section_ids: ["9"]
cluster: "PlatformDesign"
tags: ["building-block-view", "Functional-Cluster", "Execution-Management", "State-Management", "ExecutionClient", "StateClient", "FunctionGroup", "FunctionGroupState", "StateMachineService", "UpdateRequest", "S2RHub", "S2RSatellite", "authenticated-startup", "suspend-to-RAM"]
related: ["exp-swa-solution-strategy-pp36-43", "exp-swa-building-block-view-pp54-63"]
depends_on: []
implements: []
arxml_refs: []
uml_artifacts:
  - figure: "Figure 9.1 Overview of AP and its building block categories"
    extraction_method: "pending_vision"
  - figure: "Figure 9.2 Functional Clusters in category Runtime"
    extraction_method: "pending_vision"
  - figure: "Figure 9.3 Interfaces for state reporting (ExecutionClient)"
    extraction_method: "pending_vision"
  - figure: "Figure 9.4 Interfaces for State Management (StateClient, FunctionGroup, FunctionGroupState)"
    extraction_method: "pending_vision"
  - figure: "Figure 9.5 Users of the ExecutionClient interface"
    extraction_method: "pending_vision"
  - figure: "Figure 9.6 Users of the State Management interfaces"
    extraction_method: "pending_vision"
  - figure: "Figure 9.7 Interfaces required by Execution Management"
    extraction_method: "pending_vision"
  - figure: "Figure 9.8 Interfaces for a SMControlApplication"
    extraction_method: "pending_vision"
  - figure: "Figure 9.9 Notification interface for an Adaptive Application"
    extraction_method: "pending_vision"
  - figure: "Figure 9.10 Interface for software update handling (UpdateRequest)"
    extraction_method: "pending_vision"
  - figure: "Figure 9.11 Interfaces for Suspend-to-RAM"
    extraction_method: "pending_vision"
status: "extracted"
extraction_date: "2026-02-28"
confidence: "high"
notes: ""
---

# Building Block View — Overview, Execution Management, State Management

## Purpose
This section provides the static structural overview of the AUTOSAR Adaptive Platform through its Functional Clusters and their inter-dependencies. This chunk covers the chapter introduction, the seven building block categories, and the Runtime category in detail: Execution Management and State Management (including Suspend-to-RAM interfaces).

## Scope & Boundaries
**Covers:** §9 chapter introduction (pattern for describing FCs), §9.1 Category overview, §9.2.1 Execution Management (all defined, provided, and required interfaces), §9.2.2 State Management (all defined, provided, and required interfaces through the S2RSatellite interface definition).

**Does NOT cover:** Log and Trace, Core, Operating System Interface — those begin in [[exp-swa-building-block-view-pp54-63]].

## Key Concepts
| Term | Definition |
|------|------------|
| **Building Block** | A Functional Cluster, described by its interfaces, responsibilities, daemon status, and interdependencies. |
| **Daemon-based** | A Functional Cluster intended to run as a dedicated background process. Non-daemon clusters are libraries linked into the application process. |
| **Function Group** | A named set of Processes whose states are managed together; defined in the Manifest. |
| **Function Group State** | A named state within a Function Group; Execution Management transitions between states on request. |
| **Machine State** | A special Function Group representing the overall machine lifecycle (Startup, Running, Shutdown). |
| **ExecutionClient** | API through which any process reports its execution state to Execution Management. |
| **StateClient** | API through which State Management requests Function Group State transitions. |
| **SMControlApplication** | An application implementing the state machine logic of State Management; partially outside the AP stack. |
| **StateMachineService** | ara::com service interface through which an SMControlApplication interacts with State Management's StateMachine. |
| **UpdateRequest** | Internal ara::com service interface through which Update and Configuration Management coordinates software updates with State Management. |
| **S2RHub** | State Management interface for requesting Suspend-to-RAM entry/exit from all registered S2RSatellites. |
| **S2RSatellite** | Interface implemented by Adaptive Applications to receive Suspend-to-RAM notifications. |

## Architecture

### Building Block Categories (§9.1)
The seven categories of the Adaptive Platform (Figure 9.1):

1. **Runtime** — Execution Management, State Management, Log and Trace, Core, Operating System Interface
2. **Communication** — Communication Management, Raw Data Stream, Network Management, Time Synchronization, Automotive API Gateway
3. **Storage** — Persistency, Remote Persistency
4. **Security** — Cryptography, Intrusion Detection System Manager, Firewall
5. **Safety** — Platform Health Management, Safe Hardware Acceleration
6. **Configuration** — Update and Configuration Management, Vehicle Update and Configuration Management
7. **Diagnostics** — Diagnostic Management

### Execution Management (§9.2.1)
| Property | Value |
|----------|-------|
| Name | Execution Management |
| ShortName | exec |
| Category | Runtime |
| Daemon-based | Yes |

**Responsibilities:** Controls all Processes of the AP and Adaptive Applications — starts, configures, stops Processes in configured Function Group States using OS interfaces. Manages resource limits (CPU time, memory) via Resource Groups. Is the entry point of the AP (started by OS during boot). Optionally supports authenticated startup (chain-of-trust from a Trust Anchor; validates authenticity/integrity of processes before execution).

### State Management (§9.2.2)
| Property | Value |
|----------|-------|
| Name | State Management |
| ShortName | sm |
| Category | Runtime |
| Daemon-based | Yes |

**Responsibilities:** Determines the desired target state of the AUTOSAR Runtime (the set of active Function Group States) based on application-specific inputs. Delegates to Execution Management to switch individual Function Group States. **Unique characteristic:** The logic of State Management may be implemented as application-specific code (SMControlApplication) and then configured/integrated with the AP stack — it is not entirely part of the AP stack.

## Requirements
Not specified in source.

## API / Interface

### Execution Management — Defined Interfaces

**ExecutionClient** (aapAPI, aapNativeInterface)
| Operation | Description |
|-----------|-------------|
| `Create()` | Named constructor for this interface. |
| `ReportExecutionState(ExecutionState)` | Report the internal state of a Process to Execution Management. |

**StateClient** (aapAPI, aapNativeInterface)
| Operation | Description |
|-----------|-------------|
| `Create(function)` | Named constructor; requires a callback invoked if a FunctionGroup changes state unexpectedly (without prior SetState). |
| `GetExecutionError()` | Returns the execution error that caused an unexpected FunctionGroup state change. |
| `GetInitialMachineStateTransitionResult()` | Retrieve result of Machine State initial transition to Startup. |
| `SetState(FunctionGroupState): Future` | Request a FunctionGroup State transition for a single FunctionGroup. |

**FunctionGroup** (aapAPI, aapPortInterface — Meta-model: StateClientInterface)
| Operation | Description |
|-----------|-------------|
| `Create()` | Creates a FunctionGroup (representing one defined in the Manifest). |

**FunctionGroupState** (aapAPI, aapNativeInterface)
| Operation | Description |
|-----------|-------------|
| `Create()` | Creates a FunctionGroupState (representing one defined in the Manifest). |

### Execution Management — Provided Interfaces (Table 9.2)
| Interface | Requiring Functional Clusters |
|-----------|-------------------------------|
| ExecutionClient | Automotive API Gateway, Communication Management, Cryptography, Diagnostic Management, Firewall, Intrusion Detection System Manager, Network Management, Platform Health Management, State Management, Time Synchronization, Update and Configuration Management, Vehicle Update and Configuration Management |
| FunctionGroup | State Management |
| FunctionGroupState | State Management |
| StateClient | State Management |

### Execution Management — Required Interfaces (Table 9.3)
| Interface | Purpose |
|-----------|---------|
| ManifestAccessor | Read configuration of Function Groups and Processes from the Manifest |
| Multi-Process System Interface (aapInternal) | Start, configure, and control OS-level processes |
| Log and Trace :: Logger | Log standardized messages |
| Platform Health Management :: SupervisedEntity | Enable supervision of its process(es) by PHM |

### State Management — Defined Interfaces

**StateMachineService** (aapAraComServiceInterface, aapAPI)
| Operation | Description |
|-----------|-------------|
| `RequestTransition()` | Request a transition in the referenced StateMachine. |

**UpdateAllowedService** (aapAraComServiceInterface, aapAPI)
| Field | Description |
|-------|-------------|
| `UpdateAllowed` | Controls if an update is allowed or not. |

**StateMachineNotification** (aapAraComServiceInterface, aapAPI)
| Field | Description |
|-------|-------------|
| `CurrentState` | The current state of the StateMachine (InTransition if between states). |

**UpdateRequest** (aapAraComServiceInterface — Internal)
| Operation | Description |
|-----------|-------------|
| `PrepareRollback()` | Prepares affected Function Groups for a rollback. |
| `PrepareUpdate()` | Prepares affected Function Groups for an update. |
| `RequestUpdateSession()` | Requests an update session; SM may decline if machine is not in an updatable state. |
| `ResetMachine()` | Requests an orderly reset; all information shall be persisted before reset. |
| `StopUpdateSession()` | Ends an update session. |
| `VerifyUpdate()` | Verifies affected Function Groups after an update. |
| `ResetMachineNotifier` (Field) | Set by SM to inform UCM about changes during/after ResetMachine processing. |

**S2RHub** (aapAPI, aapPortInterface — Meta-model: SuspendToRamHubInterface)
| Operation | Description |
|-----------|-------------|
| `EnterSuspendToRamOs()` | Trigger the OS to enter suspend-to-RAM state. |
| `RequestToEnterSuspendMode()` | Request all S2RSatellites to enter suspend state. |
| `RequestToLeaveSuspendMode()` | Request all registered S2RSatellites to leave suspend state. |

**S2RSatellite** (aapAPI, aapPortInterface — Meta-model: SuspendToRamSatelliteInterface)
| Operation | Description |
|-----------|-------------|
| `Create()` | Constructor. |
| `Offer()` | Enable potential invocations of handlers. |
| `StopOffer()` | Disable invocations of handlers. |
| `EnterSuspendMode()` (aapCallbackMethod) | Called to enter Suspend Mode. |
| `LeaveSuspendMode()` (aapCallbackMethod) | Called to leave Suspend Mode. |

### State Management — Provided Interfaces (Table 9.4)
| Interface | Requiring Functional Clusters |
|-----------|-------------------------------|
| UpdateRequest | Update and Configuration Management |

### State Management — Required Interfaces (Table 9.5)
| Interface | Purpose |
|-----------|---------|
| Execution Management :: ExecutionClient | Report state of SM process(es) |
| Execution Management :: FunctionGroup | Construct FunctionGroupStates |
| Execution Management :: FunctionGroupState | Request FunctionGroup State transitions |
| Execution Management :: StateClient | Request FunctionGroup State transitions |
| Log and Trace :: Logger | Log standardized messages |
| Network Management :: NetworkHandle | Retrieve information about network status |
| Persistency :: KeyValueStorage | Store internal state of State Management |
| Platform Health Management :: RecoveryAction | Trigger failure recovery |
| Platform Health Management :: SupervisedEntity | Enable supervision of SM process(es) by PHM |

## Behavior & Constraints
- All processes started by Execution Management (AP platform processes and Adaptive Application processes) **shall** report their execution state via `ExecutionClient`.
- During authenticated startup, Execution Management validates authenticity and integrity of Processes before allowing execution; violations prevent execution.
- State Management's `StateClient::Create()` callback is invoked if a FunctionGroup changes to an undefined state **without** a prior `SetState()` request — this is the abnormal state change detection mechanism.
- `S2RHub` is intended only for use within State Management or by an SMControlApplication — not for regular Adaptive Applications.
- If an Adaptive Application's `S2RSatellite` receives `EnterSuspendMode()`, it should prepare for OS suspension at any time: persist data, stop offering services, stop safety activities, etc.

## Rationale & Design Notes
Execution Management as the "entry point" of the AP is a fundamental design decision. By starting everything, it can enforce authenticated startup (chain-of-trust) and resource limits before any application code runs. This is the hook for platform-level security and safety enforcement.

State Management's unique partial-OEM nature (the SMControlApplication) reflects the reality that the machine's desired operating states are vehicle-application-specific and cannot be fully standardized. The SM architecture provides the mechanism (Function Group State transitions) while leaving the policy (what state to request when) to the OEM's SMControlApplication. This is the Dependency Inversion Principle applied at the architecture level.

The Suspend-to-RAM (S2R) interfaces reflect the need to support power management in modern automotive SoCs. The hub/satellite pattern allows State Management (or the SMControlApplication) to coordinate a system-wide graceful preparation for suspend without requiring each application to know about all others.

## Implementation Notes for C++
- `ExecutionClient::Create()` is a named constructor (factory method) — consistent with the platform pattern of not using raw constructors for interfaces that require platform-side registration.
- `StateClient::Create(function)` takes a callback by value; the callback will be invoked from the Execution Management daemon context on unexpected state changes.
- `S2RSatellite` uses the Offer/StopOffer pattern — applications must call `Offer()` to enable `EnterSuspendMode()`/`LeaveSuspendMode()` callbacks and `StopOffer()` before destruction.

## Open Points / TBDs
Not specified in source.

## Cross-References
- **Source:** AUTOSAR_AP_EXP_SWArchitecture R25-11, §9.1–§9.2.2 (pp. 44–53)
- **Related specs:** AUTOSAR_AP_SWS_CommunicationManagement, AUTOSAR_AP_TPS_ManifestSpecification
- **Implements:**
- **ARXML:**