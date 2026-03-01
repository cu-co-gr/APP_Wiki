---
title: "Use-Case View: Security, Safety, and UCM Configuration Use Cases (pp 198-207)"
slug: "exp-swa-use-case-view-pp198-207"
doc_source: "AUTOSAR_AP_EXP_SWArchitecture"
doc_version: "R25-11"
doc_type: "EXP"
page_range: "198-207"
section_ids: ["10.4", "10.4.1", "10.5", "10.5.1", "10.5.2", "10.6", "10.6.1"]
cluster: "PlatformDesign"
tags:
  - "Firewall"
  - "IntrusionDetectionSystem"
  - "PlatformHealthManagement"
  - "Watchdog"
  - "SafeHardwareAcceleration"
  - "UpdateAndConfigurationManagement"
  - "SoftwarePackage"
  - "MIMD"
  - "SIMD"
  - "OTA"
related:
  - "exp-swa-use-case-view-pp188-197"
  - "exp-swa-use-case-view-pp208-213"
depends_on: []
implements: []
arxml_refs: []
uml_artifacts:
  - figure: "10.11"
    caption: "Use cases for Firewall"
    extraction_method: "pending_vision"
  - figure: "10.12"
    caption: "Use case Manage Watchdog"
    extraction_method: "pending_vision"
  - figure: "10.13"
    caption: "Use case Report Supervision Failure"
    extraction_method: "pending_vision"
  - figure: "10.14"
    caption: "Use case Recover from Critical Supervision Failure"
    extraction_method: "pending_vision"
  - figure: "10.15"
    caption: "Use case Report Checkpoint"
    extraction_method: "pending_vision"
  - figure: "10.16"
    caption: "Use cases for Safe Hardware Acceleration"
    extraction_method: "pending_vision"
  - figure: "10.17"
    caption: "Use cases for transferring and processing SW packages"
    extraction_method: "pending_vision"
  - figure: "10.18"
    caption: "Use cases for activating and rolling-back SW packages"
    extraction_method: "pending_vision"
  - figure: "10.19"
    caption: "Use case for providing update related information"
    extraction_method: "pending_vision"
status: "extracted"
extraction_date: "2026-02-28"
confidence: "high"
notes: "Covers Security (Firewall: Switch Firewall State, Report Security Event), Safety (PHM: Manage Watchdog, Fire Watchdog Reaction, Report Supervision Failure, Recover from Critical Supervision Failure, Report Checkpoint; SHA: MIMD, SIMD), and Configuration (UCM: Transfer SW Package, Process SW Package, Activate SW Package, Perform Rollback, Provide SW Package Update Information)."
---

# Use-Case View: Security, Safety, and UCM Configuration Use Cases (pp 198-207)

## Purpose

This section covers the Security category (Firewall), Safety category (Platform Health Management and Safe Hardware Acceleration), and the Configuration category's UCM use cases for software package lifecycle management.

## Scope & Boundaries

Covers §10.4.1 (Firewall: Switch Firewall State, Report Security Event), §10.5.1 (Platform Health Management: Manage Watchdog, Fire Watchdog Reaction, Report Supervision Failure, Recover from Critical Supervision Failure, Report Checkpoint), §10.5.2 (Safe Hardware Acceleration: Process Multiple Instructions on Multiple Data [MIMD], Process Single Instruction on Multiple Data [SIMD]), §10.6.1 (UCM: Transfer SW Package, Process SW Package, Activate SW Package, Perform Rollback, Provide SW Package Update Information).

## Key Concepts

