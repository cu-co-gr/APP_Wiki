---
title: "Use-Case View: Communication, Time Sync, Automotive API Gateway, and Persistency Read/Store Use Cases (pp 188-197)"
slug: "exp-swa-use-case-view-pp188-197"
doc_source: "AUTOSAR_AP_EXP_SWArchitecture"
doc_version: "R25-11"
doc_type: "EXP"
page_range: "188-197"
section_ids: ["10.2", "10.2.1", "10.2.2", "10.2.3", "10.2.4", "10.3", "10.3.1"]
cluster: "PlatformDesign"
tags:
  - "RawDataStream"
  - "CommunicationManagement"
  - "TimeSynchronization"
  - "AutomotiveAPIGateway"
  - "Persistency"
  - "E2E"
  - "IEEE1722"
  - "SOME/IP"
  - "KeyValueStorage"
  - "FileStorage"
related:
  - "exp-swa-use-case-view"
  - "exp-swa-use-case-view-pp198-207"
depends_on: []
implements: []
arxml_refs: []
uml_artifacts:
  - figure: "10.3"
    caption: "Use cases for Raw Data Stream"
    extraction_method: "pending_vision"
  - figure: "10.4"
    caption: "Use cases for Communication Management"
    extraction_method: "pending_vision"
  - figure: "10.5"
    caption: "Use cases for Time Synchronization Master"
    extraction_method: "pending_vision"
  - figure: "10.6"
    caption: "Use cases for Time Synchronization Slave"
    extraction_method: "pending_vision"
  - figure: "10.7"
    caption: "Use cases for Automotive API Gateway"
    extraction_method: "pending_vision"
  - figure: "10.8"
    caption: "Use Cases for Reading Persistent Data"
    extraction_method: "pending_vision"
  - figure: "10.9"
    caption: "Use Cases for Storing Persistent Data"
    extraction_method: "pending_vision"
  - figure: "10.10"
    caption: "Use Cases for Monitoring"
    extraction_method: "pending_vision"
status: "extracted"
extraction_date: "2026-02-28"
confidence: "high"
notes: "Covers Communication category (Raw Data Stream send/receive via IEEE1722 and IP; Communication Management service-oriented and E2E-protected communication; Time Synchronization master/slave use cases; Automotive API Gateway Access Data use case) and Storage category (Persistency read/store/monitoring use cases including Decrypt/Encrypt, Add Redundancy, Detect & Correct Data Errors)."
---

# Use-Case View: Communication, Time Sync, Automotive API Gateway, and Persistency Read/Store Use Cases (pp 188-197)

## Purpose

This section covers the Communication category use cases (Raw Data Stream, Communication Management, Time Synchronization, Automotive API Gateway) and the Storage category use cases (Persistency: read, store, and monitor persistent data).

## Scope & Boundaries

Covers §10.2.1 (Raw Data Stream: Send/Receive Raw Data Stream via IEEE1722 and IP), §10.2.2 (Communication Management: Perform Service-Oriented Communication, Perform E2E-Protected Service-Oriented Communication), §10.2.3 (Time Synchronization: Set/Get Value Of Time Base, Provide Measurement Data, Receive Notification), §10.2.4 (Automotive API Gateway: Access Data), §10.3.1 (Persistency: Read Persistent Data from File, Read with Unique ID, Decrypt Persistent Data, Detect and Correct Data Errors, Store Persistent Data in File, Store with Unique ID, Encrypt Persistent Data, Add Redundancy, Get Storage Size).

## Key Concepts

