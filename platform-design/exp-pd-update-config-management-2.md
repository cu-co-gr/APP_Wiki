---
title: "Update and Configuration Management (V-UCM Campaign Coordination)"
slug: "exp-pd-update-config-management-2"
doc_source: "AUTOSAR_AP_EXP_PlatformDesign"
doc_version: "R25-11"
doc_type: "EXP"
page_range: "72-77"
section_ids: ["13.5", "13.6", "13.7", "13.8", "13.9"]
cluster: "PlatformDesign"
tags: ["UCM", "V-UCM", "OTA", "CampaignState", "OTA-Client", "Vehicle-State-Manager", "Flashing-Adapter", "D-PDU-API", "ISO-22900", "authentication", "IAM", "State-Management", "FunctionGroup", "PrepareUpdate", "VerifyUpdate", "PrepareRollback", "ara::com"]
related: ["exp-pd-update-config-management", "exp-pd-state-management", "exp-pd-identity-access-management"]
depends_on: ["exp-pd-update-config-management", "exp-pd-state-management"]
implements: []
arxml_refs: ["SoftwareCluster", "VehiclePackageManifest"]
uml_artifacts: [{"figure": "Figure 13.9", "description": "V-UCM state machine (CampaignState)", "extraction_method": "pending_vision"}, {"figure": "Figure 13.10", "description": "State Management during an update process sequence diagram", "extraction_method": "pending_vision"}]
status: "extracted"
extraction_date: "2026-02-28"
confidence: "high"
notes: "Continuation of §13; covers V-UCM campaign coordination, interacting applications, security, and SM interaction during update."
---

# Update and Configuration Management (V-UCM Campaign Coordination)

## Purpose
This article covers the vehicle-level coordination aspects of UCM, specifically: how V-UCM manages update campaigns across multiple ECUs (§13.5), the Adaptive Applications that interact with V-UCM (§13.5.1), software information reporting (§13.6), package authentication and consistency (§13.7), update process security via IAM (§13.8), and how State Management is correctly engaged throughout the update process (§13.9).

## Scope & Boundaries
Continuation of [[exp-pd-update-config-management]]. Covers §13.5–13.9 only. For UCM package formats, the processing/activation state machine, and data transfer protocol, see [[exp-pd-update-config-management]].

## Key Concepts
| Term | Definition |
|------|------------|
| **V-UCM** | Vehicle UCM — coordinates update campaigns across multiple UCMs in a vehicle; acts as UCM Client |
| **CampaignState** | V-UCM state machine field tracking the overall update campaign status |
| **TransferState** | V-UCM state machine field tracking the per-package transfer status |
| **OTA Client** | AA that communicates with the OEM backend; triggers V-UCM campaigns |
| **Vehicle Driver** | Human actor; may need to consent to download/activate updates for safety reasons |
| **Vehicle State Manager** | AA collecting states from all vehicle ECUs/Machines; evaluates safety conditions for update |
| **Flashing Adapter** | AA exposing UCM Subordinate interface to V-UCM; handles OEM-specific sequences for flashing Classic ECUs via diagnostic (D-PDU API per ISO 22900) |
| **D-PDU API** | Diagnostic Protocol Data Unit API (ISO 22900) — used by Flashing Adapter to communicate with Classic ECUs |
| **SafetyConditions** | Field in Vehicle Package specifying safety requirements that must be met for update to proceed |
| **PublishSafetyState** | V-UCM method called by Vehicle State Manager when computed vehicle state changes |
| **UpdateRequest** | SM service interface used by UCM to request/manage an update session |
| **PrepareUpdate** | SM method called by UCM for each affected FunctionGroup before activation |
| **VerifyUpdate** | SM method called by UCM to verify FunctionGroups are running correctly after restart |
| **PrepareRollback** | SM method called by UCM during rollback for each affected FunctionGroup/SWCL |

## Architecture
Figure 13.9 (pending vision extraction) shows the full V-UCM CampaignState state machine. V-UCM continuously discovers UCM service instances in the vehicle using ara::com service discovery. It coordinates campaign-level state transitions (IDLE → SYNCING → VEHICLEPACKAGE_TRANSFERRING → SOFTWAREPACKAGE_TRANSFERRING → PROCESSING → ACTIVATING → VEHICLE_CHECKING → UPDATING → campaign success/failure) that span multiple underlying UCM state machines.