| Term | Definition |
|------|------------|
| Switch Firewall State | Use case for an Adaptive Application switching the active firewall state, causing new firewall rules to be applied. |
| Report Security Event | Use case for the Firewall reporting a blocked-packet event to Intrusion Detection System Manager. |
| Manage Watchdog | Use case for Platform Health Management cyclically reporting aliveness to the hardware Watchdog. |
| Fire Watchdog Reaction | Use case triggered when Platform Health Management cannot handle a supervision failure via State Management; results in Machine restart via Watchdog. |
| Report Supervision Failure | Use case triggered by a supervision failure detected by PHM; notifies State Management via RecoveryHandler(). |
| Recover from Critical Supervision Failure | Use case for critical failures in Execution Management or State Management processes; always triggers Watchdog reset. |
| Report Checkpoint | Use case for Adaptive Applications and Functional Clusters reporting a checkpoint to Platform Health Management for Alive/Deadline/Logical supervision. |
| MIMD (Multiple Instruction Multiple Data) | SHA use case for executing different algorithms on multiple data sets simultaneously (e.g., sensor fusion). |
| SIMD (Single Instruction Multiple Data) | SHA use case for executing the same algorithm over multiple data sets simultaneously (e.g., LiDAR outlier filtering). |
| Transfer SW Package | UCM use case for block-wise or streaming transfer of a Software Package and its metadata. |
| Process SW Package | UCM use case for modifying (install/update/remove) an individual Software Package. |
| Activate SW Package | UCM use case for activating a processed Software Package, shutting down old processes and removing previous versions. |
| Perform Rollback | UCM use case for reverting Software Package processing and cleaning up related data. |
| Provide SW Package Update Information | UCM use case for querying information about software update state (campaigns, history, cluster info, available packages). |

## Architecture

### Security — Firewall

```
Firewall
├── Switch Firewall State  (triggered by: Adaptive Application)
└── Report Security Event  (triggered by: Operating System; participates: IDS Manager)
```

### Safety — Platform Health Management

```
Platform Health Management
├── Manage Watchdog         (internal trigger; participates: Watchdog)
├── Fire Watchdog Reaction  (internal trigger; participates: Watchdog)
│   ← included by: Recover from Critical Supervision Failure
│   ← extends:     Report Supervision Failure (when SM cannot handle)
├── Report Supervision Failure  (triggered by: supervision failure detection)
│   └── extends: Fire Watchdog Reaction (conditional)
├── Recover from Critical Supervision Failure  (triggered by: critical failure)
│   └── includes: Fire Watchdog Reaction
└── Report Checkpoint  (triggered by: Adaptive Application or daemon Functional Cluster)
```

### Configuration — UCM

```
UCM
├── Transfer SW Package      (triggered by: VUCM)
├── Process SW Package       (triggered by: VUCM)
├── Activate SW Package      (triggered by: VUCM)
├── Perform Rollback         (triggered by: VUCM)
└── Provide SW Package Update Information  (triggered by: VUCM)
```

## Requirements

| Req ID | Requirement | Rationale |
|--------|-------------|-----------|
| (implicit) | Switch Firewall State postcondition: the active firewall state has changed and configured firewall rules have been applied to the underlying firewall implementation. | Ensures security policy is enforced immediately after state switch. |
| (implicit) | Report Security Event precondition: a rule for blocked messages and a corresponding Security Event have been configured in the Manifest. | Security events must be pre-declared to enable reporting. |
| (implicit) | Report Checkpoint precondition: none; postcondition: none. | Platform Health Management may handle checkpoint internally per supervision mode. |
| (implicit) | Transfer SW Package precondition: sufficient memory is available; service API has been subscribed to. | Prevents transfer initiation without sufficient resources. |
| (implicit) | Transfer SW Package invariant: transfer has no impact on running processes and existing installations. | Ensures live system is unaffected during transfer. |
| (implicit) | Process SW Package precondition: Software Package data is stored completely and consistently; UCM is not currently executing any ongoing processing, activation, or rollback. | Prevents concurrent modification operations. |
| (implicit) | Activate SW Package precondition: all Software Packages for activation have been successfully processed; UCM is not currently executing any ongoing task. | Ensures activation only follows complete, consistent processing. |
| (implicit) | Perform Rollback postcondition: the system has reached the state as before the processing tasks for the Software Packages in consideration. | All processes terminated and data removed. |
| (implicit) | Provide SW Package Update Information invariant: this use case is supposed to change no data at all. | Read-only query; must not have side effects. |

## API / Interface

Not applicable (use-case view). Key API references:

