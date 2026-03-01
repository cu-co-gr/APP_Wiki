---
title: "Building Block View: Diagnostic Management Multiple-Condition/Monitor, ECU Reset, File Transfer, UDS Transport, DoIP, and SOVD Interfaces (pp 164-173)"
slug: "exp-swa-building-block-view-pp164-173"
doc_source: "AUTOSAR_AP_EXP_SWArchitecture"
doc_version: "R25-11"
doc_type: "EXP"
page_range: "164-173"
section_ids: ["9.8.1.1.5", "9.8.1.1.6", "9.8.1.1.7", "9.8.1.1.8", "9.8.1.1.9", "9.8.1.1.10"]
cluster: "PlatformDesign"
tags:
  - "DiagnosticManagement"
  - "UDS"
  - "DoIP"
  - "SOVD"
  - "MultipleMonitor"
  - "EcuReset"
  - "FileTransfer"
  - "UdsTransportProtocol"
  - "ara::diag"
  - "ISO14229"
  - "ISO13400"
related:
  - "exp-swa-building-block-view-pp154-163"
  - "exp-swa-building-block-view-pp174-177"
depends_on: []
implements: []
arxml_refs: []
uml_artifacts:
  - figure: "9.112"
    caption: "Interfaces for Managing Multiple Conditions, Events, and Monitors"
    extraction_method: "pending_vision"
  - figure: "9.113"
    caption: "Interfaces for ECU Reset"
    extraction_method: "pending_vision"
  - figure: "9.114"
    caption: "Interfaces for File Transfer"
    extraction_method: "pending_vision"
  - figure: "9.115"
    caption: "Interfaces for the UDS Transportlayer API (1 of 2)"
    extraction_method: "pending_vision"
  - figure: "9.116"
    caption: "Interfaces for the UDS Transportlayer API (2 of 2)"
    extraction_method: "pending_vision"
  - figure: "9.117"
    caption: "Interfaces for the DoIP API (1 of 2)"
    extraction_method: "pending_vision"
  - figure: "9.118"
    caption: "Interfaces for the DoIP API (2 of 2)"
    extraction_method: "pending_vision"
  - figure: "9.119"
    caption: "Interfaces for SOVD operations"
    extraction_method: "pending_vision"
  - figure: "9.120"
    caption: "Interfaces for SOVD data"
    extraction_method: "pending_vision"
  - figure: "9.121"
    caption: "Interfaces for SOVD array data"
    extraction_method: "pending_vision"
status: "extracted"
extraction_date: "2026-02-28"
confidence: "high"
notes: "Covers MultipleCondition/Event/Monitor, EcuResetRequest, FileTransferService, UdsTransportProtocol Handler/Mgr/PeriodicHandler/Message, DoIP API (GroupIdentification, EntityIdentification, ActivationLine, PowerMode, TriggerVehicleAnnouncement), and SOVD interfaces (GenericDiagnosticSovdOperation, SovdOperationExecution, GenericDiagnosticSovdContent, DiagnosticSovdAbstractContentData, array/record views and iterators)."
---

# Building Block View: Diagnostic Management Multiple-Condition/Monitor, ECU Reset, File Transfer, UDS Transport, DoIP, and SOVD Interfaces (pp 164-173)

## Purpose

This section documents the remaining Diagnostic Management defined interfaces: the Multiple-Condition/Event/Monitor pattern for multi-event handlers, ECU Reset, Diagnostic File Transfer, the UDS Transport Layer extension API (for pluggable transport protocol implementations), the DoIP extension API, and the SOVD (Service-Oriented Vehicle Diagnostics) data and operations interfaces.

## Scope & Boundaries

Covers §9.8.1.1.5 (`MultipleCondition`, `MultipleEvent`, `MultipleMonitor`), §9.8.1.1.6 (`EcuResetRequest` — platform extension), §9.8.1.1.7 (`FileTransferService` — platform extension), §9.8.1.1.8 (`UdsTransportProtocolHandler`, `UdsTransportProtocolMgr`, `UdsMessage`, `UdsTransportProtocolPeriodicHandler` — platform extension), §9.8.1.1.9 (`DoIPGroupIdentification`, `DoIPEntityIdentification`, `DoIPActivationLine`, `DoIPPowerMode`, `DoIPTriggerVehicleAnnouncement` — platform extension), §9.8.1.1.10 (`GenericDiagnosticSovdOperation`, `SovdOperationExecution`, `GenericDiagnosticSovdContent`, `DiagnosticSovdAbstractContentData`, `DiagnosticSovdAbstractContentDataWithKey`, array/record views and iterators).

## Key Concepts

