---
title: "Building Block View: Diagnostic Management Request-Handling and Security Interfaces (pp 154-163)"
slug: "exp-swa-building-block-view-pp154-163"
doc_source: "AUTOSAR_AP_EXP_SWArchitecture"
doc_version: "R25-11"
doc_type: "EXP"
page_range: "154-163"
section_ids: ["9.8.1.1.2", "9.8.1.1.3", "9.8.1.1.4"]
cluster: "PlatformDesign"
tags:
  - "DiagnosticManagement"
  - "UDS"
  - "Monitor"
  - "Event"
  - "GenericDataIdentifier"
  - "GenericUDSService"
  - "GenericRoutine"
  - "SecurityAccess"
  - "Authentication"
  - "ara::diag"
  - "PortInterface"
related:
  - "exp-swa-building-block-view-pp144-153"
  - "exp-swa-building-block-view-pp164-173"
depends_on: []
implements: []
arxml_refs: []
uml_artifacts:
  - figure: "9.107"
    caption: "Interfaces for request handling"
    extraction_method: "pending_vision"
  - figure: "9.108"
    caption: "Interfaces for generic request handling"
    extraction_method: "pending_vision"
  - figure: "9.109"
    caption: "Generated interfaces for request handling"
    extraction_method: "pending_vision"
  - figure: "9.110"
    caption: "Interfaces for security"
    extraction_method: "pending_vision"
  - figure: "9.111"
    caption: "Interfaces for Upload and Download"
    extraction_method: "pending_vision"
status: "extracted"
extraction_date: "2026-02-28"
confidence: "high"
notes: "Covers Diagnostic Management request-handling port interfaces (Condition, OperationCycle, Indicator, Monitor, Event, GenericDataIdentifier, GenericUDSService, GenericRoutine, generated DataIdentifier/DataElement/Routine) and security interfaces (SecurityAccess, ServiceValidation, Authentication, TransmitCertificate) plus Upload/Download service interfaces."
---

# Building Block View: Diagnostic Management Request-Handling and Security Interfaces (pp 154-163)

## Purpose

This section documents the Diagnostic Management port interfaces for request handling — covering condition management, operation cycles, fault indicators, event monitoring, generic UDS service handling, generated data/routine interfaces — and the security interfaces for SecurityAccess, certificate-based Authentication, and Upload/Download services.

## Scope & Boundaries

Covers §9.8.1.1.2 (request-handling interfaces: `Condition`, `OperationCycle`, `Indicator`, `Monitor`, `Event`, `GenericDataIdentifier`, `GenericUDSService`, `GenericRoutine`; generated: `DataIdentifier`, `DataElement`, `Routine`), §9.8.1.1.3 (security interfaces: `SecurityAccess`, `ServiceValidation`, `Authentication`, `TransmitCertificate`), and §9.8.1.1.4 (upload/download interfaces: `UploadService`, `DownloadService`).

## Key Concepts

| Term | Definition |
|------|------------|
| Condition | Port interface for diagnostic condition management (DiagnosticConditionInterface); controls FaultDetectionCounter conditions. |
| OperationCycle | Port interface for operation cycle management (DiagnosticOperationCycleInterface); controls DTC operation-cycle lifecycle. |
| Indicator | Port interface for warning indicator management (DiagnosticIndicatorInterface); e.g., MIL (Malfunction Indicator Lamp). |
| Monitor | Port interface for reporting qualified/unqualified test results and controlling debouncing (DiagnosticMonitorInterface). |
| Event | Port interface defining operations on diagnostic events including DTC number, debouncing status, FDC, and WIR status. |
| GenericDataIdentifier | Port interface for generic ReadDataByIdentifier and WriteDataByIdentifier request handling. |
| GenericUDSService | Port interface for handling arbitrary UDS messages generically. |
| GenericRoutine | Port interface for generic RoutineControl request handling (Start, Stop, RequestResults). |
| DataIdentifier | Generated port interface for ReadDataByIdentifier/WriteDataByIdentifier (per DiagnosticDataIdentifierInterface). |
| DataElement | Generated port interface for read requests for Data Elements (per DiagnosticDataElementInterface). |
| Routine | Generated port interface for RoutineControl requests (per DiagnosticRoutineInterface). |
| SecurityAccess | Port interface for UDS SecurityAccess (0x27) service handling; methods: GetSeed, CompareKey. |
| ServiceValidation | Port interface for service validation request handling; methods: Validate, Confirmation. |
| Authentication | Port interface for UDS Authentication (0x29) service; certificate-based bidirectional and unidirectional verification. |
| TransmitCertificate | Port interface for UDS Authentication sub-function TransmitCertificate. |
| UploadService | Port interface for UDS RequestUpload / TransferData / RequestTransferExit service sequence. |
| DownloadService | Port interface for UDS RequestDownload / TransferData / RequestTransferExit service sequence. |
| FaultDetectionCounter (FDC) | Counter used for event debouncing; ranges -128 (passed) to 127 (failed). |

