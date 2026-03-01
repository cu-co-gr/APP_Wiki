---
title: "Use-Case View: Vehicle Update and Configuration Management Use Cases (pp 208-213)"
slug: "exp-swa-use-case-view-pp208-213"
doc_source: "AUTOSAR_AP_EXP_SWArchitecture"
doc_version: "R25-11"
doc_type: "EXP"
page_range: "208-213"
section_ids: ["10.6.2"]
cluster: "PlatformDesign"
tags:
  - "VehicleUpdateAndConfigurationManagement"
  - "VUCM"
  - "OTA"
  - "Campaign"
  - "VehiclePackage"
  - "SoftwarePackage"
  - "FlashingAdapter"
  - "UNECE156"
  - "SafetyRelevant"
related:
  - "exp-swa-use-case-view-pp198-207"
  - "exp-swa-runtime-view"
depends_on: []
implements: []
arxml_refs: []
uml_artifacts:
  - figure: "10.20"
    caption: "Use case Transfer Vehicle Data"
    extraction_method: "pending_vision"
  - figure: "10.21"
    caption: "Use case Activate Campaign and derived use cases"
    extraction_method: "pending_vision"
  - figure: "10.22"
    caption: "Use case Cancel Campaign"
    extraction_method: "pending_vision"
  - figure: "10.23"
    caption: "Provide Vehicle Update Information"
    extraction_method: "pending_vision"
status: "extracted"
extraction_date: "2026-02-28"
confidence: "high"
notes: "Covers all VUCM use cases: Transfer Vehicle Data, Activate Campaign (abstract base), Activate Safety Relevant Campaign, Activate Non-Safety Relevant Campaign, Cancel Campaign, and Provide Vehicle Update Information."
---

# Use-Case View: Vehicle Update and Configuration Management Use Cases (pp 208-213)

## Purpose

This section documents the Vehicle Update and Configuration Management (VUCM) use cases that orchestrate vehicle-wide OTA software updates, covering the full lifecycle from data transfer through campaign activation, cancellation, and information querying.

## Scope & Boundaries

Covers §10.6.2 VUCM use cases: Transfer Vehicle Data, Activate Campaign (abstract), Activate Safety Relevant Campaign, Activate Non-Safety Relevant Campaign, Cancel Campaign, and Provide Vehicle Update Information.

## Key Concepts

| Term | Definition |
|------|------------|
| Transfer Vehicle Data | Use case for transferring data for updating software across the whole vehicle (Vehicle Package and Software Packages). |
| Activate Campaign | Abstract base use case for triggering modification of software (install/update/remove) on individual machines within a vehicle. |
| Activate Safety Relevant Campaign | Specialisation of Activate Campaign where OEM-specific safe state must be ensured before activation; requires Vehicle State Manager check. |
| Activate Non-Safety Relevant Campaign | Specialisation of Activate Campaign without safety-state constraints; optionally involves driver interaction. |
| Cancel Campaign | Use case for cancelling an ongoing campaign and reverting all instances to their pre-campaign state. |
| Provide Vehicle Update Information | Use case for querying vehicle update information (campaign status, history, Software Cluster info, available packages). |
| OTA Client | External actor (backend application) that controls vehicle package transfer and campaign activation. |
| Diagnostic Application | An application triggering update operations as part of a diagnostic routine on behalf of an external diagnostic client. |
| Vehicle Driver Interface | An application interacting with the human driver for update approval or status notification. |
| Vehicle State Manager | An application checking that the vehicle is in a safe state before allowing safety-relevant updates. |
| Flashing Adapter | Component that transfers or streams software packages to non-Adaptive Platform targets (Classic Platform or 3rd-party). |
| UNECE 156 | UN Regulation on Software Update Management Systems for vehicles; referenced for Vehicle Package metadata format. |

## Architecture

VUCM use-case hierarchy:

```
VUCM
├── Transfer Vehicle Data          (triggered by: OTA Client, Diagnostic Application)
│   └── participates: UCM, Flashing Adapter, Persistency, Log and Trace
├── Activate Campaign (abstract)   (triggered by: OTA Client, Diagnostic Application, Vehicle Driver Interface, Vehicle State Manager)
│   ├── Activate Safety Relevant Campaign  (base: Activate Campaign)
│   │   └── participates: Vehicle State Manager, Vehicle Driver Interface, Cryptography, Log and Trace
│   └── Activate Non-Safety Relevant Campaign  (base: Activate Campaign)
│       └── participates: Vehicle Driver Interface
├── Cancel Campaign                (triggered by: OTA Client, Diagnostic Application, Vehicle Driver Interface)
│   └── participates: UCM, Flashing Adapter, Cryptography, Log and Trace
└── Provide Vehicle Update Information  (triggered by: OTA Client, Diagnostic Application, Vehicle Driver Interface)
    └── participates: UCM, Flashing Adapter, Cryptography
```

## Requirements