Figure 13.10 (pending vision extraction) shows the sequence of State Management interactions during an update process: from `RequestUpdateSession` through `PrepareUpdate`, machine reset, `VerifyUpdate`, and finally `StopUpdateSession` or rollback.

## Requirements
| Req ID | Requirement | Rationale |
|--------|-------------|-----------|
| — | V-UCM must use ara::com service discovery to find UCMs in the vehicle | Dynamic vehicle architectures; UCM instances may vary across vehicle configurations |
| — | V-UCM state machine must handle vehicle-specific aspects (package transfer, software sync, vehicle integrity check) | V-UCM orchestrates across the whole vehicle; these steps have no equivalent in per-machine UCM |
| — | Authentication of packages must be performed before any processing | Maximum security; prevents processing of tampered packages |
| — | UCM/V-UCM access must be controlled by IAM, not by UCM itself | Separation of concerns; IAM is the centralised access control mechanism |
| — | UCM must interact with SM via UpdateRequest to coordinate update sessions | Ensures no conflicting state changes occur during the critical activation phase |

## API / Interface
| Element | Kind | Description |
|---------|------|-------------|
| V-UCM `PackageManagement` | Service interface | V-UCM exposes same-style interface as UCM; accessed by OTA Client, Vehicle Driver, Vehicle State Manager |
| `SwPackageInventory()` | Method | Returns information about software present in the vehicle (V-UCM aggregated view) |
| `GetSwClusterInfo()` | Method | Returns version information per SWCL |
| `PublishSafetyState(state)` | Method | Vehicle State Manager calls this when computed vehicle state changes |
| `Approve()` | Method | OTA Client or Vehicle Driver approves a pending campaign step |
| `CancelCampaign()` | Method | Cancels the current update campaign |
| SM `UpdateRequest` | Service interface | UCM requests update session at SM |
| SM `PrepareUpdate(FunctionGroups)` | Method | UCM calls per affected FunctionGroup before activation |
| SM `VerifyUpdate(FunctionGroups)` | Method | UCM calls to verify FunctionGroups are running after restart |
| SM `PrepareRollback(FunctionGroups)` | Method | UCM calls per affected FunctionGroup during rollback |
| SM `ResetMachine()` | Method | UCM requests machine reset via SM if needed |
| SM `StopUpdateSession()` | Method | UCM closes the update session at SM after Finish or successful rollback |

## Behavior & Constraints

### V-UCM Campaign Coordination (§13.5)
The V-UCM state machine (Figure 13.9) is **not** a direct superset of the UCM state machine; it includes vehicle-specific states:
- **SYNCING**: Computes which software needs updating by comparing vehicle inventory with backend
- **VEHICLEPACKAGE_TRANSFERRING**: Receives Vehicle Package from OTA Client
- **SOFTWAREPACKAGE_TRANSFERRING**: Distributes Software Packages to individual UCMs via ara::com
- **PROCESSING**: Orchestrates UCMs to process their respective packages
- **ACTIVATING**: Orchestrates activation across all UCMs
- **VEHICLE_CHECKING**: Performs a vehicle-level sanity check post-activation
- **UPDATING**: Campaign finalization
- Campaign states include `ApprovalRequired` flags that can require explicit `Approve()` calls from the OTA Client or Vehicle Driver before proceeding

### Interacting Adaptive Applications (§13.5.1)

**OTA Client (§13.5.1.1)**
- Manages the communication channel between backend and V-UCM (protocol is not standardised)
- May include a scheduler for regular database synchronisation between backend and vehicle
- If a V-UCM fails, OTA Client should include logic to switch to another V-UCM present in the vehicle

**Vehicle Driver (§13.5.1.2)**
- During an update, the driver may need to:
  - **Consent** to download (data cost implications) or activate (safety measures acknowledgment)
  - **Place the vehicle in a specific state** (e.g., stop and shut down engine for a critical update)

**Vehicle State Manager (§13.5.1.3)**
- Collects states from all vehicle ECUs/Machines
- Computes a **vehicle state** based on the `SafetyConditions` field in the Vehicle Package
- If the computed vehicle state changes, must call `V-UCM.PublishSafetyState()`
- If safety conditions are not met, V-UCM can postpone, pause, or cancel the update

