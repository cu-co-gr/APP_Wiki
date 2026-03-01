---
title: "Runtime View: Execution Management and State Management Scenarios (pp 214-223)"
slug: "exp-swa-runtime-view"
doc_source: "AUTOSAR_AP_EXP_SWArchitecture"
doc_version: "R25-11"
doc_type: "EXP"
page_range: "214-223"
section_ids: ["11", "11.1.1", "11.1.2"]
cluster: "PlatformDesign"
tags:
  - "RuntimeView"
  - "ExecutionManagement"
  - "StateManagement"
  - "PlatformHealthManagement"
  - "FunctionGroupState"
  - "Startup"
  - "Shutdown"
  - "AliveSupervision"
  - "RecoveryHandler"
  - "Watchdog"
related:
  - "exp-swa-use-case-view"
  - "exp-swa-runtime-view-pp224-233"
depends_on: []
implements: []
arxml_refs: []
uml_artifacts:
  - figure: "11.1"
    caption: "Scenario: Start Adaptive Platform with Supervision of Adaptive Applications"
    extraction_method: "pending_vision"
  - figure: "11.2"
    caption: "Scenario: Shutdown Adaptive Platform with Supervision of Adaptive Applications"
    extraction_method: "pending_vision"
  - figure: "11.3"
    caption: "Scenario: Change Function Group State"
    extraction_method: "pending_vision"
  - figure: "11.4"
    caption: "Scenario: Change System State"
    extraction_method: "pending_vision"
  - figure: "11.5"
    caption: "Scenario: Recover by System State Change"
    extraction_method: "pending_vision"
  - figure: "11.6"
    caption: "Scenario: Recover by Watchdog Reset"
    extraction_method: "pending_vision"
  - figure: "11.7"
    caption: "Scenario: Send IEEE1722 Stream"
    extraction_method: "pending_vision"
  - figure: "11.8"
    caption: "Scenario: Send IP Stream"
    extraction_method: "pending_vision"
status: "extracted"
extraction_date: "2026-02-28"
confidence: "high"
notes: "Chapter 11 opens with the runtime view philosophy and covers Execution Management startup/shutdown/change-FGS scenarios, State Management change-system-state and two supervision-failure-recovery scenarios, and opens Raw Data Stream with the Send IEEE1722 and Send IP Stream scenarios."
---

# Runtime View: Execution Management and State Management Scenarios (pp 214-223)

## Purpose

Chapter 11 shows the original design approach of the AUTOSAR Adaptive Platform for implementing selected use cases as concrete interaction sequences. All default scenarios show successful execution; alternate scenarios show error cases. Individual platform implementations may choose different internal designs; implementation-specific messages are denoted `aapInformative`.

## Scope & Boundaries

Covers §11 (runtime view overview), §11.1.1 Execution Management scenarios (Start Adaptive Platform with Supervision of Adaptive Applications, Shutdown Adaptive Platform with Supervision of Adaptive Applications, Change Function Group State), §11.1.2 State Management scenarios (Change System State, Recover by System State Change, Recover by Watchdog Reset), and the opening of §11.2.1 Raw Data Stream (Send IEEE1722 Stream, Send IP Stream via TCP/UDP).

## Key Concepts

| Term | Definition |
|------|------------|
| aapInformative | Stereotype denoting an implementation-specific interaction message; may differ between platform implementations. |
| SetState(FunctionGroupState) | Call from State Management to Execution Management to request a Function Group State transition. |
| ReportExecutionState(kRunning) | Call from Adaptive Application / Functional Cluster daemon to Execution Management indicating process is ready. |
| AliveNotification() | Periodic call from Platform Health Management to the Watchdog Interface to prevent watchdog timeout. |
| Offer() | Call from State Management to Platform Health Management to register for RecoveryHandler notifications. |
| RecoveryHandler() | Callback from Platform Health Management to State Management when a supervision failure is detected. |
| FireWatchdogReaction() | Call from Platform Health Management to Watchdog Interface when State Management cannot handle recovery. |
| kSMCanNotHandleRecovery | Error code returned by State Management when it cannot handle a supervision failure. |
| startStateTransition(old, new) | Internal Execution Management operation initiating a Function Group State transition. |
| SIGTERM | OS signal used by Execution Management to terminate processes during state transitions. |
| StartupConfig.timeout | Manifest-configured timeout for monitoring process startup/shutdown. |
| AliveSupervision | Supervision mode where PHM monitors periodic checkpoint reports from a process. |
| DeadlineSupervision | Supervision mode checking time between two checkpoints. |
| LogicalSupervision | Supervision mode checking the sequence of reported checkpoints. |