## Architecture

All interfaces in this section are port interfaces (`aapPortInterface`) provided to Adaptive Applications. Diagnostic Management acts as the server-side dispatcher: it forwards incoming UDS requests to the correct handler that the Adaptive Application has registered via `Offer()`.

The pattern is:
1. Adaptive Application calls `Offer()` to register as a handler.
2. Diagnostic Management routes incoming UDS requests to the handler.
3. Adaptive Application implements callback methods (e.g., `GetSeed`, `Read`, `Start`).
4. Adaptive Application calls `StopOffer()` to deregister.

Generated interfaces (`DataIdentifier`, `DataElement`, `Routine`) are code-generated from the AUTOSAR meta-model at tool time, providing type-safe handler stubs.

## Requirements

| Req ID | Requirement | Rationale |
|--------|-------------|-----------|
| (implicit) | Monitor handlers shall call ReportMonitorAction to report qualified/unqualified test results. | Enables Diagnostic Management to update debouncing and event storage. |
| (implicit) | Authentication handlers shall implement VerifyCertificateBidirectional or VerifyCertificateUnidirectional before VerifyOwnership. | Enforces the certificate-exchange handshake sequence required by UDS 0x29. |
| (implicit) | Upload/Download handlers shall implement RequestUpload/RequestDownload before UploadData/DownloadData. | Ensures transfer session is established before data transfer begins. |

## API / Interface

### Request Handling — Condition / OperationCycle / Indicator (Port Interfaces)

| Element | Kind | Description |
|---------|------|-------------|
| Condition::GetCondition | Operation | Gets the current condition state. |
| Condition::SetCondition | Operation | Sets the current condition state. |
| OperationCycle::GetOperationCycle | Operation | Gets the current OperationCycle. |
| OperationCycle::SetOperationCycle | Operation | Sets the current OperationCycle. |
| OperationCycle::SetNotifier | Operation | Registers notifier called when OperationCycle changes. |
| Indicator::GetIndicator | Operation | Gets current Indicator state. |
| Indicator::SetNotifier | Operation | Registers notifier called when indicator is updated. |

### Generic Request Handling — Monitor / Event / GenericDataIdentifier / GenericUDSService / GenericRoutine

| Element | Kind | Description |
|---------|------|-------------|
| Monitor::Offer | Operation | Enables forwarding of request messages from Diagnostic Management. |
| Monitor::ReportMonitorAction | Operation | Reports status information relevant for error monitoring paths. |
| Monitor::StopOffer | Operation | Disables forwarding of request messages. |
| Event::GetDTCNumber | Operation | Returns DTC-ID related to this event instance. |
| Event::GetDebouncingStatus | Operation | Gets current debouncing status. |
| Event::GetEventStatus | Operation | Returns current diagnostic event status. |
| Event::GetFaultDetectionCounter | Operation | Returns current FDC value. |
| Event::GetLatchedWIRStatus | Operation | Returns current warning indicator status. |
| Event::GetTestComplete | Operation | Gets status whether event has matured to test completed (FDC = -128 or 127). |
| Event::SetEventStatusChangedNotifier | Operation | Registers notifier called when diagnostic event changes. |
| Event::SetLatchedWIRStatus | Operation | Sets the warning indicator status. |
| GenericDataIdentifier::Offer | Operation | Enables forwarding of request messages. |
| GenericDataIdentifier::Read | Operation | Called for ReadDataByIdentifier requests. |
| GenericDataIdentifier::Write | Operation | Called for WriteDataByIdentifier requests. |
| GenericDataIdentifier::StopOffer | Operation | Disables forwarding of request messages. |
| GenericUDSService::HandleMessage | Callback | Handles a UDS request message. |
| GenericUDSService::Offer | Operation | Enables forwarding of request messages. |
| GenericUDSService::StopOffer | Operation | Disables forwarding of request messages. |
| GenericRoutine::Offer | Operation | Enables forwarding of request messages. |
| GenericRoutine::RequestResults | Callback | Called for RoutineControl with sub-function RequestResults. |
| GenericRoutine::Start | Callback | Called for RoutineControl with sub-function Start. |
| GenericRoutine::Stop | Callback | Called for RoutineControl with sub-function Stop. |
| GenericRoutine::StopOffer | Operation | Disables forwarding of request messages. |

### Generated Request Handling — DataIdentifier / DataElement / Routine

