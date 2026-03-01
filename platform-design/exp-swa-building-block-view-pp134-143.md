---
title: "Building Block View: Safe Hardware Acceleration Common Interfaces and UCM (pp 134-143)"
slug: "exp-swa-building-block-view-pp134-143"
doc_source: "AUTOSAR_AP_EXP_SWArchitecture"
doc_version: "R25-11"
doc_type: "EXP"
page_range: "134-143"
section_ids: ["9.6.2", "9.7", "9.7.1"]
cluster: "PlatformDesign"
tags:
  - "SafeHardwareAcceleration"
  - "UpdateAndConfigurationManagement"
  - "UCM"
  - "PackageManagement"
  - "D-PDU API"
  - "ara::com"
  - "SoftwarePackage"
  - "Accessor"
  - "Buffer"
  - "Range"
related:
  - "exp-swa-building-block-view-pp144-153"
depends_on: []
implements: []
arxml_refs: []
uml_artifacts:
  - figure: "9.87"
    caption: "Common interfaces of Safe Hardware Acceleration (1)"
    extraction_method: "pending_vision"
  - figure: "9.88"
    caption: "Common interfaces of Safe Hardware Acceleration (2)"
    extraction_method: "pending_vision"
  - figure: "9.89"
    caption: "Functional Clusters in category Configuration"
    extraction_method: "pending_vision"
  - figure: "9.90"
    caption: "General Interfaces of Update and Configuration Management"
    extraction_method: "pending_vision"
  - figure: "9.91"
    caption: "D-PDU-API Interfaces"
    extraction_method: "pending_vision"
  - figure: "9.92"
    caption: "Users of the UCM interfaces"
    extraction_method: "pending_vision"
  - figure: "9.93"
    caption: "Interfaces required by UCM (part 1)"
    extraction_method: "pending_vision"
  - figure: "9.94"
    caption: "Interfaces required by UCM (part 2)"
    extraction_method: "pending_vision"
status: "extracted"
extraction_date: "2026-02-28"
confidence: "high"
notes: "Covers SHA common interfaces (Accessor, Buffer, Range, ErrorHandler, Id, PropertyList) and opens Configuration category with UCM PackageManagement service interface and D-PDU API."
---

# Building Block View: Safe Hardware Acceleration Common Interfaces and UCM (pp 134-143)

## Purpose

This section completes the Safe Hardware Acceleration (SHA) common-interface catalogue and introduces the Configuration category of Functional Clusters, focusing on Update and Configuration Management (UCM) and its primary service interface `PackageManagement`.

## Scope & Boundaries

Covers §9.6.2 SHA common native interfaces (`Accessor`, `Buffer`, `Range`, `ErrorHandler`, `Id`, `PropertyList`), SHA provided/required interface tables (both empty), and §9.7/§9.7.1 UCM defined interfaces (`PackageManagement` ara::com service interface, D-PDU API native interface), UCM provided interfaces (to VUCM), and UCM required interfaces from Persistency, TimeSynchronization, LogAndTrace, ExecutionManagement, StateManagement, Cryptography, and PlatformHealthManagement.

## Key Concepts

| Term | Definition |
|------|------------|
| Safe Hardware Acceleration (SHA) | Functional Cluster enabling hardware-accelerated computation on CPU, GPU, or custom accelerators with safety guarantees. |
| Accessor | Native interface managing read/write access to memory allocated in a Buffer; operations: Create, Get, Set, operator[]. |
| Buffer | Native interface managing memory allocation for host or hardware-accelerator operations; operation: Create. |
| Range | Native interface defining 1D/2D/3D size of a Buffer; operations: Create, GetDimension0/1/2. |
| ErrorHandler | Native interface providing asynchronous error handling for hardware-accelerated operations; operations: Create, HandleError. |
| Id | Native interface representing a generic identifier; operations: Create, Get, Set. |
| PropertyList | Native interface representing a list of named properties. |
| Update and Configuration Management (UCM) | Daemon-based Functional Cluster responsible for updating, installing, and removing software on an Adaptive Platform machine in a safe and secure way. Short name: ucm. |
| PackageManagement | Access-controlled ara::com service interface provided by UCM for Software Package lifecycle management. |
| D-PDU API | Native interface representing ISO 22900-2 Diagnostic Protocol Data Unit API; used by Flashing Adapters. |
| Software Package | Digitally signed installable unit managed by UCM. |
| ManifestAccessor | Internal interface used by UCM to read its configuration from Manifests. |

## Architecture

SHA provides no interfaces to other Functional Clusters (Table 9.27) and requires no interfaces from other Functional Clusters (Table 9.28). All SHA interaction is directly with Adaptive Applications via native interfaces.

UCM `PackageManagement` is provided to:
- [[Vehicle Update and Configuration Management]] — consumes `PackageManagement` to orchestrate multi-machine updates.

UCM requires interfaces from:
- [[Persistency]] `FileStorage` — stores received software package files.
- [[Persistency]] `KeyValueStorage` — stores UCM internal state.
- [[TimeSynchronization]] `SynchronizedTimeBaseConsumer` — timestamp retrieval.
- [[LogAndTrace]] `Logger` — standardized logging.
- [[ExecutionManagement]] `ExecutionClient` — daemon execution-state reporting.
- [[StateManagement]] `UpdateRequest` — coordination during update (PrepareUpdate, PrepareRollback, VerifyUpdate, ResetMachine, etc.).
- [[Cryptography]] `CryptoStack` — integrity and authenticity verification of Software Packages.
- [[PlatformHealthManagement]] `SupervisedEntity` — supervision of UCM daemon processes.

