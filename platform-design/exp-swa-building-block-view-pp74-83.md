---
title: "Building Block View — Network Management, Time Synchronization, Automotive API Gateway, Persistency"
slug: "exp-swa-building-block-view-pp74-83"
doc_source: "AUTOSAR_AP_EXP_SWArchitecture"
doc_version: "R25-11"
doc_type: "EXP"
page_range: "74-83"
section_ids: ["9"]
cluster: "PlatformDesign"
tags: ["Network-Management", "Time-Synchronization", "Automotive-API-Gateway", "Persistency", "NetworkHandle", "SynchronizedTimeBase", "PTP", "IEEE1588", "VISS", "VSS", "KeyValueStorage", "FileStorage", "gPTP"]
related: ["exp-swa-building-block-view-pp64-73", "exp-swa-building-block-view-pp84-93"]
depends_on: []
implements: []
arxml_refs: []
uml_artifacts:
  - figure: "Figure 9.34 Interfaces for NetworkHandle"
    extraction_method: "pending_vision"
  - figure: "Figure 9.35 Users of Network Management interfaces"
    extraction_method: "pending_vision"
  - figure: "Figure 9.36 Interfaces required by Network Management"
    extraction_method: "pending_vision"
  - figure: "Figure 9.37 Interfaces for time base providers"
    extraction_method: "pending_vision"
  - figure: "Figure 9.38 Interfaces for time base consumers"
    extraction_method: "pending_vision"
  - figure: "Figure 9.39 Interfaces for freshness value management (Time Sync FVM)"
    extraction_method: "pending_vision"
  - figure: "Figure 9.40 Users of Time Synchronization interfaces"
    extraction_method: "pending_vision"
  - figure: "Figure 9.41 Interfaces required by Time Synchronization"
    extraction_method: "pending_vision"
  - figure: "Figure 9.42 Interfaces required by Automotive API Gateway"
    extraction_method: "pending_vision"
  - figure: "Figure 9.43 Functional Clusters in category Storage"
    extraction_method: "pending_vision"
  - figure: "Figure 9.44 Interfaces for file storage"
    extraction_method: "pending_vision"
  - figure: "Figure 9.45 Interfaces for file access"
    extraction_method: "pending_vision"
status: "extracted"
extraction_date: "2026-02-28"
confidence: "high"
notes: ""
---

# Building Block View — Network Management, Time Synchronization, Automotive API Gateway, Persistency

## Purpose
This chunk covers four Functional Clusters: Network Management (logical network state management), Time Synchronization (synchronized time base provider and consumer APIs), Automotive API Gateway (VISS-based vehicle signal access), and the start of Persistency (Storage category) with its file storage and file accessor interfaces.

## Scope & Boundaries
**Covers:** §9.3.3 Network Management (full), §9.3.4 Time Synchronization (full including FVM and provider/consumer validation callbacks), §9.3.5 Automotive API Gateway (full), §9.4 Storage category introduction, §9.4.1 Persistency — file storage interfaces (§9.4.1.1.1 and §9.4.1.1 file accessor interfaces).

**Does NOT cover:** Persistency key-value storage, general/update interfaces, Remote Persistency — those begin in [[exp-swa-building-block-view-pp84-93]].

## Key Concepts
| Term | Definition |
|------|------------|
| **NetworkHandle** | An abstraction representing a logical network (PNC/VLAN/Physical Network); Network Management provides state information for it. |
| **SynchronizedTimeBase** | A time base that is synchronized across multiple nodes via a time synchronization protocol (e.g., gPTP/IEEE 802.1AS). |
| **SynchronizedTimeBaseProvider** | Interface for an application acting as a time master — sets and updates the synchronized time. |
| **SynchronizedTimeBaseConsumer** | Interface for an application acting as a time slave — reads the current synchronized time and its status. |
| **SynchronizedTimeBaseStatus** | A snapshot of the clock state including status flags, configuration, and actual time values. |
| **gPTP** | Generalized Precision Time Protocol (IEEE 802.1AS); the likely underlying protocol for Time Synchronization. |
| **Automotive API Gateway** | AP Functional Cluster providing access to in-vehicle data using VISS and Vehicle Signal Specification (VSS). |
| **VISS** | Vehicle Information Service Specification — a W3C-derived API for accessing vehicle signal data. |
| **Persistency** | AP Functional Cluster providing read/write access to non-volatile storage (files and key-value pairs). |
| **FileStorage** | Persistency's abstraction for a named collection of files private to one Process. |
| **FileAccessor** | Base interface for reading/writing files; specialized into ReadAccessor, WriteAccessor, ReadWriteAccessor. |

## Architecture

