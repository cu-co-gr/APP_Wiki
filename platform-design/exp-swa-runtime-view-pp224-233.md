---
title: "Runtime View: Raw Data Stream, Time Synchronization, and Persistency Scenarios (pp 224-233)"
slug: "exp-swa-runtime-view-pp224-233"
doc_source: "AUTOSAR_AP_EXP_SWArchitecture"
doc_version: "R25-11"
doc_type: "EXP"
page_range: "224-233"
section_ids: ["11.2.1", "11.2.2", "11.3.1"]
cluster: "PlatformDesign"
tags:
  - "RuntimeView"
  - "RawDataStream"
  - "TimeSynchronization"
  - "Persistency"
  - "IEEE1722"
  - "TCP"
  - "KeyValueStorage"
  - "FileStorage"
  - "Encryption"
  - "Redundancy"
  - "Firewall"
related:
  - "exp-swa-runtime-view"
  - "exp-swa-runtime-view-pp234-236"
depends_on: []
implements: []
arxml_refs: []
uml_artifacts:
  - figure: "11.9"
    caption: "Scenario: Receive IEEE1722 Stream"
    extraction_method: "pending_vision"
  - figure: "11.10"
    caption: "Scenario: Receive IP Stream"
    extraction_method: "pending_vision"
  - figure: "11.11"
    caption: "Scenario: Set Value Of Time Base"
    extraction_method: "pending_vision"
  - figure: "11.12"
    caption: "Scenario: Get Value of Time Base"
    extraction_method: "pending_vision"
  - figure: "11.13"
    caption: "Scenario: Receive Notification"
    extraction_method: "pending_vision"
  - figure: "11.14"
    caption: "Scenario: Read Persistent Data from File"
    extraction_method: "pending_vision"
  - figure: "11.15"
    caption: "Scenario: Read Persistent Data with Unique ID"
    extraction_method: "pending_vision"
  - figure: "11.16"
    caption: "Scenario: Store Persistent Data in File"
    extraction_method: "pending_vision"
  - figure: "11.17"
    caption: "Scenario: Store Persistent Data with Unique ID"
    extraction_method: "pending_vision"
  - figure: "11.18"
    caption: "Scenario: Get FileStorage Size"
    extraction_method: "pending_vision"
  - figure: "11.19"
    caption: "Scenario: Get KeyValueStorage Size"
    extraction_method: "pending_vision"
  - figure: "11.20"
    caption: "Scenario: Switch Firewall State"
    extraction_method: "pending_vision"
  - figure: "11.21"
    caption: "Scenario: Report Security Event"
    extraction_method: "pending_vision"
status: "extracted"
extraction_date: "2026-02-28"
confidence: "high"
notes: "Covers Receive Raw Data Stream (IEEE1722, IP), Time Synchronization scenarios (Set/Get Time Base, Receive Notification), all Persistency scenarios (Read from File, Read with Unique ID, Store in File, Store with Unique ID, Get FileStorage Size, Get KeyValueStorage Size), and Firewall scenarios (Switch Firewall State, Report Security Event)."
---

# Runtime View: Raw Data Stream, Time Synchronization, and Persistency Scenarios (pp 224-233)

## Purpose

This section provides the concrete interaction sequences for the Receive Raw Data Stream use case (IEEE1722 and IP protocols), all Time Synchronization scenarios (master set-time, slave get-time, and slave receive-notification), all Persistency scenarios (read/store from file and key-value storage, get storage sizes), and the two Firewall scenarios (Switch Firewall State, Report Security Event).

## Scope & Boundaries

Covers §11.2.1.2 (Receive Raw Data Stream: Receive IEEE1722 Stream, Receive IP Stream), §11.2.2 (Time Synchronization: Set Value Of Time Base, Get Value Of Time Base, Receive Notification), §11.3.1 (Persistency: Read from File, Read with Unique ID, Store in File, Store with Unique ID, Get FileStorage Size, Get KeyValueStorage Size), §11.4.1 (Firewall: Switch Firewall State, Report Security Event).

## Key Concepts