## Requirements

| Req ID | Requirement | Rationale |
|--------|-------------|-----------|
| (implicit) | UCM shall use ManifestAccessor to read its configuration from Manifests. | Centralised manifest-based configuration. |
| (implicit) | UCM shall use Logger to log standardized messages. | Uniform log format across the platform. |
| (implicit) | UCM daemon processes shall report execution state via ExecutionClient. | Execution Management health tracking. |
| (implicit) | UCM shall use SynchronizedTimeBaseConsumer to obtain latest timestamps. | Traceability of update action history. |
| (implicit) | UCM may use CryptoStack to verify Software Package integrity and authenticity. | Security of the update chain. |

## API / Interface

### SHA Common Native Interfaces

| Element | Kind | Description |
|---------|------|-------------|
| Accessor::Create | Operation | Creates an Accessor. |
| Accessor::Get | Operation | Gets element at specified index. |
| Accessor::Set | Operation | Sets element at specified index. |
| Accessor::operator[] | Operation | Gets element at specified index (operator overload). |
| Buffer::Create | Operation | Creates a Buffer for host or accelerator memory. |
| Range::Create | Operation | Creates a Range for 1, 2, or 3 dimensions. |
| Range::GetDimension0 | Operation | Returns value of first dimension. |
| Range::GetDimension1 | Operation | Returns value of second dimension. |
| Range::GetDimension2 | Operation | Returns value of third dimension. |
| ErrorHandler::Create | Operation | Creates an ErrorHandler. |
| ErrorHandler::HandleError | Operation | Handles the provided error code asynchronously. |
| Id::Create | Operation | Creates an Id. |
| Id::Get | Operation | Gets current id dimension. |
| Id::Set | Operation | Sets current id dimension. |
| PropertyList | Interface | A list of named properties (no operations detailed). |

### UCM — PackageManagement (ara::com Service Interface, Access-Controlled)

| Element | Kind | Description |
|---------|------|-------------|
| Activate | Method | Activates the processed software components. |
| Cancel | Method | Aborts an ongoing Software Package processing. |
| DeleteTransfer | Method | Deletes a transferred Software Package. |
| Finish | Method | Finishes processing and cleans up source data. |
| GetHistory | Method | Retrieves all actions performed by UCM. |
| GetId | Method | Gets the UCM instance identifier. |
| GetProgress | Method | Gets progress in the PackageManagement state machine. |
| GetSwClusterChangeInfo | Method | Lists pending changes (add/update/remove) to Software Clusters. |
| GetSwClusterInfo | Method | Lists Software Clusters in state kPresent. |
| GetSwClusterManifestInfo | Method | Gets general Manifest info of present Software Clusters. |
| GetSwPackages | Method | Gets Software Packages available in UCM. |
| ProcessSwPackage | Method | Processes a previously transferred Software Package. |
| RegisterSoftwarePackage | Method | Registers a package already in the filesystem or to be downloaded. |
| RevertProcessedSwPackages | Method | Reverts changes made by ProcessSwPackage calls. |
| Rollback | Method | Rolls back system to state before packages were processed. |
| TransferData | Method | Block-wise transfer of a Software Package to UCM. |
| TransferExit | Method | Finishes the transfer of a Software Package. |
| TransferStart | Method | Starts the transfer of a Software Package. |
| CurrentStatus | Field | Current status of UCM (access-controlled service field). |

### UCM — D-PDU API (Native Interface, Public API)

| Element | Kind | Description |
|---------|------|-------------|
| D-PDU API | Native interface | ISO 22900-2 Diagnostic Protocol Data Unit API for Flashing Adapters. Not detailed in this document. |

## Behavior & Constraints

- SHA provides no inter-cluster interfaces; all interaction is directly with Adaptive Applications via native interfaces.
- UCM is daemon-based. The `PackageManagement` service interface is access-controlled (`aapAccessControlled`), requiring callers to hold appropriate access rights.
- Software Package transfer uses a three-step protocol: `TransferStart` → `TransferData` (repeated blocks) → `TransferExit`.
- `ProcessSwPackage` shall not be called concurrently with `Activate` or `Rollback`.
- `Rollback` reverts all data from `ProcessSwPackage` calls; it is only valid before `Activate` has been committed.

## Rationale & Design Notes

SHA's data-management interfaces (`Accessor`, `Buffer`, `Range`) are designed to be dimension-agnostic (1D/2D/3D), supporting vector and matrix workloads typical of ADAS sensor-fusion applications. `ErrorHandler` provides asynchronous notification appropriate for non-blocking accelerator execution.

UCM's use of an ara::com service interface for `PackageManagement` (rather than a native interface) enables Vehicle UCM to control individual UCM instances across remote machines via the vehicle network, which is fundamental to the OTA update architecture.

## Implementation Notes for C++

Not specified in source.

## Open Points / TBDs

- D-PDU API details are not specified in this document; refer to ISO 22900-2.
- PlatformHealthManagement `SupervisedEntity` usage by UCM is stated as "should" (not "shall"), leaving supervision optional per integrator.

## Cross-References

- **Source:** AUTOSAR_AP_EXP_SWArchitecture R25-11, §9.6.2, §9.7, §9.7.1
- **Related specs:** ISO 22900-2 (D-PDU API); AUTOSAR UCM specification
- **Implements:** UCM PackageManagement service contract
- **ARXML:** PackageManagement (aapAraComServiceInterface)