| Term | Definition |
|------|------------|
| MultipleCondition | Port interface allowing a single handler to manage multiple diagnostic conditions identified by handle. |
| MultipleEvent | Port interface allowing a single handler to manage multiple diagnostic events identified by handle. |
| MultipleMonitor | Port interface allowing a single handler to manage multiple diagnostic monitors with counter-based debouncing. |
| EcuResetRequest | Platform-extension port interface for UDS EcuReset (0x11) sub-function handling. |
| FileTransferService | Platform-extension port interface for UDS RequestFileTransfer (0x38) service handling (ReadFile, WriteFile, ResumeFile, ReadDir, DeleteFile). |
| UdsTransportProtocolHandler | Platform-extension native interface for implementing pluggable UDS transport protocol handlers. |
| UdsTransportProtocolMgr | Platform-extension native interface for Diagnostic Management's core to receive messages and notifications from transport handlers. |
| UdsMessage | Platform-extension native interface representing a single UDS message exchanged between transport handler and core. |
| UdsTransportProtocolPeriodicHandler | Platform-extension native interface for periodic UDS transmission. |
| DoIP | Diagnostics over IP (ISO 13400-2); network-layer protocol for transporting UDS messages. |
| DoIPGroupIdentification | Platform-extension port interface providing GID (Group Identification) state for DoIP. |
| DoIPEntityIdentification | Platform-extension port interface providing EID (Entity Identification) for DoIP. |
| DoIPActivationLine | Platform-extension port interface controlling DoIP activation line state. |
| DoIPPowerMode | Platform-extension port interface controlling power mode via DoIP. |
| DoIPTriggerVehicleAnnouncement | Platform-extension port interface for triggering DoIP vehicle announcements. |
| SOVD | Service-Oriented Vehicle Diagnostics; diagnostic access via REST/HTTP based on ASAM SOVD standard. |
| GenericDiagnosticSovdOperation | Port interface for SOVD operation execution (Start Execution). |
| SovdOperationExecution | Native interface for querying status or terminating an ongoing SOVD operation. |
| GenericDiagnosticSovdContent | Port interface for SOVD data read/write. |
| DiagnosticSovdAbstractContentData | Native interface providing a rich structured data model (array, record, primitive types) for SOVD content. |

## Architecture

The UDS Transport Layer extension API enables pluggable transport implementations: a transport plugin implements `UdsTransportProtocolHandler` and interacts with the Diagnostic Management core via `UdsTransportProtocolMgr`. This decouples Diagnostic Management from specific transport protocols (DoIP, CAN, Ethernet raw).

The DoIP interfaces are provided by Adaptive Application extensions and consumed by Diagnostic Management's DoIP transport layer implementation. `DoIPTriggerVehicleAnnouncement` is provided (not consumed) by Diagnostic Management — external code queries it.

SOVD content interfaces (`DiagnosticSovdAbstractContentData`) implement a recursive data structure: arrays of `DiagnosticSovdAbstractContentData`, records of `DiagnosticSovdAbstractContentDataWithKey` (key-value pairs), and primitives (bool, double, signed int, unsigned int, string).

## Requirements

| Req ID | Requirement | Rationale |
|--------|-------------|-----------|
| (implicit) | ConfigureMonitor shall be called exactly once per monitor before any ReportMonitorAction calls. | Ensures monitor is properly initialized before use. |
| (implicit) | UdsTransportProtocolHandler::Initialize shall be called before Start. | Prevents use of uninitialized transport handler resources. |
| (implicit) | DoIPActivationLine::Offer shall be called before Diagnostic Management attempts to read activation line state. | Guarantees activation line provider is ready. |

## API / Interface

### Multiple Condition / Event / Monitor

| Element | Kind | Description |
|---------|------|-------------|
| MultipleCondition::GetCondition | Operation | Gets condition state of the requested condition. |
| MultipleCondition::SetCondition | Operation | Sets condition state of the requested condition. |
| MultipleEvent::GetDTCNumber | Operation | Returns DTC-ID related to the requested event. |
| MultipleEvent::GetDebouncingStatus | Operation | Gets current debouncing status of the requested event. |
| MultipleEvent::GetEventStatus | Operation | Returns current status of the requested event. |
| MultipleEvent::GetFaultDetectionCounter | Operation | Returns current FDC value of the selected event. |
| MultipleEvent::SetEventStatusChangedNotifier | Operation | Registers notifier for diagnostic event changes (overwrites previous). |
| MultipleMonitor::ConfigureMonitor | Operation | Configures a monitor with counter-based debouncing. Shall be called exactly once per monitor. |
| MultipleMonitor::Offer | Operation | Enables forwarding of request messages from Diagnostic Management to this handler. |
| MultipleMonitor::ReportMonitorAction | Operation | Reports status information for error monitoring paths. Calls with invalid monitor handle are ignored. |
| MultipleMonitor::StopOffer | Operation | Disables forwarding of request messages. |