### Network Management (§9.3.3)
| Property | Value |
|----------|-------|
| Name | Network Management |
| ShortName | nm |
| Category | Communication |
| Daemon-based | Yes |

**Responsibilities:** Provides functionality to request and query the network states for logical network handles. Such network handles can be mapped to physical or partial networks.

### Time Synchronization (§9.3.4)
| Property | Value |
|----------|-------|
| Name | Time Synchronization |
| ShortName | tsync |
| Category | Communication |
| Daemon-based | Yes |

**Responsibilities:** Provides synchronized time information in distributed applications. Synchronized time between different applications and/or Machines is paramount when correlating events across a distributed system — for tracking events in time or triggering them at accurate points in time.

### Automotive API Gateway (§9.3.5)
| Property | Value |
|----------|-------|
| Name | Automotive API Gateway |
| ShortName | aag |
| Category | Communication |
| Daemon-based | Yes |

**Responsibilities:** Responsible for communication with the external world, providing capabilities to get/set/subscribe to in-vehicle data using Vehicle Signal Specification (VSS) and VISS as a communication protocol.

### Persistency (§9.4.1)
| Property | Value |
|----------|-------|
| Name | Persistency |
| ShortName | per |
| Category | Storage |
| Daemon-based | No |

**Responsibilities:** Provides functionality to store and retrieve information to/from non-volatile storage of a Machine. Persistent data is always private to one Process and persisted across boot and ignition cycles. No mechanism to share data between different Processes (prevents a second path of data exchange beside Communication Management). Supports concurrent access from multiple threads of the same Process. Provides integrity (error detection/correction), confidentiality (encryption), update support (pre-defined values, file/key deletion during update), and storage statistics.

## Requirements
Not specified in source.

## API / Interface

### Network Management — NetworkHandle (aapAPI, aapPortInterface)
Meta-model: NetworkManagementPortInterface. Intended for use by State Management only.
| Operation | Description |
|-----------|-------------|
| `GetNetworkRequestedState()` | Obtain current network requested state (if PNC/VLAN/Physical Network is currently requested or released). |
| `GetNetworkState()` | Obtain current network state (if PNC/VLAN/Physical Network is currently active or not). |
| `RegisterNetworkRequestedStateChangeNotifier()` | Register a notifier called if network requested state changes (FullCom/NoCom). Maximum one notifier; further registrations overwrite. |
| `RegisterNetworkStateChangeNotifier()` | Register a notifier called if network state changes (FullCom/NoCom). |
| `SetNetworkRequestedState()` | Set a new network requested state (requests or releases the PNC/VLAN/Physical Network). |
| `UnregisterNetworkRequestedStateChangeNotifier()` | Unregister network requested state change notifier. |
| `UnregisterNetworkStateChangeNotifier()` | Unregister network state change notifier. |

**Network Management — Provided Interfaces (Table 9.12):**
| Interface | Requiring Functional Clusters |
|-----------|-------------------------------|
| NetworkHandle | State Management |

**Network Management — Required Interfaces (Table 9.13):**
| Interface | Purpose |
|-----------|---------|
| ManifestAccessor | Read NmNetworkHandles from Manifests |
| TCP/IP Stack (aapInternal) | Set and determine status of IP-based networks |
| Execution Management :: ExecutionClient | Report execution state |
| Log and Trace :: Logger | Log standardized messages |

### Time Synchronization — Provider Interface

**SynchronizedTimeBaseProvider** (aapAPI, aapPortInterface — Meta-model: SynchronizedTimeBaseProviderInterface)
| Operation | Description |
|-----------|-------------|
| `GetCurrentTime()` | Obtain the current time (regardless of sync status). |
| `GetRateCorrection()` | Obtain current rate deviation of the clock. |
| `GetUserData()` | Get user-defined data of the time base. |
| `RegisterTimeValidationNotification()` | Used by time provider applications to receive time sync parameters. Maximum one notifier. |
| `SetRateCorrection()` | Set the rate correction to be applied to time values. |
| `SetTime()` | Set a new time value and trigger transmission on the bus. |
| `SetUserData()` | Set user data of the time base. |
| `UnregisterTimeValidationNotification()` | Unregister time validation notification. |
| `UpdateTime()` | Set a new time value locally only (no bus transmission until next cycle). |

**ProviderTimeBaseValidationNotification** (aapAPI, aapNativeInterface — callback)
| Operation | Description |
|-----------|-------------|
| `SetMasterTimingData()` | Provide recorded data block for the Time Master of the Time Base. |
| `SetPdelayResponderData()` | Provide recorded data block for the pDelay Responder of the Time Base. |

### Time Synchronization — Consumer Interface