| Element | Kind | Description |
|---------|------|-------------|
| DataIdentifier::Offer | Operation | Enables forwarding of request messages. |
| DataIdentifier::Read | Callback | Called for ReadDataByIdentifier requests. |
| DataIdentifier::Write | Callback | Called for WriteDataByIdentifier requests. |
| DataIdentifier::StopOffer | Operation | Disables forwarding. |
| DataElement::Offer | Operation | Enables forwarding of request messages. |
| DataElement::Read | Callback | Called for reading a DataElement. |
| DataElement::StopOffer | Operation | Disables forwarding. |
| Routine::Offer | Operation | Enables forwarding of request messages. |
| Routine::RequestResults | Callback | Called for RoutineControl RequestResults. |
| Routine::Start | Callback | Called for RoutineControl Start. |
| Routine::Stop | Callback | Called for RoutineControl Stop. |
| Routine::StopOffer | Operation | Disables forwarding. |

### Security Interfaces — SecurityAccess / ServiceValidation / Authentication / TransmitCertificate

| Element | Kind | Description |
|---------|------|-------------|
| SecurityAccess::GetSeed | Callback | Called for any SecurityAccess request message. |
| SecurityAccess::CompareKey | Callback | Called when request is finished to notify about outcome. |
| SecurityAccess::Offer / StopOffer | Operations | Enable/disable forwarding. |
| ServiceValidation::Validate | Callback | Called for any service validation request. |
| ServiceValidation::Confirmation | Callback | Called when request is finished. |
| ServiceValidation::Offer / StopOffer | Operations | Enable/disable forwarding. |
| Authentication::VerifyCertificateBidirectional | Callback | Accepts certificate and challenge from tester; creates server certificate, challenge, ephemeral public key, and ProofOfOwnership. |
| Authentication::VerifyCertificateUnidirectional | Callback | Accepts certificate from tester; creates challenge and ephemeral public key. |
| Authentication::VerifyOwnership | Callback | Accepts ProofOfOwnership from tester; verifies against server challenge. |
| Authentication::Offer / StopOffer | Operations | Enable/disable forwarding. |
| TransmitCertificate::Process | Callback | Processes a certificate sent by a diagnostic tester. |
| TransmitCertificate::Offer / StopOffer | Operations | Enable/disable forwarding. |

### Upload / Download Service Interfaces

| Element | Kind | Description |
|---------|------|-------------|
| UploadService::RequestUpload | Callback | Called for RequestUpload UDS service. |
| UploadService::UploadData | Callback | Called for TransferData following a RequestUpload. |
| UploadService::RequestUploadExit | Callback | Called for RequestTransferExit. |
| UploadService::Offer / StopOffer | Operations | Enable/disable forwarding. |
| DownloadService::RequestDownload | Callback | Called for RequestDownload UDS service. |
| DownloadService::DownloadData | Callback | Called for TransferData following a RequestDownload. |
| DownloadService::RequestDownloadExit | Callback | Called for RequestTransferExit. |
| DownloadService::Offer / StopOffer | Operations | Enable/disable forwarding. |

## Behavior & Constraints

- All request-handling interfaces follow the Offer/StopOffer pattern; Diagnostic Management only forwards requests after `Offer()` has been called.
- Generic interfaces are non-generated (hand-coded by integrator); generated interfaces (DataIdentifier, DataElement, Routine) are produced by the AUTOSAR toolchain from DiagnosticDataIdentifierInterface, DiagnosticDataElementInterface, DiagnosticRoutineInterface meta-model instances.
- `Authentication::VerifyCertificateBidirectional` / `VerifyCertificateUnidirectional` must be called before `VerifyOwnership`; calling `VerifyOwnership` out-of-sequence is invalid.
- Platform extensions (`aapPlatformExtension`) such as `SecurityAccess`, `ServiceValidation`, `Authentication`, and `TransmitCertificate` are not part of the standardized API but are defined as platform-specific extensions.

## Rationale & Design Notes

The dual-track approach (Generic vs. Generated interfaces) allows integrators to quickly prototype with generic handlers and then migrate to type-safe generated handlers once the DiagnosticDataIdentifier model is finalised. This is consistent with AUTOSAR's model-driven development principle.

The Authentication interface mirrors the UDS 0x29 state machine: first exchange certificates to establish trust, then verify proof of ownership — matching bidirectional (mutual TLS-like) or unidirectional (server-only) authentication modes.

## Implementation Notes for C++

Not specified in source.

## Open Points / TBDs

- ServiceValidation interface is a platform extension; its exact scope vs. standardized SecurityAccess is not detailed here.
- DownloadService and UploadService are also usable by Diagnostic Applications (not only Adaptive Applications).

## Cross-References

- **Source:** AUTOSAR_AP_EXP_SWArchitecture R25-11, §9.8.1.1.2, §9.8.1.1.3, §9.8.1.1.4
- **Related specs:** ISO 14229-1 (UDS), ISO 14229-5 (UDS on IP)
- **Implements:** Diagnostic Management request-handling and security service contracts
- **ARXML:** DiagnosticMonitorInterface, DiagnosticEventInterface, DiagnosticSecurityLevelInterface, DiagnosticAuthenticationInterface