### ECU Reset (Platform Extension)

| Element | Kind | Description |
|---------|------|-------------|
| EcuResetRequest::EnableRapidShutdown | Callback | Handles sub-function Enable/Disable Rapid Shutdown. |
| EcuResetRequest::ExecuteReset | Callback | Instructs the process to execute the requested reset. |
| EcuResetRequest::RequestReset | Callback | Called for any EcuReset sub-function except Enable/Disable Rapid Shutdown. |
| EcuResetRequest::Offer / StopOffer | Operations | Enable/disable forwarding from Diagnostic Management. |

### File Transfer Service (Platform Extension)

| Element | Kind | Description |
|---------|------|-------------|
| FileTransferService::DeleteFile | Callback | Called for RequestFileTransfer with ModeOfOperation DeleteFile. |
| FileTransferService::RequestReadDirectory | Callback | Called for RequestFileTransfer with ModeOfOperation ReadDir. |
| FileTransferService::RequestReadFile | Callback | Called for RequestFileTransfer with ModeOfOperation ReadFile. |
| FileTransferService::RequestResumeWriteFile | Callback | Called for RequestFileTransfer with ModeOfOperation ResumeFile. |
| FileTransferService::RequestWriteFile | Callback | Called for RequestFileTransfer with ModeOfOperation WriteFile. |
| FileTransferService::Offer / StopOffer | Operations | Enable/disable forwarding from Diagnostic Management. |

### UDS Transport Layer Extension API (Platform Extension)

| Element | Kind | Description |
|---------|------|-------------|
| UdsTransportProtocolHandler::GetHandlerID | Operation | Returns the handler ID given at construction. |
| UdsTransportProtocolHandler::GetPeriodicHandler | Operation | Returns the corresponding periodic transport handler. |
| UdsTransportProtocolHandler::Initialize | Operation | Initializes the handler. |
| UdsTransportProtocolHandler::NotifyReestablishment | Operation | Notifies Diagnostic Management core that a channel has been re-established. |
| UdsTransportProtocolHandler::Start | Operation | Starts processing the UDS transport protocol. |
| UdsTransportProtocolHandler::Stop | Operation | Indicates this instance should terminate. |
| UdsTransportProtocolHandler::Transmit | Operation | Transmits a UDS message via the underlying transport channel. |
| UdsTransportProtocolMgr::ChannelReestablished | Callback | Notified when a channel is reestablished. |
| UdsTransportProtocolMgr::HandleMessage | Callback | Hands over a valid received UDS message to the session layer. |
| UdsTransportProtocolMgr::HandlerStopped | Callback | Notified when handler has stopped. |
| UdsTransportProtocolMgr::IndicateMessage | Callback | Indicates a message start. |
| UdsTransportProtocolMgr::NotifyMessageFailure | Callback | Indicates that an indicated message will not lead to a HandleMessage call. |
| UdsTransportProtocolMgr::PeriodicTransmitConfirmation | Callback | Confirmation of sent periodic messages and count. |
| UdsTransportProtocolMgr::TransmitConfirmation | Callback | Notification about the outcome of a transmit request. |
| UdsMessage::AddMetaInfo | Operation | Called by transport plugin to add channel-specific meta-info. |
| UdsMessage::GetPayload | Operation | Gets the UDS message data starting with the SID. |
| UdsMessage::GetSa | Operation | Gets the source address of the UDS message. |
| UdsMessage::GetTa | Operation | Gets the target address of the UDS message. |
| UdsMessage::GetTaType | Operation | Gets the target address type (physical/functional). |
| UdsTransportProtocolPeriodicHandler::GetMaxPayloadLength | Operation | Reports maximum payload length for a single periodic transmission. |
| UdsTransportProtocolPeriodicHandler::GetNumberOfPeriodicMessages | Operation | Reports number of periodic messages supported. |
| UdsTransportProtocolPeriodicHandler::PeriodicTransmit | Operation | Sends all messages in the list in the given order. |

### DoIP Extension API (Platform Extension)