**SynchronizedTimeBaseConsumer** (aapAPI, aapPortInterface — Meta-model: SynchronizedTimeBaseConsumerInterface)
| Operation | Description |
|-----------|-------------|
| `GetRateDeviation()` | Obtain current rate deviation of the clock. |
| `GetTimeWithStatus(): SynchronizedTimeBaseStatus` | Obtain a snapshot of current clock state (status flags, configuration, actual time value — local and synchronized). |
| `RegisterStatusChangeNotifier()` | Register notifier called if a status flag changes. Maximum one notifier. |
| `RegisterSynchronizationStateChangeNotifier()` | Register notifier called if synchronization state changes. Maximum one notifier. |
| `RegisterTimeLeapNotifier()` | Register notifier called if a time leap happens. Maximum one notifier. |
| `RegisterTimePrecisionMeasurementNotifier()` | Register notifier called if a new time precision snapshot is available. No queuing — if needed, must be done in notifier. Maximum one notifier. |
| `RegisterTimeValidationNotification()` | Register notifier for time sync parameters. Maximum one notifier. |
| `Unregister*()` | Corresponding unregister operations for each notifier type. |

**SynchronizedTimeBaseStatus** (aapAPI, aapNativeInterface)
| Operation | Description |
|-----------|-------------|
| `GetCreationLocalTime()` | Get local time when this object was created. |
| `GetCreationTime()` | Get creation time of this object. |
| `GetLeapJump()` | Determine direction of leap jump. |
| `GetSynchronizationStatus()` | Return synchronization state at object creation. |
| `GetUserData()` | Return user-defined data of the time base. |

**ConsumerTimeBaseValidationNotification** (aapAPI, aapNativeInterface — callback)
| Operation | Description |
|-----------|-------------|
| `SetPdelayInitiatorData()` | Provide recorded data block for the pDelay Initiator of the Time Base. |
| `SetSlaveTimingData()` | Provide recorded data block for the Time Slave of the Time Base. |

**Time Synchronization FVM** (aapNativeInterface, aapPlatformExtension)
Same interface as Communication Management FVM: `Initialize()`, `GetRxFreshness()`, `GetTxFreshness()`.

**Time Synchronization — Provided Interfaces (Table 9.14):**
| Interface | Requiring Functional Clusters |
|-----------|-------------------------------|
| SynchronizedTimeBaseConsumer | Intrusion Detection System Manager, Log and Trace, Raw Data Stream, Update and Configuration Management, Vehicle Update and Configuration Management |

**Time Synchronization — Required Interfaces (Table 9.15):**
| Interface | Purpose |
|-----------|---------|
| ManifestAccessor | Read TimeBaseResources and their providers/consumers from Manifests |
| Raw Socket API (aapInternal) | Send/receive raw Ethernet packets as required by the time sync protocol |
| Cryptography :: CryptoStack | Generate/verify checksums (MAC) |
| Execution Management :: ExecutionClient | Report state of daemon process |
| Log and Trace :: Logger | Log standardized messages |
| Persistency :: KeyValueStorage | Store last received timestamp to enable faster startup |
| Platform Health Management :: SupervisedEntity | Enable supervision of daemon process by PHM |
| Time Synchronization :: FVM | Freshness value management |

### Automotive API Gateway — Required Interfaces (Table 9.16)
| Interface | Purpose |
|-----------|---------|
| TCP/IP Stack (aapInternal) | Establish and control TCP/IP-based network connections |
| Execution Management :: ExecutionClient | Report execution state |
| Log and Trace :: Logger | Log messages |

(No defined interfaces; no provided interfaces to other FCs.)

### Persistency — File Storage Interfaces

**FileStorageOperations** (aapAPI, aapNativeInterface)
| Operation | Description |
|-----------|-------------|
| `OpenFileStorage(): FileStorage` | Open a FileStorage. |
| `GetCurrentFileStorageSize()` | Return space in bytes currently occupied by a FileStorage. |
| `RecoverAllFiles()` | Recover a FileStorage including all files. |
| `ResetAllFiles()` | Reset a FileStorage including all files. |

**FileStorage** (aapAPI, aapPortInterface — Meta-model: PersistencyFileStorageInterface)
| Operation | Description |
|-----------|-------------|
| `DeleteFile()` | Delete a file from this FileStorage. |
| `FileExists()` | Check if a file exists. |
| `GetAllFileNames()` | Return list of all currently available files. |
| `GetCurrentFileSize()` | Return space in bytes occupied by the content of a file. |
| `GetFileInfo()` | Return additional information on a file. |
| `OpenFileReadOnly(): ReadAccessor` | Open a file for reading. |
| `OpenFileReadWrite(): ReadWriteAccessor` | Open a file for reading and writing. |
| `OpenFileWriteOnly(): WriteAccessor` | Open a file for writing. |
| `RecoverFile()` | Recover a file. |
| `ResetFile()` | Reset a file to its initial content. |