| Req ID | Requirement | Rationale |
|--------|-------------|-----------|
| (implicit) | Transfer Vehicle Data precondition: sufficient memory or persistent storage is available to cover transfer of data. | Prevents starting a transfer that cannot complete. |
| (implicit) | Transfer Vehicle Data precondition: service APIs for VUCM have been successfully subscribed to by triggering applications. | Ensures communication channel is established before transfer. |
| (implicit) | Transfer Vehicle Data invariant: runtime system (processes, stored data) is not impacted by the transfer. | Data transfer must be non-disruptive to vehicle operation. |
| (implicit) | Transfer Vehicle Data postcondition: transfer of data has been completed or state has been stored for a suspended transfer to enable continuation. | Supports resumable transfers over unreliable OTA links. |
| (implicit) | Activate Campaign precondition: vehicle package data is stored completely and consistently in memory or persistent storage. | Activation must not proceed with partial package data. |
| (implicit) | Activate Campaign precondition: no other campaign activation or campaign cancellation is currently executing. | Prevents conflicting concurrent modifications. |
| (implicit) | Activate Campaign postcondition: all UCM instances involved in the activation have successfully completed their tasks. | Ensures vehicle-wide atomicity of the activation. |
| (implicit) | Activate Safety Relevant Campaign precondition: safety-relevant update is pending. | Specialisation only applies when safety-relevance has been asserted. |
| (implicit) | Cancel Campaign postcondition: all instances involved have reached the same state as before the software modification was initiated. | Ensures consistent revert across all machines. |
| (implicit) | Provide Vehicle Update Information invariant: this use case is supposed to change no data at all. | Information queries must have no side effects. |

## API / Interface

Not applicable (use-case view). Key API surface references:

| Use Case | Key VUCM API |
|----------|-------------|
| Transfer Vehicle Data | VehiclePackageManagement::TransferStart, TransferData, TransferExit, TransferVehiclePackage |
| Activate Campaign | VehiclePackageManagement::AllowCampaign |
| Activate Safety Relevant Campaign | VehicleStateManager::VehicleCheck, VehicleStateManager::PublishSafetyState; VehicleDriverApplicationInterface::Approve |
| Activate Non-Safety Relevant Campaign | VehicleDriverApplicationInterface::AllowCampaign, Approve |
| Cancel Campaign | VehiclePackageManagement::CancelCampaign |
| Provide Vehicle Update Information | VehiclePackageManagement::GetCampaignHistory, GetSwClusterInfo, GetSwPackages, GetVehicleUCMInfo, SwPackageInventory; VehicleDriverApplicationInterface::GetSwPackageDescription, GetVehiclePackageDescription |

## Behavior & Constraints

### Transfer Vehicle Data

- VUCM may query what is available in a remote repository/backend and compare with internal Software Cluster versions, then trigger the transfer itself.
- Flashing Adapter transfers or streams packages to non-Adaptive Platform targets (Classic Platform or 3rd-party); it acts in parallel with UCM's handling of Adaptive Platform targets.
- Transfer state is persisted to allow resumption of an interrupted transfer.

### Activate Campaign (abstract)

- This is an abstract use case; only its specialisations (Safety Relevant, Non-Safety Relevant) are triggered directly.
- UCM optionally transfers or streams Software Packages during activation if this was not done at an earlier Transfer stage.
- Flashing Adapter optionally transfers packages to non-Adaptive targets during activation.
- Cryptography may verify vehicle package authenticity, integrity, and decrypt confidential data.

### Activate Safety Relevant Campaign

- OEM-specific safe state must be ensured; this is checked by the Vehicle State Manager before allowing activation.
- The Vehicle Driver Interface may inform the driver and request action to enable continuation or start of the campaign.
- Postcondition: safety-relevant update has been completed or cancelled.

### Activate Non-Safety Relevant Campaign

- No safety-state constraints.
- Vehicle Driver Interface may optionally inform the driver.
- No additional preconditions beyond the base Activate Campaign preconditions.

### Cancel Campaign

- Reverts any UCM instance to the state for Software Package management before modification was triggered.
- Flashing Adapter is requested (via diagnostic routines) to revert to the state before software modification was triggered.
- Cryptography may verify authenticity of the cancellation request.

### Provide Vehicle Update Information

- Data obtained may have limited (even very short) validity, especially data related to an ongoing campaign.
- This use case changes no data; it is a pure information query.
- Multiple actors (OTA Client, Diagnostic Application, Vehicle Driver Interface) may trigger this use case for different purposes (backend reporting, diagnostic display, driver HMI).

## Rationale & Design Notes

The separation of Activate Campaign into Safety Relevant and Non-Safety Relevant specialisations reflects UNECE Regulation 156 requirements: safety-relevant updates require evidence that the vehicle is in an appropriate state (stopped, parked, etc.) before software is modified. Non-safety-relevant updates can proceed with fewer constraints but still require driver notification hooks.

The three triggering actors for Cancel Campaign (OTA Client, Diagnostic Application, Vehicle Driver Interface) enable cancellation from any level of the update hierarchy — backend, workshop tool, or driver HMI — ensuring flexibility in campaign abort scenarios.

## Implementation Notes for C++

Not specified in source.

## Open Points / TBDs

- The exact OEM-specific safe-state policy for Activate Safety Relevant Campaign is project-specific and not standardized by AUTOSAR.
- Vehicle Driver Interface interaction details (HMI content, approval flow) are project-specific and referenced to UNECE 156 for Vehicle Package metadata format.

## Cross-References

- **Source:** AUTOSAR_AP_EXP_SWArchitecture R25-11, §10.6.2
- **Related specs:** UNECE Regulation 156 (Software Update Management Systems); AUTOSAR VUCM specification
- **Implements:** VUCM vehicle-wide OTA update use cases
- **ARXML:** VehiclePackageManagement, VehicleDriverApplicationInterface, VehicleStateManager (aapAraComServiceInterface)
