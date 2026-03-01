---
title: "Building Block View — Communication Management and Raw Data Stream"
slug: "exp-swa-building-block-view-pp64-73"
doc_source: "AUTOSAR_AP_EXP_SWArchitecture"
doc_version: "R25-11"
doc_type: "EXP"
page_range: "64-73"
section_ids: ["9"]
cluster: "PlatformDesign"
tags: ["Communication-Management", "Raw-Data-Stream", "ara-com", "skeleton", "proxy", "SecOC", "FVM", "freshness-value", "IEEE1722", "TCP-IP", "SOME-IP", "VerificationStatus", "E2E", "service-discovery"]
related: ["exp-swa-building-block-view-pp54-63", "exp-swa-building-block-view-pp74-83"]
depends_on: []
implements: []
arxml_refs: []
uml_artifacts:
  - figure: "Figure 9.24 Functional Clusters in category Communication"
    extraction_method: "pending_vision"
  - figure: "Figure 9.25 Generated Skeleton interfaces"
    extraction_method: "pending_vision"
  - figure: "Figure 9.26 Interfaces for SecOC"
    extraction_method: "pending_vision"
  - figure: "Figure 9.27 Interfaces for freshness value management"
    extraction_method: "pending_vision"
  - figure: "Figure 9.28 Interfaces required by Communication Management (Logger, CryptoStack, ManifestAccessor, TCP/IP)"
    extraction_method: "pending_vision"
  - figure: "Figure 9.29 Interfaces required by Communication Management (EventReporter, ExecutionClient)"
    extraction_method: "pending_vision"
  - figure: "Figure 9.30 Interfaces for raw data streams using IP based protocols"
    extraction_method: "pending_vision"
  - figure: "Figure 9.31 Interfaces for raw data streams using IEEE1722 protocol"
    extraction_method: "pending_vision"
  - figure: "Figure 9.32 Interfaces required by Raw Data Stream"
    extraction_method: "pending_vision"
  - figure: "Figure 9.33 Internal interfaces required by Raw Data Stream"
    extraction_method: "pending_vision"
status: "extracted"
extraction_date: "2026-02-28"
confidence: "high"
notes: "PolymorphicAllocator description also completes in this chunk (p.64)."
---

# Building Block View — Communication Management and Raw Data Stream

## Purpose
This chunk covers the Communication category introduction and the full descriptions of two Communication Functional Clusters: Communication Management (the ara::com service-oriented communication framework, including SecOC and freshness value management) and Raw Data Stream (raw binary data streaming over IP and IEEE 1722).

## Scope & Boundaries
**Covers:** §9.3 Communication category overview, §9.3.1 Communication Management (full: defined interfaces including generated skeleton/proxy types, SecOC, FVM; provided/required interfaces), §9.3.2 Raw Data Stream (full: IP-based and IEEE 1722 interfaces; provided/required interfaces).

**Does NOT cover:** Network Management, Time Synchronization, Automotive API Gateway — those begin in [[exp-swa-building-block-view-pp74-83]].

## Key Concepts
| Term | Definition |
|------|------------|
| **Communication Management** | The AP Functional Cluster responsible for all service-oriented communication — intra-process, inter-process, and inter-machine. |
| **ara::com** | The AUTOSAR Adaptive Platform communication API namespace; provides Skeleton (server-side) and Proxy (client-side) generated classes. |
| **Skeleton** | Server-side generated class for an ara::com service; implements `OfferService()` / `StopOfferService()` and service methods/events/fields. |
| **Proxy** | Client-side generated class for an ara::com service (not detailed in this chunk but referenced conceptually). |
| **SecOC** | Secure Onboard Communication — protocol for authenticating intra-vehicle messages; CM provides interfaces to control verification status. |
| **FVM** | Freshness Value Manager — a platform extension interface used by Communication Management (and Time Synchronization) to obtain freshness values for SecOC. |
| **E2E** | End-to-End Protection — protocol for detecting communication faults; CM Skeleton exposes E2E error handlers. |
| **Raw Data Stream** | AP Functional Cluster for raw binary (non-service-oriented) data communication over IP (TCP) or IEEE 1722 (data link layer). |
| **IEEE 1722** | AVB (Audio Video Bridging) protocol for streaming at the data link layer; supported by Raw Data Stream as a second transport option. |