**Flashing Adapter (§13.5.1.4)**
- Exposes the same interface as a UCM Subordinate to V-UCM
- Handles OEM-specific sequences for flashing Classic ECUs via diagnostic
- Uses **D-PDU API** (ISO 22900) to communicate with Classic ECUs
- Enables V-UCM to orchestrate updates across AP and CP ECUs in the same campaign

### Software Information Reporting (§13.6)
- UCM exposes service interfaces to retrieve software information:
  - Names/versions of **transferred packages** (not yet committed)
  - Names/versions of **processed but not committed** software
  - Names/versions of **last committed** software
  - Current processing state of each Software Package
- V-UCM aggregates this information at vehicle level across all UCMs
- V-UCM provides a **history** of actions (activation time, results) accessible via diagnostic tester or backend for fleet update statistics and troubleshooting

### Package Authentication and Consistency (§13.7)
- UCM and V-UCM authenticate packages using an **authentication tag** covering the whole package
- The platform must provide checksum algorithms and/or cryptographic signature mechanisms; if not available, UCM/V-UCM returns an error
- Packages should be created by the same vendor's tooling as the targeted UCM/V-UCM to ensure algorithm compatibility
- Authentication (which also checks consistency via hashes) can be performed at `TransferData`, `TransferExit`, and `ProcessSwPackages` calls
- Authentication **must** be performed before any package is processed

### Security of the Update Process (§13.8)
- UCM and V-UCM provide services over ara::com
- There is **no authentication step in the UCM/V-UCM protocol itself**
- Access control is delegated entirely to [[exp-pd-identity-access-management|IAM]]; IAM ensures that only legitimate clients can access UCM/V-UCM services via ara::com

### State Management During Update (§13.9)
The complete update session lifecycle with SM:
1. UCM calls `SM.UpdateRequest()` → SM grants or rejects (based on current state and safety)
2. UCM calls `SM.PrepareUpdate(FunctionGroups)` for each affected SWCL FunctionGroup → SM executes FG-specific preparation; sets state to `Off` → applications receive SIGTERM, call `ara::core::Deinitialize()`, close storages, exit
3. UCM requests machine reset (if needed) or FunctionGroup restart via SM
4. After restart/reboot: Symlinks or A/B switch, manifest reparse
5. UCM calls `SM.VerifyUpdate(FunctionGroups)` → SM verifies FGs running; Persistency updates data; applications reopen storages
6. On success: `Activate()` called; UCM transitions to `ACTIVATED`; `Finish()` closes update session
7. On failure: `Rollback()` called; `PrepareRollback()` per FG; restart reactivates old version; `kRolledBack`

**Virtualised/hierarchical environments:** If multiple Machines run on the same ECU, one SM instance must act as a **supervising State Management** to coordinate update sessions across all Machines, preventing unnecessary shutdowns during activation.

## Rationale & Design Notes
V-UCM's separation from UCM reflects the physical reality of vehicle architectures: update campaigns span many ECUs with different capabilities, schedules, and safety requirements. V-UCM must handle orchestration concerns (which ECU updates first, how to handle partial failures, when to involve the driver) that are inherently vehicle-wide, while individual UCMs focus on their machine's specific update mechanics.

The decision to use IAM for access control rather than embedding it in UCM/V-UCM follows the general AP security architecture: centralised, consistent policy enforcement is better than ad-hoc per-FC access control.

The Flashing Adapter pattern is a pragmatic bridge: V-UCM can treat CP ECU flashing as just another UCM Subordinate interface, hiding the low-level complexity (D-PDU API, UDS sequences, DoIP transport) behind a standardised abstraction. This allows a single V-UCM campaign to update a mixed AP/CP fleet.

## Implementation Notes for C++
Not specified in source.

## Open Points / TBDs
Not specified in source.

## Cross-References
- **Source:** AUTOSAR_AP_EXP_PlatformDesign R25-11, §13.5–13.9
- **Related specs:**
  - AUTOSAR_AP_SWS_UCM — normative UCM/V-UCM specification
  - AUTOSAR_AP_SWS_StateManagement [9] — UpdateRequest, PrepareUpdate, VerifyUpdate interfaces
  - ISO 22900 (D-PDU API) — used by Flashing Adapter
  - AUTOSAR_AP_EXP_IdentityAndAccessManagement [10] — IAM for UCM access control
- **Implements:** N/A
- **ARXML:** SoftwareCluster, VehiclePackageManifest