**FileAccessor** (aapAPI, aapNativeInterface — base for Read/Write/ReadWrite)
| Operation | Description |
|-----------|-------------|
| `GetPosition()` | Return current position relative to beginning of file. |
| `GetSize()` | Return current size of a file in bytes. |
| `IsEof()` | Check if current position is at end of file. |
| `MovePosition()` | Move current position relative to origin. |
| `SetPosition()` | Set current position relative to beginning of file. |

**ReadAccessor** (aapAPI, aapNativeInterface)
| Operation | Description |
|-----------|-------------|
| `GetByte()` | Return byte at current position, advancing position. |
| `GetChar()` | Return character at current position, advancing position. |
| `PeekByte()` | Return byte at current position without advancing. |
| `PeekChar()` | Return character at current position without advancing. |
| `ReadBinary()` | Read all remaining bytes into a Vector of Byte starting from current position. |
| `ReadLine()` | Read a complete line of characters into a String. |
| `ReadText()` | Read all remaining characters into a String. |

**WriteAccessor** (aapAPI, aapNativeInterface)
| Operation | Description |
|-----------|-------------|
| `SetFileSize()` | Reduce size of file to 'size', removing content beyond this size. |
| `SyncToFile()` | Trigger flushing of current file content to physical storage. |
| `WriteBinary()` | Write binary data to the file. |
| `WriteText()` | Write a string to the file. |
| `operator<<()` | Write a String to the file. |

**ReadWriteAccessor** (aapAPI, aapNativeInterface)
Combines ReadAccessor and WriteAccessor capabilities.

## Behavior & Constraints
- Network Management's `NetworkHandle` interface: maximum one notifier per notifier type can be registered; further registrations overwrite the current one.
- Time Synchronization consumer notifiers: maximum one notifier per type; Time Synchronization does not queue notifications — queuing must be done within the notifier if needed.
- Automotive API Gateway defines no interfaces of its own (no provided/defined interfaces listed in source).
- Persistency persistent data is always private to one Process — sharing via Persistency is explicitly prohibited to prevent second data exchange paths (Communication Management is the only sanctioned IPC mechanism).
- Persistency supports concurrent access from multiple threads of the same Process but not across Processes.
- `FileStorage::RecoverFile()` and `ResetFile()` provide error recovery down to individual file granularity.

## Rationale & Design Notes
Network Management as a daemon with a simple `NetworkHandle` API reflects the separation of concerns between the OS/hardware network state (managed by the daemon via OS TCP/IP stack) and the application's need to know network availability. State Management is the only consumer — reflecting that network state changes are system-level events that affect the machine's operating state.

Time Synchronization's provider/consumer split, with explicit `SynchronizedTimeBaseStatus` snapshot objects, is a deliberate design for safe time access. Rather than reading a live clock that could change between reads, the status snapshot captures a consistent moment-in-time view. The maximum-one-notifier-per-type constraint prevents the platform from managing a subscription list, keeping the implementation simple and deterministic.

The Automotive API Gateway's current state (no defined interfaces, only required interfaces) reflects that its external VISS/VSS interface is defined by an external standard rather than the AUTOSAR architecture model.

Persistency's "private to one Process" constraint is fundamental to its security model: it prevents one application from reading another application's persistent data even if running on the same machine. This enforces the separation-of-concerns principle at the storage level. The only cross-process data access pathway is ara::com, which is access-controlled by the Manifest.

## Implementation Notes for C++
- `OpenFileStorage()` returns a `FileStorage` object via the InstanceSpecifier/port pattern — must be opened before use.
- `WriteAccessor::SyncToFile()` must be called explicitly to flush to physical storage; the platform does not guarantee flushing on close without this call.
- `ReadBinary()` / `ReadText()` read ALL remaining content from current position — use `SetPosition()` / `GetSize()` for partial reads.
- `SynchronizedTimeBaseConsumer::GetTimeWithStatus()` returns a value-type snapshot — safe for multi-threaded access without external synchronization.

## Open Points / TBDs
Not specified in source.

## Cross-References
- **Source:** AUTOSAR_AP_EXP_SWArchitecture R25-11, §9.3.3–§9.4.1.1.1 (pp. 74–83)
- **Related specs:** AUTOSAR_FO_PRS_NetworkManagementProtocol, AUTOSAR_FO_PRS_TimeSyncOverEthernetProtocol, AUTOSAR_AP_SWS_AutomotiveAPIGateway
- **Implements:**
- **ARXML:**