| Term | Definition |
|------|------------|
| Send Raw Data Stream | Use case for transmitting raw data via IEEE1722 (data link layer) or IP-based protocol (network layer). |
| Receive Raw Data Stream | Use case for receiving raw data via IEEE1722 or IP-based protocol. |
| Perform Service-Oriented Communication | Use case for sending data (method invocation, event, or field value) over a communication channel. |
| Perform E2E-Protected Service-Oriented Communication | Extends service-oriented communication with E2E protection (serialization, CRC/counter checks). |
| Set Value Of Time Base | Use case for a Time Synchronization Master application setting a time base value. |
| Provide Measurement Data | Use case for a master application providing detailed timing measurement data. |
| Get Value Of Time Base | Use case for a Time Synchronization Slave application reading the current time base value. |
| Receive Notification | Use case for a slave application receiving notifications on synchronization status changes, leap jumps, or user data changes. |
| Access Data | Automotive API Gateway use case for reading, writing, or subscribing to in-vehicle data from Onboard or Offboard clients. |
| Read Persistent Data from File | Persistency use case for reading data from a FileStorage. |
| Read Persistent Data with Unique ID | Persistency use case for reading data associated with a key from a KeyValueStorage. |
| Decrypt Persistent Data | Supporting use case for decrypting persistent data using Cryptography; extends read use cases when encryption is configured. |
| Detect and Correct Data Errors | Supporting use case for detecting and correcting data errors using CRC/hash and redundant copies; extends read use cases when redundancy is configured. |
| Store Persistent Data in File | Persistency use case for writing data to a FileStorage. |
| Store Persistent Data with Unique ID | Persistency use case for writing data associated with a key to a KeyValueStorage. |
| Encrypt Persistent Data | Supporting use case for encrypting persistent data; extends store use cases when encryption is configured. |
| Add Redundancy | Supporting use case for storing data together with CRCs/hash values and additional copies; extends store use cases when redundancy is configured. |
| Get Storage Size | Monitoring use case for determining the current storage space occupied by persistent data (FileStorage or KeyValueStorage). |

## Architecture

Use-case relationships for Persistency:

```
Read Persistent Data (base)
├── Read Persistent Data from File
│   ├── extends: Detect and Correct Data Errors (if redundancy configured)
│   └── extends: Decrypt Persistent Data (if encryption configured)
└── Read Persistent Data with Unique ID
    ├── extends: Detect and Correct Data Errors
    └── extends: Decrypt Persistent Data

Store Persistent Data (base)
├── Store Persistent Data in File
│   ├── extends: Encrypt Persistent Data (if encryption configured)
│   └── extends: Add Redundancy (if redundancy configured)
└── Store Persistent Data with Unique ID
    ├── extends: Encrypt Persistent Data
    └── extends: Add Redundancy
```

Actors:
- **Adaptive Application** — triggers all communication, time sync, and persistency use cases.
- **Operating System** — participates in Raw Data Stream (low-level protocol handling), Persistency (underlying storage access).
- **Classic Application** — participates in Automotive API Gateway Access Data (provides data from Classic Platform).
- **Offboard Client / Onboard Client** — trigger Automotive API Gateway Access Data.
- **Cryptography** (Functional Cluster) — participates in Decrypt/Encrypt Persistent Data use cases.

## Requirements

| Req ID | Requirement | Rationale |
|--------|-------------|-----------|
| (implicit) | For Send/Receive Raw Data Stream via TCP, a connection between client and server shall be established as a precondition. | TCP is connection-oriented; data transfer requires an established session. |
| (implicit) | For Read Persistent Data from File, the requested file shall exist as a precondition. | Prevents undefined behaviour on missing storage. |
| (implicit) | For Read Persistent Data with Unique ID, the requested unique ID (key) shall exist as a precondition. | Prevents undefined lookup. |
| (implicit) | Decrypt Persistent Data precondition: encryption/decryption shall be configured in the Manifest. | Ensures key slot mapping is available before decryption is attempted. |
| (implicit) | Add Redundancy precondition: redundancy shall be configured in the Manifest. | Ensures redundancy policy is defined before storage. |
| (implicit) | Detect and Correct Data Errors postcondition: valid data is returned or an error is returned. | Clear contract for error handling during redundant read. |

## API / Interface

Not applicable (use-case view describes behaviour, not APIs). Relevant interfaces referenced:

| Use Case | Key API Surface |
|----------|----------------|
| Send Raw Data Stream (IEEE1722) | IEEE1722RawDataStreamProducer: Create, Connect, WriteData, Shutdown |
| Send Raw Data Stream (IP) | RawDataStreamClient/Server: Create, Connect/WaitForConnection, WriteData/ReadData, Shutdown |
| Receive Raw Data Stream (IEEE1722) | IEEE1722RawDataStreamConsumer: Create, Connect, ReadData, Shutdown |
| E2E-Protected Communication | ara::com with E2E profile; result includes E2E check status alongside data |
| Get Value Of Time Base | SynchronizedTimeBaseConsumer::GetTimeWithStatus() |
| Receive Notification | SynchronizedTimeBaseConsumer::RegisterStatusChangeNotifier, UnregisterStatusChangeNotifier |
| Read from File | Persistency::OpenFileStorage, OpenFileReadOnly, ReadLine |
| Read with Unique ID | Persistency::OpenKeyValueStorage, GetValue |
| Store in File | Persistency::OpenFileStorage, OpenFileWriteOnly, WriteText |
| Store with Unique ID | Persistency::OpenKeyValueStorage, SetValue, SyncToStorage |
| Get Storage Size | Persistency::GetCurrentFileStorageSize / GetCurrentKeyValueStorageSize |

## Behavior & Constraints

### Raw Data Stream

- Raw Data Stream supports both IP-based protocols (network layer) and IEEE1722 (data link layer); from a use-case perspective the protocols are not differentiated.
- For IP streams using TCP, the underlying TCP handshake (SYN/SYN-ACK/ACK) is handled internally; the application uses Connect()/WaitForConnection() only.
- Client and Server can both send and receive via the same stream for bidirectional protocols (e.g., TCP).

### Communication Management

- E2E-protected communication postcondition: E2E evaluation result is available together with received data. The application is responsible for handling E2E check failures.
- Scenarios for E2E reference [8] (Communication Management specification) §7.4.1.1–7.4.1.3 for Events, Methods, and Fields respectively.

### Time Synchronization

- Set Value Of Time Base: Adaptive Application provides a value to Time Synchronization Master via SetTime(); Master then distributes the updated value to all connected Slaves.
- Get Value Of Time Base: Slave already knows current time from prior sync; GetTimeWithStatus() returns a SynchronizedTimeBaseStatus object with creation time and sync status.
- Receive Notification: Three cases trigger the notifier callback: synchronization status changed, leap jump detected, user data associated with time base changed.

### Automotive API Gateway

- Access Data covers Adaptive Application data (AccessData inside Adaptive Application scenario) and Classic Application data (AccessData inside Classic Application scenario).
- Offboard and Onboard clients both trigger this use case using the same gateway access functions.

### Persistency

- Detect and Correct Data Errors: reads data with CRC/hash validation; if corrupted and cannot be restored from redundant copy, an error is returned.
- `SyncToStorage()` must be called after `SetValue()` to flush in-memory changes to persistent storage; `SetValue()` alone does not write to storage.

## Rationale & Design Notes

The separation of Read Persistent Data from its supporting use cases (Decrypt, Detect & Correct) via extend relationships cleanly models the optional nature of encryption and redundancy: these features activate only when configured in the Manifest, keeping the base use case simple.

The Automotive API Gateway use case demonstrates a uniform access pattern: both onboard and offboard clients use the same `AccessData` use case, with specialisations for Adaptive vs. Classic backends. This aligns with the AUTOSAR philosophy of hiding platform heterogeneity from external consumers.

## Implementation Notes for C++

Not specified in source.

## Open Points / TBDs

- Provide Measurement Data (Time Synchronization Master) scenario is "not detailed in this document due to its simplicity."
- Concrete interaction sequences for all use cases are provided in Chapter 11 (Runtime View).

## Cross-References

- **Source:** AUTOSAR_AP_EXP_SWArchitecture R25-11, §10.2.1–§10.2.4, §10.3.1
- **Related specs:** [8] COM Management specification (E2E §7.4.1); [24] Raw Data Stream specification; [23] Automotive API Gateway specification; PersistencyDeploymentToCryptoKeySlotMapping, PersistencyRedundancyHandling (ARXML meta-model)
- **Implements:** Communication and persistency use cases
- **ARXML:** PersistencyDeploymentElementToCryptoKeySlotMapping, PersistencyRedundancyHandling (see Appendix A)