## Architecture

### Startup Sequence (Figure 11.1)

```
OS                    WatchdogInterface      ExecutionManagement    StateManagement    PHM                  AdaptiveApplication
 |                         |                        |                     |              |                         |
 | enable()                |                        |                     |              |                         |
 |------------------------>|                        |                     |              |                         |
 |                         |     main()             |                     |              |                         |
 |                         |----------------------->| [aapInformative]    |              |                         |
 |                         |                        | SetState(Startup)   |              |                         |
 |                         |                        | exec() → SM main()  |              |                         |
 |                         |                        |-------------------->| ReportExecutionState(kRunning)          |
 |                         |                        |                     |-----> PHM main() [opt]                 |
 |                         |                        |                     |              | AliveNotification()      |
 |                         |                        |                     |              |-->Watchdog               |
 |                         |                        |                     |              | Offer()                  |
 |                         |                        |                     |              | loop: performSupervision()|
 |                         |                        |                     | exec() → App main() [opt]              |
 |                         |                        |                     |              |         Initialize()     |
 |                         |                        |                     |              |         ReportExecState  |
 |                         |                        |                     |              |         ReportCheckpoint |
 |                         |                        | GetInitialMachineStateTransitionResult()                     |
 |                         |                        | ref: Change Function Group State (Running)                   |
```

### Shutdown Sequence (Figure 11.2)

- State Management requests Machine Function Group State "Shutdown" via `ref: Change Function Group State (Shutdown)`.
- Platform Health Management receives SIGTERM and calls `StopOffer()` then `shutdown()`.
- Execution Management sends SIGTERM to all processes not in the Shutdown state.
- A project-specific `shutdownApp` then issues the OS shutdown request.
- OS terminates remaining processes (State Management, Execution Management).

### Change Function Group State Sequence (Figure 11.3)

1. State Management calls `SetState(FunctionGroupState)` on Execution Management.
2. Execution Management calls `startStateTransition(old, new)`.
3. `determineObsoleteProcesses()` — identifies processes to terminate.
4. **Loop: Terminate obsolete processes** — for each process:
   - PHM is notified: `processTerminating(process)` → `stopSupervision()`.
   - Execution Management sends `SIGTERM`; process calls `Deinitialize()`.
5. `determineProcessesToStart()` — identifies new processes.
6. **Loop: Start processes** — for each new process:
   - OS: `exec()` → new Adaptive Application `main()`.
   - Application calls `Initialize()` then `ReportExecutionState(kRunning)`.
   - Execution Management notifies PHM: `processStarted(process, timestamp)` → `startAliveSupervision()`.
   - Application calls `ReportCheckpoint()` (starts Deadline/Logical supervision).

### Change System State Scenario (Figure 11.4)

```
SMControlApplication → StateManagement::RequestTransition(newState)
StateManagement → [aapInformative] determineDesiredFGState(): desiredState
StateManagement → ExecutionManagement::SetState(desiredState)
ExecutionManagement → [aapInformative] handleNewFGState()
```

### Recover by System State Change (Figure 11.5)

```
PHM::Offer() [precondition: SM has called Offer]
PHM → [aapInformative] supervisionFailed()
PHM → [aapInformative] handleFailedSupervision()
PHM → StateManagement::RecoveryHandler()
StateManagement → [aapInformative] determineDesiredFGState(): desiredState
ref: Change System State
```

### Recover by Watchdog Reset (Figure 11.6)

