---
title: "Building Block View: VUCM, Registry, and Diagnostic Management Common Interfaces (pp 144-153)"
slug: "exp-swa-building-block-view-pp144-153"
doc_source: "AUTOSAR_AP_EXP_SWArchitecture"
doc_version: "R25-11"
doc_type: "EXP"
page_range: "144-153"
section_ids: ["9.7.2", "9.7.3", "9.8", "9.8.1"]
cluster: "PlatformDesign"
tags:
  - "VehicleUpdateAndConfigurationManagement"
  - "VUCM"
  - "Registry"
  - "ManifestAccessor"
  - "DiagnosticManagement"
  - "Conversation"
  - "DTCInformation"
  - "ara::com"
  - "OTA"
  - "SoftwareCluster"
related:
  - "exp-swa-building-block-view-pp134-143"
  - "exp-swa-building-block-view-pp154-163"
depends_on: []
implements: []
arxml_refs: []
uml_artifacts:
  - figure: "9.96"
    caption: "Interfaces of Vehicle Update and Configuration Management"
    extraction_method: "pending_vision"
  - figure: "9.97"
    caption: "Interfaces required by VUCM (part 1)"
    extraction_method: "pending_vision"
  - figure: "9.98"
    caption: "Interfaces required by VUCM (part 2)"
    extraction_method: "pending_vision"
  - figure: "9.99"
    caption: "Interfaces required by VUCM (part 3)"
    extraction_method: "pending_vision"
  - figure: "9.100"
    caption: "Interfaces of Registry"
    extraction_method: "pending_vision"
  - figure: "9.101"
    caption: "Users of the Registry interfaces"
    extraction_method: "pending_vision"
  - figure: "9.102"
    caption: "Interfaces required by Registry"
    extraction_method: "pending_vision"
  - figure: "9.103"
    caption: "Functional Clusters in category Diagnostics"
    extraction_method: "pending_vision"
  - figure: "9.104"
    caption: "Common interfaces of Diagnostic Management (1 of 3)"
    extraction_method: "pending_vision"
status: "extracted"
extraction_date: "2026-02-28"
confidence: "high"
notes: "Covers VUCM three service interfaces (VehiclePackageManagement, VehicleDriverApplicationInterface, VehicleStateManager), Registry ManifestAccessor, and the opening of Diagnostic Management with Conversation and DTCInformation interfaces."
---

# Building Block View: VUCM, Registry, and Diagnostic Management Common Interfaces (pp 144-153)

## Purpose

This section details the Vehicle Update and Configuration Management (VUCM) service interfaces that orchestrate vehicle-wide OTA updates, the Registry component that provides Manifest-based configuration access to all Functional Clusters, and the opening of the Diagnostics category with Diagnostic Management's common interfaces.

## Scope & Boundaries

Covers §9.7.2 VUCM defined interfaces (`VehiclePackageManagement`, `VehicleDriverApplicationInterface`, `VehicleStateManager`), VUCM required interfaces, §9.7.3 Registry (`ManifestAccessor`) defined/provided/required interfaces, §9.8 Diagnostics category overview, and §9.8.1 Diagnostic Management common interfaces (`Conversation`, `DTCInformation`, `CancellationHandler`, `MetaInfo`, and extended data record interface).

## Key Concepts

| Term | Definition |
|------|------------|
| Vehicle Update and Configuration Management (VUCM) | Daemon-based Functional Cluster responsible for updating software across an entire vehicle including OTA updates. Short name: vucm. |
| VehiclePackageManagement | ara::com service interface for managing Vehicle Package and Software Package transfers to VUCM. |
| VehicleDriverApplicationInterface | ara::com service interface enabling driver interaction (approval, campaign status) during updates. |
| VehicleStateManager | ara::com service interface allowing a Vehicle State Manager application to publish vehicle safety state to VUCM. |
| Campaign | A coordinated vehicle-wide software update operation managed by VUCM. |
| Vehicle Package | A composite update artifact containing Software Packages destined for multiple machines in a vehicle. |
| Registry | Internal non-standardised platform component providing ManifestAccessor to all Functional Clusters. Not intended for direct use by Adaptive Applications. |
| ManifestAccessor | Internal native interface providing access to information stored in Manifests; used by all daemon-based Functional Clusters. |
| Diagnostic Management | Daemon-based Functional Cluster handling diagnostic events, storing them persistently, and providing access to external diagnostic clients via UDS/DoIP. Short name: diag. |
| Conversation | Native interface providing functionality to handle diagnostic conversations (sessions, security levels). |
| DTCInformation | Port interface providing operations on DTC information per configured Diagnostic Memory destination. |
| CancellationHandler | Native interface holding shared state for cancellation of diagnostic service execution. |
| MetaInfo | Native interface providing meta-information (e.g., from transport protocol layer) to an application. |