| Term | Definition |
|------|------------|
| IEEE1722RawDataStreamConsumer | Interface used by an Adaptive Application to receive IEEE1722 (data link layer) streams. |
| RawDataStreamServer | Interface used by a server-side Adaptive Application to accept IP stream connections and transmit data. |
| SetTime() | Time Synchronization Master operation for setting the current time base value. |
| sync() | Internal (aapInformative) message by which Time Synchronization Master distributes the updated time to Slaves. |
| GetTimeWithStatus() | Time Synchronization Slave operation returning a SynchronizedTimeBaseStatus with creation time and sync status. |
| GetCreationTime() | Operation on SynchronizedTimeBaseStatus to retrieve the time value. |
| RegisterStatusChangeNotifier() | Time Synchronization Slave operation to register an application notifier for status changes. |
| UnregisterStatusChangeNotifier() | Time Synchronization Slave operation to deregister a previously registered notifier. |
| InvokeStatusFlagNotifier() | Internal (aapInformative) operation by which the Slave calls the registered application callback. |
| OpenFileStorage() | Persistency operation returning a FileStorage object; precondition for all file-based operations. |
| OpenFileReadOnly() | Returns a ReadAccessor for reading from a file. |
| OpenFileWriteOnly() | Returns a WriteAccessor for writing to a file. |
| OpenKeyValueStorage() | Persistency operation returning a KeyValueStorage object. |
| GetValue(key) | Reads a value associated with a key from KeyValueStorage. |
| SetValue() | Writes a value associated with a key in memory (not yet persisted). |
| SyncToStorage() | Flushes in-memory key-value changes to persistent storage. |
| Initialize Cipher / ProcessBlock() | Cryptography operations for transparent encrypt/decrypt of persistent data. |
| Detect and Correct Data Errors (ref) | Redundancy sub-scenario invoked when redundancy is enabled in the Manifest. |
| Store Redundant Data (ref) | Sub-scenario for writing redundant copies during store operations. |
| SwitchFirewallState() | Firewall operation triggered by an Adaptive Application to switch the active firewall state. |
| applyRule() | OS-level (aapInformative) operation for applying a firewall rule to the TCP/IP stack. |
| packetBlocked() | OS-level (aapInformative) notification to Firewall that a packet was blocked by a rule. |
| raiseSecurityEvent() | Internal (aapInformative) Firewall operation triggering an IDS security event. |
| ReportEvent() | IDS Manager operation called by Firewall to report a Security Event. |

## Architecture

### Receive Raw Data Stream — IEEE1722 (Figure 11.9)

```
AdaptiveApplication → IEEE1722RawDataStreamConsumer::Create()
AdaptiveApplication → Connect()
loop: AdaptiveApplication → ReadData()
AdaptiveApplication → Shutdown()
```

### Receive Raw Data Stream — IP (Figure 11.10, TCP example)

```
Client: AdaptiveApplication         Server: AdaptiveApplication
RawDataStreamClient::Create()       RawDataStreamServer::Create()
Connect()                           WaitForConnection()
[TCP: SYN → SYN-ACK → ACK] [aapInformative]
ReadData()
                                    WriteData()
[aapInformative: data()]
Shutdown()
[TCP: FIN → ACK → FIN → ACK] [aapInformative]
```

### Time Synchronization — Set Value Of Time Base (Figure 11.11)

```
AdaptiveApplication (Master) → TimeSynchronization_Master::SetTime()
TimeSynchronization_Master → [aapInformative] sync() → Slave 1
TimeSynchronization_Master → [aapInformative] sync() → Slave 2
```

### Time Synchronization — Get Value Of Time Base (Figure 11.12)

```
[prior: TimeSynchronization_Master → sync() → Slave]
AdaptiveApplication → TimeSynchronization_Slave::GetTimeWithStatus()
                       → returns: SynchronizedTimeBaseStatus
AdaptiveApplication → SynchronizedTimeBaseStatus::GetCreationTime()
```

### Time Synchronization — Receive Notification (Figure 11.13)

```
AdaptiveApplication → Slave::RegisterStatusChangeNotifier()
[prior: Master → sync() → Slave]
alt [Synchronization status changed]:
  [aapInformative] Slave::handleSynchronizationStatus()
alt [Leap Jump]:
  [aapInformative] Slave::handleLeapJump()
alt [User Data Changed]:
  [aapInformative] Slave::handleUserDataChanged()
Slave → InvokeStatusFlagNotifier() → Application callback
AdaptiveApplication → Slave::UnregisterStatusChangeNotifier()
```

Three cases trigger the notifier: (1) synchronization status change, (2) leap jump detection, (3) user data associated with the time base changed.

### Persistency — Read Persistent Data from File (Figure 11.14)

```
AdaptiveApplication → Persistency::OpenFileStorage(): FileStorage
AdaptiveApplication → FileStorage::OpenFileReadOnly(): ReadAccessor
Persistency → OS::open() [aapInformative]
alt [Redundancy enabled in Manifest]:
  ref: Detect and Correct Data Errors
alt [KeySlotMapping exists and keySlotUsage = encryption]:
  ref: Initialize Cipher
loop [not reader.IsEof()]:
  AdaptiveApplication → ReadAccessor::ReadLine()
  loop: Persistency → OS::read() [aapInformative]
  alt [encryption configured]:
    Persistency → Cryptography::ProcessBlock()
```

### Persistency — Read Persistent Data with Unique ID (Figure 11.15)

```
AdaptiveApplication → Persistency::OpenKeyValueStorage(): KeyValueStorage
Persistency → OS::open() [aapInformative]
AdaptiveApplication → KeyValueStorage::GetValue(key)
Persistency → OS::read() [aapInformative]
alt [Redundancy enabled in Manifest]:
  ref: Detect and Correct Data Errors
alt [encryption configured]:
  ref: Initialize Cipher
  Persistency → Cryptography::ProcessBlock()
```

### Persistency — Store Persistent Data in File (Figure 11.16)

