---
title: "Use-Case View: Template and Execution Management Use Cases (pp 178-187)"
slug: "exp-swa-use-case-view"
doc_source: "AUTOSAR_AP_EXP_SWArchitecture"
doc_version: "R25-11"
doc_type: "EXP"
page_range: "178-187"
section_ids: ["10", "10.1", "10.1.1", "10.1.2"]
cluster: "PlatformDesign"
tags:
  - "UseCaseView"
  - "ExecutionManagement"
  - "StateManagement"
  - "PlatformHealthManagement"
  - "FunctionGroupState"
  - "MachineFunctionGroup"
  - "Startup"
  - "Shutdown"
  - "SupervisionFailure"
related:
  - "exp-swa-use-case-view-pp188-197"
  - "exp-swa-runtime-view"
depends_on: []
implements: []
arxml_refs: []
uml_artifacts:
  - figure: "10.1"
    caption: "Use cases for Execution Management"
    extraction_method: "pending_vision"
  - figure: "10.2"
    caption: "Use cases for State Management"
    extraction_method: "pending_vision"
status: "extracted"
extraction_date: "2026-02-28"
confidence: "high"
notes: "Chapter 10 opens with the use-case template and then covers Execution Management use cases (Start Adaptive Platform, Shutdown Adaptive Platform, Change Function Group State) and State Management use cases (Change System State, Recover from Supervision Failure)."
---

# Use-Case View: Template and Execution Management Use Cases (pp 178-187)

## Purpose

Chapter 10 provides an overview of the use cases of the AUTOSAR Adaptive Platform at the Functional Cluster level. Use cases are specified solution-neutrally; detailed interaction sequences are deferred to Chapter 11 (Runtime View). This chunk introduces the use-case template and covers the Runtime category: Execution Management and State Management use cases.

## Scope & Boundaries

Covers §10 (use-case view overview and template), §10.1.1 (Execution Management: Start Adaptive Platform, Shutdown Adaptive Platform, Change Function Group State), §10.1.2 (State Management: Change System State, Recover from Supervision Failure with scenarios Recover by System State Change and Recover by Watchdog Reset).

## Key Concepts

| Term | Definition |
|------|------------|
| Use Case | A solution-neutral description of a platform behaviour at Functional Cluster level; defined with triggering actors, participating actors, preconditions, invariants, postconditions, and scenarios. |
| Supporting Use Case | A use case factored out for common behaviour via include/extend only; not triggered directly by an actor. |
| Triggering Actor | An actor that initiates the use case. |
| Participating Actor | An actor that takes part in but does not initiate the use case. |
| Function Group State | A named state of a Function Group that determines which processes are running. |
| Machine Function Group State | Predefined Function Group States for the machine lifecycle: Startup, Running, Shutdown, etc. |
| Start Adaptive Platform | Use case describing startup of the entire AUTOSAR Adaptive Platform from OS boot. |
| Shutdown Adaptive Platform | Use case describing orderly shutdown of the Adaptive Platform. |
| Change Function Group State | Use case describing the transition of a Function Group to a new state, causing processes to start or stop. |
| Change System State | Use case describing a state change of the running system (process set) triggered by an SMControlApplication. |
| Recover from Supervision Failure | Use case describing recovery from a supervision failure detected by Platform Health Management. |
| SMControlApplication | A project-specific Adaptive Application that calls RequestTransition to trigger system state changes. |
| kSMCanNotHandleRecovery | Error code returned by State Management when it cannot handle a supervision failure; triggers Watchdog reset. |

## Architecture

The use-case hierarchy for the Runtime category is:

```
Runtime
├── Execution Management
│   ├── Start Adaptive Platform
│   │   └── includes: Change Function Group State (Startup)
│   ├── Shutdown Adaptive Platform
│   │   └── includes: Change Function Group State (Shutdown)
│   └── Change Function Group State  ← supporting use case
└── State Management
    ├── Change System State
    └── Recover from Supervision Failure
        └── extends: Change System State (conditional)
```

Actors involved:
- Operating System — triggers Start Adaptive Platform, participates in Shutdown and Change Function Group State.
- State Management — triggers Shutdown Adaptive Platform and Change Function Group State.
- Adaptive Application — participates in Change Function Group State (reports execution state).
- Platform Health Management — participates in Change Function Group State (supervision coordination).
- SMControlApplication — triggers Change System State.
- Execution Management — participates in Change System State.
- Platform Health Management — triggers Recover from Supervision Failure.

## Requirements