## Architecture

### Communication Functional Clusters (§9.3)
Five Functional Clusters in the Communication category (Figure 9.24):
1. Communication Management (daemon-based)
2. Raw Data Stream
3. Network Management (daemon-based)
4. Time Synchronization (daemon-based)
5. Automotive API Gateway (daemon-based)

### Communication Management (§9.3.1)
| Property | Value |
|----------|-------|
| Name | Communication Management |
| ShortName | com |
| Category | Communication |
| Daemon-based | Yes |

**Responsibilities:** Responsible for all levels of service-oriented communication between applications in a distributed real-time embedded environment — intra-process, inter-process, and inter-machine. Inter-machine communication is also possible with AUTOSAR Classic Platforms and third-party platforms. Communication paths can be established at design-, start-up-, and run-time. Consists of a generic part handling brokering and configuration, plus generated skeletons for service providers and proxies for service consumers.

### Raw Data Stream (§9.3.2)
| Property | Value |
|----------|-------|
| Name | Raw Data Stream |
| ShortName | rds |
| Category | Communication |
| Daemon-based | No |

**Responsibilities:** Responsible for raw communication between applications in a distributed real-time embedded environment.

## Requirements
Not specified in source.

## API / Interface

### Communication Management — Generated Interfaces for Services

**{ServiceName}Skeleton** (aapAPI, aapNativeInterface)
Generated service skeleton class — one per modeled ServiceInterface.
| Operation | Description |
|-----------|-------------|
| `OfferService()` | Offer a service. |
| `StopOfferService()` | Stop offering a service. |
| `ProcessNextMethodCall()` | Allow the service to trigger execution of the next service consumer method call at a specific point in time. |
| `E2EErrorHandler()` | E2E error handler invoked by ara::com if the E2E check of a request message failed. |
| `SetTransportFaultConditionHandler()` | Register a `ara::com::e2e::TransportFaultConditionHandler` for all methods in a given Skeleton. |
| `UnsetTransportFaultConditionHandler()` | Unregister a previously set TransportFaultConditionHandler. |
| `{fnfMethodName}()` | Generated fire-and-forget service method. |
| `{methodName}()` | Generated service method (with response). |

**{EventName}** (aapAPI, aapNativeInterface)
Generated service Skeleton event class — one per VariableDataPrototype in role `event`.
| Operation | Description |
|-----------|-------------|
| `Allocate()` | Allocate data for event transfer when CM is responsible for the data. |
| `Send()` | Send an event. |
| `GetSubscriptionState()` | Query ara::com::SubscriptionState of an event. |
| `SetSubscriptionStateChangeHandler()` | Set/Register ara::com::SubscriptionState change handler. |
| `UnsetSubscriptionStateChangeHandler()` | Unset/Deregister subscription state change handler. |

**{FieldName}** (aapAPI, aapNativeInterface)
Generated service Skeleton Field class — one per Field defined in the ServiceInterface.
| Operation | Description |
|-----------|-------------|
| `RegisterGetHandler()` | Register a callback invoked when a Get request is received. |
| `RegisterSetHandler()` | Register a callback invoked when a Set request is received. |
| `Update()` | Initiate transmission of updated field data to subscribers. |
| `SetTransportFaultConditionHandler()` / `UnsetTransportFaultConditionHandler()` | Register/Unregister E2E TransportFaultConditionHandler for a given Skeleton Field Get/Set. |

**{TriggerName}** (aapAPI, aapNativeInterface)
Generated service Skeleton Trigger class — one per Trigger defined in the ServiceInterface.
| Operation | Description |
|-----------|-------------|
| `Send()` | Send trigger to all subscribing applications. |