| Use Case | Key API Surface |
|----------|----------------|
| Switch Firewall State | Firewall::SwitchFirewallState() |
| Report Security Event | IntrusionDetectionSystemManager::EventReporter::ReportEvent() |
| Manage Watchdog | WatchdogInterface::AliveNotification() |
| Fire Watchdog Reaction | WatchdogInterface::FireWatchdogReaction() |
| Report Supervision Failure | PlatformHealthManagement::RecoveryHandler() (callback on State Management) |
| Report Checkpoint | PlatformHealthManagement::ReportCheckpoint() |
| Transfer SW Package | UCM::PackageManagement::TransferStart, TransferData, TransferExit |
| Process SW Package | UCM::PackageManagement::ProcessSwPackage |
| Activate SW Package | UCM::PackageManagement::Activate |
| Perform Rollback | UCM::PackageManagement::Rollback or RevertProcessedSwPackages |
| Provide SW Package Update Information | UCM::PackageManagement::GetHistory, GetSwClusterInfo, GetSwPackages, GetSwClusterChangeInfo, GetSwClusterManifestInfo |

## Behavior & Constraints

### Switch Firewall State

- The firewall rules configured in the Manifest for the target state are applied to the underlying implementation (e.g., OS TCP/IP stack tools or hardware firewall) in an implementation-specific way.

### Report Security Event

- Only triggered when a packet matches a rule configured for blocked messages **and** a Security Event has been configured for that rule in the Manifest.
- IDS Manager handles the generated Security Event.

### Report Checkpoint

- Triggered not only by Adaptive Applications but also by daemon-based Functional Clusters (Execution Management, State Management, UCM, Diagnostic Management, Time Synchronization, Cryptography, Communication Management, IDS Manager).
- If access is denied, PHM reports the denial to IDS Manager (security event).

### Safe Hardware Acceleration

- MIMD use case: different algorithms on multiple data sets simultaneously — exemplified by sensor fusion with multiple sensor inputs requiring different processing algorithms.
- SIMD use case: same algorithm on multiple data sets simultaneously — exemplified by LiDAR point cloud outlier filtering split into parallel blocks.
- Neither MIMD nor SIMD define specific scenarios in this document.

### UCM Use Cases

- **Transfer SW Package** invariant: transfer has no impact on running processes and existing installations; transfer state is persisted to enable suspension and resumption.
- **Process SW Package** covers installing a new package, updating an existing package, and removing a package — "Process SW Package" is a synonym for any kind of software modification.
- **Activate SW Package** requires State Management participation to set a specific Adaptive Platform state for the activation.
- **Perform Rollback** requires State Management participation for the rollback state.
- **Provide SW Package Update Information** postcondition: data obtained may have limited validity (especially data related to an ongoing campaign).

## Rationale & Design Notes

The separation of Transfer, Process, and Activate into three distinct use cases mirrors the UCM state machine, allowing each phase to be independently triggered, monitored, and cancelled. This three-phase design ensures that data transfer (potentially over an unreliable OTA link) is decoupled from the safety-critical activation step.

The Report Checkpoint use case covers all supervision modes (Alive, Deadline, Logical) through a single interface, with PHM internally routing checkpoint events to the appropriate supervision algorithm. The IDS Manager participation adds a security dimension to supervision.

## Implementation Notes for C++

Not specified in source.

## Open Points / TBDs

- MIMD and SIMD use cases have no defined scenarios ("None"); concrete implementation patterns are vendor-specific.
- The exact interaction between Cryptography and UCM during Process/Activate is described only as "may provide specific cryptographic services."

## Cross-References

- **Source:** AUTOSAR_AP_EXP_SWArchitecture R25-11, §10.4.1, §10.5.1, §10.5.2, §10.6.1
- **Related specs:** AUTOSAR PHM specification; AUTOSAR UCM specification; AUTOSAR Firewall specification
- **Implements:** Firewall, PHM, SHA, and UCM use cases
- **ARXML:** FirewallRule (see Appendix A), SoftwareCluster (see Appendix A)