| Req ID | Requirement | Rationale |
|--------|-------------|-----------|
| (implicit) | The standardized Machine Function Group State named Startup shall be entered as a postcondition of Start Adaptive Platform. | Ensures platform bootstrap is complete before applications run. |
| (implicit) | State Management shall be part of the Startup Machine Function Group State. | State Management must be available to control further Function Group State transitions. |
| (implicit) | Platform Health Management shall be started within the Watchdog timeout of the Machine boot. | Platform Health Management services the Watchdog; timeout expiry causes a machine reset. |
| (implicit) | State Management shall call StopOffer() before shutdown to prevent further RecoveryHandler invocations. | Prevents supervision failure callbacks after State Management begins shutting down. |

## API / Interface

Not applicable (use-case view describes behaviour, not APIs). Relevant interfaces used in scenarios:
- `ExecutionManagement::SetState(FunctionGroupState)` — used to request state transitions.
- `StateManagement::RequestTransition(newState)` — called by SMControlApplication.
- `PlatformHealthManagement::RecoveryHandler()` — callback invoked on supervision failure.
- `PlatformHealthManagement::FireWatchdogReaction()` — triggered when kSMCanNotHandleRecovery is returned.
- `AdaptiveApplication::ReportExecutionState(kRunning)` — reported to Execution Management during startup.

## Behavior & Constraints

### Start Adaptive Platform

- **Precondition:** Base software (OS/hypervisor) is initialized and running.
- **Invariant:** OS configuration (base software processes) remains unchanged.
- **Postcondition:** Machine Function Group State "Startup" has been entered.
- **Default Scenario:** Start Adaptive Platform with Supervision of Adaptive Applications — includes Platform Health Management startup and startup of at least one supervised Adaptive Application.
- The Watchdog must be enabled before Execution Management starts; Platform Health Management must begin serving the Watchdog before the Watchdog timeout expires.

### Shutdown Adaptive Platform

- **Precondition:** None.
- **Postcondition:** The AUTOSAR Adaptive Platform has been shut down.
- **Default Scenario:** Shutdown with Supervision — includes shutdown of Platform Health Management that performs supervision.
- Triggered by State Management requesting Machine Function Group State "Shutdown."
- Only Execution Management, State Management, and a project-specific shutdownApp are typically configured in the Shutdown state.

### Change Function Group State

- **Precondition:** None.
- **Invariant:** OS configuration (base software processes) remains unchanged.
- **Postcondition:** The requested Function Group State has been entered successfully.
- **Default Scenario:** Regular Change Function Group State.
- Applicable to both application-defined and platform-predefined (Machine) Function Group States.
- Execution Management terminates processes not in the target state, then starts new ones in order of their StateDependentStartupConfig.

### Change System State

- **Precondition:** System is not in Machine State Shutdown.
- **Postcondition:** The system state (running process set) has changed.
- **Default Scenario:** SMControlApplication calls RequestTransition; State Management determines desired Function Group States and calls SetState.

### Recover from Supervision Failure

- **Precondition:** State Management is registered with PlatformHealthManagement RecoveryAction interface (Offer called).
- **Postcondition:** No defined postcondition.
- **Scenarios:**
  - *Recover by System State Change* (default): Platform Health Management calls RecoveryHandler(); State Management determines new desired state and triggers Change System State.
  - *Recover by Watchdog Reset* (alternate): State Management returns kSMCanNotHandleRecovery; Platform Health Management calls FireWatchdogReaction() causing Machine restart.

## Rationale & Design Notes

The use-case view deliberately avoids include/extend relationships between functional-cluster-level use cases to prevent "programming with use cases." This keeps each use case independently understandable and avoids implicit coupling between specifications.

The two recovery scenarios for supervision failure (system state change vs. Watchdog reset) reflect a graduated response policy: prefer non-destructive recovery first; resort to machine restart only when State Management itself has failed.

## Implementation Notes for C++

Not specified in source.

## Open Points / TBDs

- Additional Functional Clusters and application processes beyond Platform Health Management may need to be started in the Startup state depending on implementation and project needs.
- Concrete scenarios for all listed use cases are provided in Chapter 11 (Runtime View).

## Cross-References

- **Source:** AUTOSAR_AP_EXP_SWArchitecture R25-11, §10, §10.1.1, §10.1.2
- **Related specs:** AUTOSAR Execution Management specification; AUTOSAR State Management specification
- **Implements:** Platform startup, shutdown, and supervision-recovery use cases
- **ARXML:** StateDependentStartupConfig, ModeDeclaration, ModeDeclarationGroup (see Appendix A)
