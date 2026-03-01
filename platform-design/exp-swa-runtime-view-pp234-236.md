---
title: "Runtime View: Platform Health Management Scenarios (pp 234-236)"
slug: "exp-swa-runtime-view-pp234-236"
doc_source: "AUTOSAR_AP_EXP_SWArchitecture"
doc_version: "R25-11"
doc_type: "EXP"
page_range: "234-236"
section_ids: ["11.5.1"]
cluster: "PlatformDesign"
tags:
  - "RuntimeView"
  - "PlatformHealthManagement"
  - "Watchdog"
  - "SupervisionFailure"
  - "AliveSupervision"
  - "LogicalSupervision"
  - "IntrusionDetectionSystem"
  - "RecoveryHandler"
  - "ReportCheckpoint"
related:
  - "exp-swa-runtime-view-pp224-233"
  - "exp-swa-deployment-view"
depends_on: []
implements: []
arxml_refs: []
uml_artifacts:
  - figure: "11.22"
    caption: "Scenario: Manage Watchdog"
    extraction_method: "pending_vision"
  - figure: "11.23"
    caption: "Scenario: Report Supervision Failure"
    extraction_method: "pending_vision"
  - figure: "11.24"
    caption: "Scenario: Recover from Critical Supervision Failure in Execution Management"
    extraction_method: "pending_vision"
  - figure: "11.25"
    caption: "Scenario: Recover from Critical Supervision Failure in State Management"
    extraction_method: "pending_vision"
  - figure: "11.26"
    caption: "Scenario: Report Checkpoint"
    extraction_method: "pending_vision"
status: "extracted"
extraction_date: "2026-02-28"
confidence: "high"
notes: "Covers all five PHM runtime scenarios: Manage Watchdog (cyclic AliveNotification), Report Supervision Failure (with kActionHandled, kFireWatchdogReaction, and timeout branches), Recover from Critical Supervision Failure in Execution Management, Recover from Critical Supervision Failure in State Management, and Report Checkpoint (with access-granted and access-denied branches)."
---

# Runtime View: Platform Health Management Scenarios (pp 234-236)

## Purpose

This section documents the five Platform Health Management runtime scenarios: the cyclic Watchdog management loop, supervision failure reporting and recovery, critical supervision failure handling for Execution Management and State Management processes, and checkpoint reporting including the IDS access-check path.

## Scope & Boundaries

Covers §11.5.1.1 (Manage Watchdog), §11.5.1.2 (Report Supervision Failure), §11.5.1.3 (Recover from Critical Supervision Failure in Execution Management and in State Management), §11.5.1.4 (Report Checkpoint).

## Key Concepts

| Term | Definition |
|------|------------|
| checkSupervisions() | Internal PHM operation that regularly checks all registered supervisions (Alive, Deadline, Logical). |
| AliveNotification() | PHM call to the Watchdog Interface, cyclically called to prevent watchdog timeout. |
| supervisionFailed() | Internal (aapInformative) PHM operation triggered when a supervision check detects a failure. |
| handleSupervisionFailure() | Internal (aapInformative) PHM operation that initiates the failure handling sequence. |
| RecoveryHandler() | Callback from PHM into State Management; returns kActionHandled, kFireWatchdogReaction, or times out. |
| kActionHandled | Return value from State Management indicating it will handle the supervision failure. |
| kFireWatchdogReaction | Return value from State Management indicating it cannot handle the failure; PHM must fire Watchdog. |
| FireWatchdogReaction() | PHM call to the Watchdog Interface to trigger a machine restart. |
| StopOffer() | State Management call to PHM to deregister from RecoveryHandler notifications during shutdown. |
| ReportCheckpoint() | Application or Functional Cluster call to PHM to report a supervision checkpoint. |
| checkAccess() | Internal (aapInformative) PHM operation verifying whether the caller is allowed to report the checkpoint. |
| handleReportedCheckpoint() | Internal (aapInformative) PHM operation processing the checkpoint for the applicable supervision mode. |
| ReportEvent() | IDS Manager operation called by PHM when checkpoint access is denied. |
| wrongCheckpointId | An incorrect checkpoint ID used in failure scenario sequences to trigger a supervision failure. |

## Architecture

### Manage Watchdog (Figure 11.22)

```
loop:
  PHM → [aapInformative] checkSupervisions()
  PHM → Watchdog::AliveNotification()
```

PHM regularly checks its supervisions and cyclically calls `AliveNotification()` to report aliveness to the hardware Watchdog. This loop must complete within the Watchdog timeout interval.

### Report Supervision Failure (Figure 11.23)

```
Precondition: StateManagement::Offer() [State Management has registered]

AdaptiveApplication → PHM::ReportCheckpoint(wrongCheckpointId)
PHM → [aapInformative] handleSupervisionFailure()
PHM → StateManagement::RecoveryHandler()

alt [action handled]:
  StateManagement returns: kActionHandled

alt [watchdog reaction requested]:
  StateManagement returns: kFireWatchdogReaction
  PHM → Watchdog::FireWatchdogReaction()

alt [timeout]:
  [no return from RecoveryHandler within configured timeout]
  PHM → Watchdog::FireWatchdogReaction()

StateManagement → PHM::StopOffer()   [during SM shutdown]
```