## Architecture

VUCM provides three service interfaces consumed by external actors (OTA Client, Diagnostic Application, Vehicle Driver Interface, Vehicle State Manager). VUCM provides no interfaces to other Functional Clusters.

VUCM requires:
- [[UCM]] `PackageManagement` — controls individual UCM instances on local/remote machines or Flashing Adapters.
- [[Persistency]] `FileStorage`, `KeyValueStorage` — stores vehicle package data and internal state.
- [[TimeSynchronization]] `SynchronizedTimeBaseConsumer` — timestamps.
- [[LogAndTrace]] `Logger` — standardized logging.
- [[ExecutionManagement]] `ExecutionClient` — execution-state reporting.
- [[Cryptography]] `CryptoStack` — integrity/authenticity verification.

Registry provides `ManifestAccessor` to all daemon-based Functional Clusters (Communication Management, Network Management, Time Synchronization, UCM, Cryptography, Diagnostic Management, Execution Management, PlatformHealthManagement, Persistency, VUCM, LogAndTrace, RawDataStream). Registry itself requires Non-volatile Storage from the OS.

Diagnostic Management requires:
- [[Persistency]] `FileStorage`, `KeyValueStorage` — DTC storage and session properties.
- [[LogAndTrace]] `Logger` — standardized logging.
- [[ExecutionManagement]] `ExecutionClient` — daemon execution-state.
- [[Cryptography]] `CryptoStack` — secure diagnostics key access.
- [[IntrusionDetectionSystemManager]] `EventReporter` — security event reporting.

## Requirements

| Req ID | Requirement | Rationale |
|--------|-------------|-----------|
| (implicit) | VUCM shall use ManifestAccessor to read its configuration from Manifests. | Centralised configuration. |
| (implicit) | VUCM shall use SynchronizedTimeBaseConsumer to get latest timestamps. | Traceability of campaign history. |
| (implicit) | Registry shall be an internal component not exposed to Adaptive Applications. | Registry is not a standardized public Functional Cluster API. |
| (implicit) | Diagnostic Management shall store DTC events and associated data persistently using Persistency::FileStorage. | Freeze frames and snapshot records must survive power cycles. |
| (implicit) | Diagnostic Management shall use Logger to log standardized messages. | Uniform log format. |

## API / Interface

### VUCM — VehiclePackageManagement (ara::com Service Interface)

| Element | Kind | Description |
|---------|------|-------------|
| AllowCampaign | Method | Allows a new campaign to start. |
| CancelCampaign | Method | Aborts an ongoing campaign processing of a Vehicle Package. |
| DeleteTransfer | Method | Deletes a transferred Software or Vehicle Package. |
| GetCampaignHistory | Method | Retrieves all actions performed by VUCM. |
| GetSwClusterInfo | Method | Gets list of Software Clusters in state kPresent. |
| GetSwPackages | Method | Gets Software Packages that are part of current campaign. |
| GetVehicleUCMInfo | Method | Gets VUCM version and list of UCM identifiers and versions. |
| SwPackageInventory | Method | Performs an inventory of all Software Packages. |
| TransferData | Method | Block-wise transfer of a Software or Vehicle Package. |
| TransferExit | Method | Finishes transfer of a Software or Vehicle Package. |
| TransferStart | Method | Starts transfer of a Software Package to VUCM. |
| TransferVehiclePackage | Method | Starts transfer of a Vehicle Package to VUCM. |
| RequestedPackage | Field | Software Package to be transferred to VUCM. |
| TransferState | Field | Current status of a campaign from OTA Client perspective. |
| VehicleConditionCollection | Field | Set of safety conditions with their corresponding states. |

### VUCM — VehicleDriverApplicationInterface (ara::com Service Interface)

| Element | Kind | Description |
|---------|------|-------------|
| AllowCampaign | Method | Allows a new campaign to start. |
| Approve | Method | Informs VUCM of driver notification resolution. |
| CancelCampaign | Method | Aborts an ongoing campaign. |
| GetCampaignHistory | Method | Retrieves all actions performed by VUCM. |
| GetSwClusterInfo | Method | Gets general information of Software Clusters present. |
| GetSwPackageDescription | Method | Gets general information of Software Packages in current campaign. |
| GetVehiclePackageDescription | Method | Gets Vehicle Package metadata relevant for driver communication per UNECE 156. |
| ReportUnsupportedSafetyConditions | Method | Informs VUCM of all unsupported safety conditions. |
| ApprovalRequired | Field | Flag indicating whether driver approval is required at current state. |
| CampaignState | Field | Status of the current campaign. |
| VehicleConditionCollection | Field | Set of safety conditions with their corresponding states. |

### VUCM — VehicleStateManager (ara::com Service Interface)