```
PHM::Offer()
PHM → [aapInformative] supervisionFailed()
PHM → [aapInformative] handleFailedSupervision()
PHM → StateManagement::RecoveryHandler()
StateManagement returns: kSMCanNotHandleRecovery
PHM → WatchdogInterface::FireWatchdogReaction()
```

### Send IEEE1722 Stream (Figure 11.7)

```
AdaptiveApplication → IEEE1722RawDataStreamProducer::Create()
AdaptiveApplication → Connect()
loop: AdaptiveApplication → WriteData()
AdaptiveApplication → Shutdown()
```

### Send IP Stream (Figure 11.8 — TCP example)

```
Client side:                             Server side:
RawDataStreamClient::Create()            RawDataStreamServer::Create()
Connect()                                WaitForConnection()
[TCP: SYN → SYN-ACK → ACK]  [aapInformative]
loop: WriteData()                        ReadData()
[aapInformative: data()]
Shutdown()
[TCP: FIN → ACK → FIN → ACK]  [aapInformative]
```

## Requirements

| Req ID | Requirement | Rationale |
|--------|-------------|-----------|
| (implicit) | Platform Health Management must begin serving the Watchdog before the Watchdog timeout expires after the Machine boot. | PHM is the only entity that services the hardware Watchdog; failure to start in time causes a machine reset. |
| (implicit) | Execution Management shall notify PHM before sending SIGTERM to a process (processTerminating). | Prevents PHM from flagging a gracefully-shutting-down process as a supervision failure. |
| (implicit) | Alive Supervision for a process shall start when Execution Management is notified that the process reached kRunning. | Ensures supervision is active only for running processes. |
| (implicit) | Deadline and Logical Supervision shall start when the first checkpoint is reported. | Process-specific supervision modes begin when the application's own supervision logic starts. |
| (implicit) | State Management shall call StopOffer() during shutdown to prevent further RecoveryHandler invocations. | Avoids supervision failure callbacks after State Management begins terminating. |

## Behavior & Constraints

- Only the default scenario for each use case is standardized; implementations may use different internal message sequences (marked `aapInformative`).
- The timeout configured in `StartupConfig.timeout` in the Manifest is used by Execution Management to monitor both process startup (time to reach kRunning) and shutdown (time between SIGTERM and process exit).
- `GetInitialMachineStateTransitionResult()` — called by the first Adaptive Application to start — determines the outcome of the initial Startup Machine Function Group State transition.
- For the IP stream scenario, both Client and Server can send and receive via the same stream for bidirectional protocol configurations (e.g., TCP). Data segmentation is handled internally.

## Rationale & Design Notes

The decision to use SIGTERM (rather than a platform-specific API) for process termination keeps Execution Management portable across POSIX-compliant operating systems and avoids coupling the termination mechanism to the AUTOSAR API layer.

The two-step supervision start (Alive starts at kRunning; Deadline/Logical starts at first checkpoint) reflects different supervision readiness: an application is "alive" from the moment it reaches running state, but deadline and logical supervision require the application's own supervision logic to begin, which happens only after initialization.

The `aapInformative` stereotype serves as a clear marker that the specified sequence is one valid implementation, not a normative requirement. This gives platform vendors the freedom to optimise internal communication (e.g., using shared memory instead of IPC messages).

## Implementation Notes for C++

Not specified in source.

## Open Points / TBDs

- The Receive Raw Data Stream scenarios (IEEE1722 and IP) are covered in the next chunk (pp 224-233).
- Only a small subset of all use cases has runtime scenarios defined; more will be added in future versions of the document.

## Cross-References

- **Source:** AUTOSAR_AP_EXP_SWArchitecture R25-11, §11, §11.1.1, §11.1.2, §11.2.1 (partial)
- **Related specs:** AUTOSAR Execution Management specification; AUTOSAR State Management specification; AUTOSAR PHM specification
- **Implements:** Startup, shutdown, state change, and supervision-recovery runtime scenarios
- **ARXML:** StartupConfig, StateDependentStartupConfig (see Appendix A)