Three outcomes for the RecoveryHandler call:
1. **kActionHandled** — State Management handles the failure (e.g., via a system state change).
2. **kFireWatchdogReaction** — State Management cannot handle it; PHM fires Watchdog immediately.
3. **Timeout** — State Management does not respond within the configured Manifest timeout; PHM fires Watchdog.

### Recover from Critical Supervision Failure in Execution Management (Figure 11.24)

```
ExecutionManagement → PHM::ReportCheckpoint(wrongCheckpointId)
PHM → [aapInformative] handleSupervisionFailure()
PHM → Watchdog::FireWatchdogReaction()
```

Supervision failures in Execution Management are always **critical**: Execution Management is required to recover from supervision failures itself, so any failure in Execution Management immediately triggers a Watchdog reset without consulting State Management.

### Recover from Critical Supervision Failure in State Management (Figure 11.25)

```
StateManagement → PHM::ReportCheckpoint(wrongCheckpointId)
PHM → [aapInformative] handleSupervisionFailure()
PHM → Watchdog::FireWatchdogReaction()
```

Supervision failures in State Management are also **critical**: State Management is required to handle recovery; if State Management itself fails, it cannot handle its own recovery, so PHM immediately fires the Watchdog.

### Report Checkpoint (Figure 11.26)

```
AdaptiveApplication → PHM::ReportCheckpoint()
PHM → [aapInformative] checkAccess()

alt [access granted]:
  PHM → [aapInformative] handleReportedCheckpoint()
  [PHM handles checkpoint per supervision mode]

alt [access denied]:
  PHM → IntrusionDetectionSystemManager::ReportEvent()
```

PHM first checks whether the calling application is allowed to report the checkpoint. If access is granted, PHM processes the checkpoint internally per the supervision mode (Alive/Deadline/Logical). If access is denied, PHM reports a security event to IDS Manager.

## Requirements

| Req ID | Requirement | Rationale |
|--------|-------------|-----------|
| (implicit) | PHM shall call AliveNotification() cyclically within the Watchdog timeout interval. | Failure to service the Watchdog causes a machine reset. |
| (implicit) | PHM shall call FireWatchdogReaction() if RecoveryHandler() does not return within the configured timeout. | Prevents the system from being stuck in an unresponsive state indefinitely. |
| (implicit) | A supervision failure in Execution Management shall always result in FireWatchdogReaction(). | Execution Management is the critical component that manages all other processes; its failure is unrecoverable without a restart. |
| (implicit) | A supervision failure in State Management shall always result in FireWatchdogReaction(). | State Management is critical for recovery coordination; its failure means no recovery is possible without a restart. |
| (implicit) | State Management shall call StopOffer() before shutdown to prevent further RecoveryHandler invocations. | Avoids supervision failure callbacks reaching a partially-shutdown State Management. |

## Behavior & Constraints

- The Manage Watchdog loop is the most critical timing constraint in the Adaptive Platform: if PHM fails to call `AliveNotification()` within the hardware watchdog timeout, the machine resets. This is why Platform Health Management must start before the Watchdog timeout expires after machine boot.
- The timeout for `RecoveryHandler()` is configured in the Manifest; it is platform/project-specific.
- Critical supervision failures (Execution Management and State Management) bypass the `RecoveryHandler` mechanism entirely; PHM calls `FireWatchdogReaction()` directly without consulting State Management.
- IDS Manager participation in `Report Checkpoint` (access-denied path) integrates the supervision mechanism with the security event infrastructure.
- `wrongCheckpointId` in the failure sequences represents any checkpoint report that triggers a supervision failure (wrong ID, out-of-sequence, or outside deadline window).

## Rationale & Design Notes

The distinction between recoverable (non-critical) and critical supervision failures reflects different fault-tolerance strategies. For non-critical failures, the graduated response (State Management attempts recovery → Watchdog reset if it cannot) gives the system an opportunity to self-heal via state transitions. For Execution Management and State Management failures, there is no recovery pathway other than a full restart.

The access check in `ReportCheckpoint` (checkAccess + IDS ReportEvent path) provides intrusion detection capability: if a malicious or buggy process attempts to report checkpoints it should not have access to, this is flagged as a security event, allowing the IDS to detect anomalous behaviour even within the supervision subsystem.

## Implementation Notes for C++

Not specified in source.

## Open Points / TBDs

- The exact Manifest configuration for the RecoveryHandler timeout is not specified in this document; refer to the AUTOSAR PHM specification.
- The IDS Manager security event type triggered by unauthorized checkpoint reporting is not detailed here.

## Cross-References

- **Source:** AUTOSAR_AP_EXP_SWArchitecture R25-11, §11.5.1.1–§11.5.1.4
- **Related specs:** AUTOSAR Platform Health Management specification; AUTOSAR IDS specification
- **Implements:** PHM Watchdog management, supervision failure handling, checkpoint reporting runtime scenarios
- **ARXML:** StartupConfig.timeout (see Appendix A)