### Communication Management — SecOC Interfaces

**VerificationStatus** (aapAraComServiceInterface, aapAPI)
| Event | Description |
|-------|-------------|
| `VerificationStatus` | Fired for each verification; holds the verification status. |

**VerificationStatusConfigurationByDataId** (aapAraComServiceInterface, aapAPI)
| Operation | Description |
|-----------|-------------|
| `VerifyStatusOverride()` | Force accept or drop a message with/without verification, and force a specific result for additional fault handling. |

**VerificationStatusConfigurationByFreshnessId** (aapAraComServiceInterface, aapAPI)
| Operation | Description |
|-----------|-------------|
| `VerifyStatusOverride()` | Same as above, keyed by FreshnessId. |

### Communication Management — FVM (Freshness Value Manager)

**FVM** (aapNativeInterface, aapPlatformExtension)
| Operation | Description |
|-----------|-------------|
| `Initialize()` | Initialize the freshness value manager plugin implementation. |
| `GetRxFreshness()` | Obtain the current freshness value for received messages. |
| `GetTxFreshness()` | Obtain the current freshness value for transmitted messages. |

### Communication Management — Provided Interfaces
Communication Management currently provides no interfaces to other Functional Clusters. (Generated per-service interfaces are generated by tooling and not enumerated here.)

### Communication Management — Required Interfaces (Table 9.10)
| Interface | Purpose |
|-----------|---------|
| ManifestAccessor | Read service information from Manifests |
| TCP/IP Stack (aapInternal) | Establish and control TCP/IP-based network connections |
| Communication Management :: FVM | Get freshness values for SecOC |
| Cryptography :: CryptoStack | Establish encrypted connections; generate/verify checksums (MAC) |
| Execution Management :: ExecutionClient | Report execution state |
| Intrusion Detection System Manager :: EventReporter | Report security events |
| Log and Trace :: Logger | Log standardized messages |
| Operating System Interface :: OperatingSystemInterface | Create and control Threads used by the implementation |

### Raw Data Stream — IP-Based Interfaces

**RawDataStreamClient** (aapAPI, aapPortInterface — Meta-model: RawDataStreamClientInterface)
| Operation | Description |
|-----------|-------------|
| `Create()` | Construct a new RawDataStreamClient. |
| `Connect()` | Set up a socket connection and establish a connection to the TCP server. |
| `ReadData()` | Request to read a number of bytes from the socket connection. |
| `WriteData()` | Request to write a number of bytes to the socket connection. |
| `Shutdown()` | Close the socket connection; both receiving and sending parts shall be shut down. |

**RawDataStreamServer** (aapAPI, aapPortInterface — Meta-model: RawDataStreamServerInterface)
| Operation | Description |
|-----------|-------------|
| `Create()` | Construct a new RawDataStreamServer. |
| `WaitForConnection()` | Initialize the socket and prepare the server instance for incoming connections. |
| `ReadData()` | Request to read a number of bytes from the socket connection. |
| `WriteData()` | Request to write a number of bytes to the socket connection. |
| `Shutdown()` | Close the socket connection (both directions). |

### Raw Data Stream — IEEE 1722 Interfaces

**IEEE1722RawDataStreamConsumer** (aapAPI, aapPortInterface — Meta-model: IEEE1722RawDataStreamConsumerInterface)
| Operation | Description |
|-----------|-------------|
| `Create()` | Construct a new IEEE1722RawDataStreamConsumer. |
| `Connect()` | Set up a data link socket connection and establish internal connection. |
| `ReadData()` | Request to read IEEE 1722 datagrams from the stream. |
| `Shutdown()` | Shut down the data link socket connection. |

**IEEE1722RawDataStreamProducer** (aapAPI, aapPortInterface — Meta-model: IEEE1722RawDataStreamProducerInterface)
| Operation | Description |
|-----------|-------------|
| `Create()` | Construct a new IEEE1722RawDataStreamProducer. |
| `Connect()` | Set up a data link socket connection and establish internal connection. |
| `WriteData()` | Request to write IEEE 1722 datagrams to the stream. |
| `Shutdown()` | Shut down the data link socket connection. |