| Element | Kind | Description |
|---------|------|-------------|
| DoIPGroupIdentification::GetGidStatus | Callback | Gets current GID state for the DoIP protocol. |
| DoIPGroupIdentification::Offer / StopOffer | Operations | Enable/disable forwarding. |
| DoIPEntityIdentification::GetEntityId | Callback | Gets the EID for the DoIP protocol. |
| DoIPEntityIdentification::Offer / StopOffer | Operations | Enable/disable forwarding. |
| DoIPActivationLine::GetActivationLineState | Callback | Gets current activation line state. |
| DoIPActivationLine::GetNetworkInterfaceId | Callback | Gets the network interface ID this instance is responsible for. |
| DoIPActivationLine::UpdateActivationLineState | Callback | Updates current activation line state. |
| DoIPActivationLine::Offer / StopOffer | Operations | Enable/disable activation line state provision. |
| DoIPPowerMode::GetDoIPPowerMode | Callback | Gets current PowerMode for DoIP protocol. |
| DoIPPowerMode::Offer / StopOffer | Operations | Enable/disable forwarding. |
| DoIPTriggerVehicleAnnouncement::GetDoIPTriggerVehicleAnnouncement | Operation | Gets the DoIPTriggerVehicleAnnouncement interface. |
| DoIPTriggerVehicleAnnouncement::TriggerVehicleAnnouncement | Operation | Sends vehicle announcements on the given network interface ID. |

### SOVD Interfaces

| Element | Kind | Description |
|---------|------|-------------|
| GenericDiagnosticSovdOperation::StartExecution | Callback | Called for "Start execution of an operation" for the specified SOVD Operation. |
| GenericDiagnosticSovdOperation::Offer / StopOffer | Operations | Enable/disable forwarding. |
| SovdOperationExecution::GetStatus | Operation | Called for "Get status execution of an operation" for the current execution. |
| SovdOperationExecution::Terminate | Operation | Called for "Terminate execution of an operation" for the current execution. |
| GenericDiagnosticSovdContent::Read | Callback | Called for "Read Single Data Value request" for the specified SOVD Content. |
| GenericDiagnosticSovdContent::Write | Callback | Called for "Write a Data Value" request for the specified SOVD Content. |
| GenericDiagnosticSovdContent::Offer / StopOffer | Operations | Enable/disable forwarding. |
| DiagnosticSovdAbstractContentDataWithKey::GetContent | Operation | Gets the associated content. |
| DiagnosticSovdAbstractContentDataWithKey::GetName | Operation | Gets the name of the key. |
| DiagnosticSovdAbstractContentDataWithKey::SetContent | Operation | Sets the associated content. |
| DiagnosticSovdAbstractContentDataWithKey::SetName | Operation | Sets the name of the key. |
| DiagnosticSovdAbstractContentData | Interface | Rich data model: Create primitives (bool, double, int, uint, string), arrays, records; Get/Set typed values; iteration support via Begin/End/CBegin/CEnd; operator[]; HasError/SetError for error state. |

## Behavior & Constraints

- UDS Transport Layer extension interfaces are tagged `aapPlatformExtension`, not `aapAPI`; they are for platform vendors implementing transport plugins, not for application developers.
- `DoIPTriggerVehicleAnnouncement` is an `aapProvidedPort` on Diagnostic Management — external code calls into Diagnostic Management to trigger announcements, reversing the usual pattern.
- SOVD data model (`DiagnosticSovdAbstractContentData`) is recursive: array elements and record fields are themselves `DiagnosticSovdAbstractContentData` instances.

## Rationale & Design Notes

The pluggable UDS transport architecture (`UdsTransportProtocolHandler`/`Mgr`) allows platform vendors to add novel transport protocols (e.g., CAN-TP, FlexRay TP) without modifying the core Diagnostic Management implementation. This is essential for supporting both legacy networks and next-generation Ethernet-only architectures from a single Diagnostic Management binary.

SOVD support bridges the gap between classic UDS-based off-board diagnostics and REST-based service-oriented vehicle diagnostics (ASAM SOVD), enabling Adaptive Applications to expose diagnostic data and operations via HTTP/HTTPS to cloud backends.

## Implementation Notes for C++

Not specified in source.

## Open Points / TBDs

- `DiagnosticSovdAbstractContentData` has a very large operation surface (50+ methods); generated wrappers are expected to simplify usage.
- Array/record view and iterator types (`DiagnosticSovdArrayContentElementDataConstIterator`, `DiagnosticSovdArrayContentElementDataView`, etc.) are continued in pp 174-177.

## Cross-References

- **Source:** AUTOSAR_AP_EXP_SWArchitecture R25-11, §9.8.1.1.5–§9.8.1.1.10
- **Related specs:** ISO 13400-2 (DoIP), ISO 14229-1 (UDS), ASAM SOVD
- **Implements:** Diagnostic Management extension APIs
- **ARXML:** DiagnosticMultipleMonitorInterface, DiagnosticEcuResetInterface, DiagnosticRequestFileTransferInterface, DiagnosticDoIPActivationLineInterface