```
AdaptiveApplication → Persistency::OpenFileStorage(): FileStorage
AdaptiveApplication → FileStorage::OpenFileWriteOnly(): WriteAccessor
Persistency → OS::open() [aapInformative]
alt [encryption configured]:
  ref: Initialize Cipher
AdaptiveApplication → WriteAccessor::WriteText()
alt [encryption configured]:
  Persistency → Cryptography::ProcessBlock()
Persistency → OS::write() [aapInformative]
alt [Redundancy enabled in Manifest]:
  ref: Store Redundant Data
```

### Persistency — Store Persistent Data with Unique ID (Figure 11.17)

```
AdaptiveApplication → Persistency::OpenKeyValueStorage(): KeyValueStorage
AdaptiveApplication → KeyValueStorage::SetValue()     [in-memory only]
AdaptiveApplication → KeyValueStorage::SyncToStorage()
Persistency → OS::open() [aapInformative]
alt [encryption configured]:
  ref: Initialize Cipher
  Persistency → Cryptography::ProcessBlock()
Persistency → OS::write() [aapInformative]
alt [Redundancy enabled in Manifest]:
  ref: Store Redundant Data
```

Note: `SetValue()` alone does not persist; `SyncToStorage()` is required to write to storage.

### Persistency — Get FileStorage Size (Figure 11.18)

```
AdaptiveApplication → Persistency::GetCurrentFileStorageSize()
Persistency → OS::getSize() [aapInformative]
```

### Persistency — Get KeyValueStorage Size (Figure 11.19)

```
AdaptiveApplication → Persistency::GetCurrentKeyValueStorageSize()
Persistency → OS::getSize() [aapInformative]
```

### Firewall — Switch Firewall State (Figure 11.20)

```
AdaptiveApplication → Firewall::SwitchFirewallState()
loop [foreach FirewallRule]:
  Firewall → OS::applyRule() [aapInformative]
```

### Firewall — Report Security Event (Figure 11.21)

```
OS → Firewall: [aapInformative] packetBlocked()
Firewall → [aapInformative] handlePacketBlocked()
Firewall → [aapInformative] raiseSecurityEvent()
Firewall → IntrusionDetectionSystemManager::ReportEvent()
```

## Requirements

| Req ID | Requirement | Rationale |
|--------|-------------|-----------|
| (implicit) | SyncToStorage() shall be called after SetValue() to write key-value changes to persistent storage. | SetValue() alone only updates in-memory state; storage is not updated until SyncToStorage(). |
| (implicit) | OpenFileStorage() shall be called before opening any individual file. | FileStorage object is the container for per-file access. |
| (implicit) | If encryption is configured (KeySlotMapping in Manifest), Persistency shall transparently encrypt/decrypt during write/read. | Application code is not responsible for cryptographic operations on persisted data. |
| (implicit) | If redundancy is enabled (PersistencyRedundancyHandling in Manifest), Persistency shall store/check redundant data automatically. | Application code is not responsible for redundancy management. |

## Behavior & Constraints

- Encryption and redundancy in Persistency are **transparent** to the application; the application uses the same `ReadLine()`, `WriteText()`, `GetValue()`, `SetValue()` API regardless of whether encryption or redundancy is configured.
- For Time Synchronization `Receive Notification`, the notifier must be registered via `RegisterStatusChangeNotifier()` before any notification can be received; the Slave already has the current time from prior synchronization.
- For IEEE1722 streams, the application uses `Connect()` before reading/writing; for IP streams, the client uses `Connect()` and the server uses `WaitForConnection()`.
- Firewall applies rules in an implementation-specific way (e.g., OS TCP/IP stack iptables or hardware firewall); the AUTOSAR API only specifies the `SwitchFirewallState()` call and the Security Event reporting.

## Rationale & Design Notes

The Persistency pattern of `Open → Access → (implicit SyncToStorage for KVS)` cleanly separates storage object lifecycle from individual data access operations. This allows Persistency to batch multiple `SetValue()` calls into a single atomic storage write via `SyncToStorage()`, improving both performance and consistency.

The transparent encryption/decryption design (with `Initialize Cipher` and `ProcessBlock` being internal Persistency-to-Cryptography interactions) ensures that application code never handles raw encrypted bytes, reducing the risk of security implementation errors.

## Implementation Notes for C++

Not specified in source.

## Open Points / TBDs

- The `Detect and Correct Data Errors` and `Store Redundant Data` sub-scenarios are referenced but not detailed in this document.
- The `Initialize Cipher` sub-scenario (Persistency-to-Cryptography) is referenced but not detailed.

## Cross-References

- **Source:** AUTOSAR_AP_EXP_SWArchitecture R25-11, §11.2.1.2, §11.2.2, §11.3.1, §11.4.1
- **Related specs:** [8] Communication Management (E2E); [24] Raw Data Stream specification; AUTOSAR Persistency specification; AUTOSAR Firewall specification
- **Implements:** Raw Data Stream receive, Time Synchronization, Persistency, and Firewall runtime scenarios
- **ARXML:** PersistencyDeploymentToCryptoKeySlotMapping, PersistencyRedundancyHandling (see Appendix A)