### Raw Data Stream — Provided Interfaces
Raw Data Stream currently provides no interfaces to other Functional Clusters.

### Raw Data Stream — Required Interfaces (Table 9.11)
| Interface | Purpose |
|-----------|---------|
| ManifestAccessor | Read information from the Manifest |
| TCP/IP Stack (aapInternal) | Establish/control TCP/IP-based network connections; data link layer socket connections |
| Cryptography :: CryptoStack | Establish encrypted connections |
| Log and Trace :: Logger | Log standardized messages |
| Time Synchronization :: SynchronizedTimeBaseConsumer | Determine current synchronized global time for IEEE 1722-based communication |

## Behavior & Constraints
- Communication Management generates additional interfaces (Proxy and Skeleton) for each modeled Service Interface; these generated interfaces are not enumerated in this architecture document.
- Note: using `<<use>>` of an interface can also include the user passing callbacks to the interface or implementing abstract functions — the provider may call code supplied by its user.
- FVM is a Platform Extension Interface (not a public API) — only the platform (Communication Management, Time Synchronization) uses it; the implementation is provided by the OEM/stack.
- SecOC `VerifyStatusOverride()` allows applications to force accept/drop messages independent of authenticator verification result — this is a safety/security feature for fault injection and testing.
- Raw Data Stream is not daemon-based — the library runs in the application process.
- IEEE 1722 raw data streams operate at the data link layer (not IP layer) and require raw socket access.
- `RawDataStreamClient` / `Server` use TCP (IP-based); `IEEE1722` interfaces use AVB/TSN data link layer sockets.

## Rationale & Design Notes
The design of Communication Management around generated Skeleton and Proxy classes is the ara::com model: the Manifest defines the service interface (methods, events, fields, triggers) and the toolchain generates type-safe C++ binding code. This approach provides compile-time type safety and eliminates boilerplate while keeping the runtime communication mechanism (SOME/IP, DDS, local IPC) pluggable via the manifest-configured binding.

FVM as a Platform Extension (not a standardized API) reflects the reality that freshness value management is an OEM-specific security function: different OEMs have different SecOC configurations, counter management strategies, and HSM integrations. Making it a Callout-style extension (statically linked) ensures zero overhead while allowing full OEM customization.

The separation of Raw Data Stream from Communication Management reflects the single-responsibility principle: ara::com is for service-oriented interactions with typed, schema-described interfaces; Raw Data Stream is for applications that need raw byte streams (e.g., camera feeds, audio, sensor data) where service-level abstraction is inappropriate. The dual-transport support (TCP/IP and IEEE 1722) covers both IP-routable and AVB/TSN time-sensitive streaming use cases.

## Implementation Notes for C++
- Generated Skeleton classes should be `final` (they already use the Offer/StopOffer pattern with `final` Offer/StopOffer methods).
- `E2EErrorHandler()` and `SetTransportFaultConditionHandler()` must be set before `OfferService()` for E2E-protected services.
- `ProcessNextMethodCall()` enables polling-based service method dispatch — useful for deterministic execution models.
- For RawDataStream: `Create()` is a named constructor following the AP pattern; `WaitForConnection()` must be called on the server before any client can `Connect()`.

## Open Points / TBDs
Not specified in source.

## Cross-References
- **Source:** AUTOSAR_AP_EXP_SWArchitecture R25-11, §9.3.1–§9.3.2 (pp. 64–73)
- **Related specs:** AUTOSAR_AP_SWS_CommunicationManagement, AUTOSAR_FO_PRS_SOMEIPProtocol, AUTOSAR_FO_PRS_SecOCProtocol, AUTOSAR_FO_PRS_E2EProtocol, AUTOSAR_AP_SWS_RawDataStream
- **Implements:**
- **ARXML:**