| Element | Kind | Description |
|---------|------|-------------|
| PublishSafetyState | Method | Called when safety state is changed. |
| VehicleCheck | Method | Informs VUCM of vehicle check resolution. |
| CampaignState | Field | Status of the current campaign. |
| VehicleConditionCollection | Field | Set of safety conditions with computed states. |

### Registry — ManifestAccessor (Internal Native Interface)

| Element | Kind | Description |
|---------|------|-------------|
| ManifestAccessor | Native interface (Internal) | Provides read access to information modelled in Manifests. Not detailed in this document. Used by all daemon-based Functional Clusters. |

### Diagnostic Management — Conversation (Native Interface)

| Element | Kind | Description |
|---------|------|-------------|
| GetActivityStatus | Operation | Returns status of an active conversation. |
| GetAllConversations | Operation | Gets all possible conversations. |
| GetConversation | Operation | Gets one conversation based on given meta-information. |
| GetConversationIdentifier | Operation | Gets current identification properties of the active conversation. |
| GetCurrentActiveConversations | Operation | Gets all currently active conversations. |
| GetDiagnosticSecurityLevel | Operation | Returns current active diagnostic Security Level. |
| GetDiagnosticSecurityLevelShortName | Operation | Converts a diagnostic Security Level to ShortName. |
| GetDiagnosticSession | Operation | Returns current active diagnostic session. |
| GetDiagnosticSessionShortName | Operation | Converts a diagnostic session to ShortName. |
| ResetToDefaultSession | Operation | Resets the current session to the default session. |
| SetActivityNotifier | Operation | Registers notifier called when activity status changes. |
| SetDiagnosticSessionNotifier | Operation | Registers notifier called when session changes. |
| SetSecurityLevelNotifier | Operation | Registers notifier called when Security Level changes. |

### Diagnostic Management — DTCInformation (Port Interface)

| Element | Kind | Description |
|---------|------|-------------|
| Clear | Operation | Clears a DTC or group of DTCs. |
| EnableControlDtc | Operation | Restores ControlDTCStatus setting to enabled. |
| GetControlDTCStatus | Operation | Returns current status of ControlDTCStatus. |
| GetCurrentStatus | Operation | Retrieves current UDS DTC status byte for a given DTC identifier. |
| GetEventMemoryOverflow | Operation | Returns current event memory overflow status. |
| GetNumberOfStoredEntries | Operation | Returns number of currently stored fault memory entries. |
| SetControlDtcStatusNotifier | Operation | Registers notifier called when control DTC setting changes. |
| SetDTCStatusChangedNotifier | Operation | Registers notifier called when a UDS DTC status changes. |
| SetEventMemoryOverflowNotifier | Operation | Registers notifier called when event memory overflow status changes. |
| SetNumberOfStoredEntriesNotifier | Operation | Registers notifier called when number of stored entries changes. |
| SetSnapshotRecordUpdatedNotifier | Operation | Registers notifier called when a Snapshot Record is updated. |

## Behavior & Constraints

- VUCM differentiates between UCM instances by matching results of `GetId` with IDs in the Vehicle Package.
- VUCM does not provide any interfaces to other Functional Clusters; it only consumes interfaces.
- Registry is daemon-independent (Daemon-based: No) and is not a standardized Functional Cluster for Adaptive Applications.
- Diagnostic Management handles ISO 14229-5 (UDS on IP) and ISO 13400-2 (DoIP) for external diagnostic client access.
- DTC events are stored persistently per configured rendition policies.

## Rationale & Design Notes

VUCM's three service interfaces cleanly separate concerns: `VehiclePackageManagement` for data transfer and campaign control, `VehicleDriverApplicationInterface` for human-in-the-loop approval, and `VehicleStateManager` for safety-state integration. UNECE Regulation 156 compliance is referenced for the `GetVehiclePackageDescription` operation.

The Registry pattern avoids hard-coding manifest access in each Functional Cluster; a single internal `ManifestAccessor` interface is injected into all daemon-based Functional Clusters, simplifying manifest format evolution.

## Implementation Notes for C++

Not specified in source.

## Open Points / TBDs

- ManifestAccessor is "not detailed in this document."
- Diagnostic Management extended data record interface name is generated from the meta-model (`{<extented-data-record-element-interface-name>}`).

## Cross-References

- **Source:** AUTOSAR_AP_EXP_SWArchitecture R25-11, §9.7.2, §9.7.3, §9.8, §9.8.1
- **Related specs:** ISO 14229-5 (UDS on IP), ISO 13400-2 (DoIP), UNECE Regulation 156
- **Implements:** VUCM, Registry, Diagnostic Management service contracts
- **ARXML:** VehiclePackageManagement, VehicleDriverApplicationInterface, VehicleStateManager (aapAraComServiceInterface)
