---
title: "Communication Management"
slug: "exp-pd-communication-management"
doc_source: "AUTOSAR_AP_EXP_PlatformDesign"
doc_version: "R25-11"
doc_type: "EXP"
page_range: "43-47"
section_ids: ["8", "8.1", "8.2", "8.3", "8.4", "8.5", "8.6"]
cluster: "PlatformDesign"
tags: ["Communication-Management", "ara::com", "SOA", "SOME/IP", "DDS", "Service-Discovery", "Service-Registry", "Language-Binding", "Network-Binding", "Proxy", "Skeleton", "ara::core::Future", "E2E", "service-versioning", "IPC", "Signal-PDU", "CAN-XL", "Ethernet"]
related: ["exp-pd-architecture-overview", "exp-pd-core-types", "exp-pd-safety"]
depends_on: []
implements: []
arxml_refs: ["ServiceInterface", "ServiceInstanceManifest"]
uml_artifacts: [{"figure": "Figure 8.1", "description": "Service-oriented communication overview", "extraction_method": "pending_vision"}, {"figure": "Figure 8.2", "description": "Example Language and Network Binding", "extraction_method": "pending_vision"}]
status: "extracted"
extraction_date: "2026-02-28"
confidence: "high"
notes: ""
---

# Communication Management

## Purpose
Communication Management (CM) is the Functional Cluster responsible for all aspects of communication between applications in the distributed, real-time, embedded environment of the AUTOSAR Adaptive Platform. It abstracts the mechanisms for finding and connecting communication partners, allowing application developers to focus on application logic rather than transport details. CM provides transparent service-oriented communication for both intra-machine and inter-machine scenarios.

## Scope & Boundaries
Covers the overview (§8.1), Service Oriented Communication model (§8.2), Language Binding and Network Binding (§8.3), generated C++ Proxies and Skeletons (§8.4), static and dynamic configuration (§8.5), and Service Contract Versioning (§8.6). Does not cover the internal implementation of transport protocols; those are specified in AUTOSAR_AP_SWS_CommunicationManagement. The private interface between Language Binding and Network Binding is not normatively specified.

## Key Concepts
| Term | Definition |
|------|------------|
| **Communication Management (CM)** | FC providing all inter-application communication on AP, based on SOA |
| **Service** | A combination of Events, Methods, and Fields offered by one application to others |
| **Service Registry** | Brokering instance within CM; providers register services, consumers query it (Service Discovery) |
| **Service Discovery** | The process by which a consuming application finds and connects to a service instance at startup or runtime |
| **Language Binding** | Upper layer of CM; maps service interface definitions to type-safe C++ (or other language) identifiers |
| **Network Binding** | Lower layer of CM; serialises service data and maps it to a specific network protocol (SOME/IP, DDS, IPC, etc.) |
| **Proxy** | Generated C++ class used by service consumers (requesters) to invoke service methods, subscribe to events, and access fields |
| **Skeleton** | Generated abstract C++ base class used by service providers to implement service methods, fire events, and publish fields |
| **ara::core::Future** | Asynchronous return type for service method calls; extends `std::future` with `ara::core::Result` |
| **SOME/IP** | Scalable service-Oriented MiddlewarE over IP — primary service communication protocol |
| **DDS** | Data Distribution Service (OMG) — alternative publish-subscribe communication protocol |
| **S2S / Signal-Based** | Signal-to-Service and Signal PDU bindings bridging signal-based and service-oriented communication |
| **CAN-XL** | Physical layer option for AP; supports tunneling of Ethernet frames through CAN XL network |
| **SecOC** | Secure Onboard Communication — for authenticated CM messages |
| **E2E** | End-to-End protection — detects communication faults (lost, repeated, corrupted messages) |

## Architecture
CM sits as a Functional Cluster within the Adaptive Platform Foundation (library-based). It provides a single communication abstraction used by all AAs, regardless of whether the communication partner is on the same machine (intra-machine) or a different machine (inter-machine). The routing is transparent to the application.

**Physical layer:** Ethernet MAC frames (IEEE 802.3) are the standard data-link layer. Physical Ethernet technologies (100BASE-T1, 1000BASE-T1, etc.) are supported; CAN-XL is also supported as a physical layer for tunnelled Ethernet frames.

Figure 8.1 (pending vision extraction) shows the service-oriented communication architecture with Service Registry, provider registration, and consumer discovery. Figure 8.2 (pending vision extraction) shows the Language Binding and Network Binding layering.

## Requirements
| Req ID | Requirement | Rationale |
|--------|-------------|-----------|
| — | CM must provide transparent intra- and inter-machine service communication | Applications must not need to know whether a service partner is local or remote |
| — | CM must support SOME/IP, DDS, IPC, Signal-PDU, and Signal-Based Static bindings | Different deployment scenarios require different transport technologies |
| — | Language Binding must provide type-safe C++ identifiers for service elements | Performance and type safety are primary goals |
| — | CM must generate Proxy and Skeleton classes from the service interface definition | Ensures portability of source code across AP implementations |
| — | CM must support Service Contract Versioning including backward-compatibility | Services evolve; clients must be able to connect to compatible older/newer providers |

## API / Interface
| Element | Kind | Description |
|---------|------|-------------|
| `ara::com` | C++ namespace | Top-level namespace for all CM APIs |
| Service Requester Proxy | Generated C++ class | Client-side handle to a service; provides typed method calls, event subscriptions, field access |
| Service Provider Skeleton | Generated abstract C++ class | Server-side base class; application derives from it and implements service logic |
| `ara::core::Future<T>` | C++ type | Asynchronous return type for service method calls; use `GetResult()` to obtain `ara::core::Result` without throwing |
| `ara::core::Promise<T>` | C++ type | Used by skeleton implementations to set the result of an asynchronous method |
| Service Registry | Internal CM component | Brokers service registration (providers) and discovery (consumers) |

## Behavior & Constraints

### Service Structure
A service consists of three element types:
- **Events** — fire-and-forget data pushed by provider to subscribed consumers
- **Methods** — request/response interactions; client calls a method, server returns a result
- **Fields** — combination of getter/setter methods and notification events; represent stateful service attributes

### Communication Path Configuration
Communication paths can be established at three points in time:
1. **Full static configuration** — all paths known at design time; no runtime service discovery needed
2. **No discovery by application code** — clients know the server but the server does not know all clients; event subscription is the only dynamic element
3. **Full service discovery** — no paths known at design time; application code calls the Service Discovery API at runtime to choose a service instance

### Language Binding (C++)
The generator produces:
- **Service Requester Proxy** classes for consumers
- **Service Provider Skeleton** abstract base classes for providers

Proxy classes can be used directly by clients. Skeleton classes must be subclassed by the service implementation. Generators can also produce **mock-up classes** for unit testing clients when the server is not yet available.

### Asynchronous Method Calls
For service Methods, a Proxy provides both:
- **Synchronous call** — blocks until the server returns a result
- **Asynchronous call** — returns immediately; result retrieved later via `ara::core::Future`

The caller can execute other work in parallel and retrieves the result when it is available.

### E2E-Protected Communication
`ara::com` proxies and skeletons can provide E2E-protected variants. Compatibility is assured whether E2E protection is on or off — applications need not change their code.

### Network Binding
Currently supported bindings:
- **SOME/IP** — primary SOA transport over Ethernet
- **DDS** — publish-subscribe via OMG Data Distribution Service
- **IPC** — Inter-Process Communication (zero-copy intra-machine)
- **Signal PDU** — Signal-Based Network Binding (bridging to signal-oriented communication)
- **Signal-Based Static Network Binding** — static variant

The local Service Registry is part of the Network Binding implementation.

The interface between Language Binding and Network Binding is a **private, non-normative** internal interface. Platform vendors are encouraged to define it independently to allow easy addition of new Language Bindings (e.g., Python, Rust) and Network Bindings.

### Service Contract Versioning
Service interfaces evolve. CM supports contract versioning at both design time and deployment time. Service Discovery can be configured for **backward compatibility**: a client requiring version N can connect to a provider offering version M > N if M is backward-compatible with N.

## Rationale & Design Notes
The Proxy/Skeleton pattern is a well-established pattern in distributed computing (CORBA, gRPC, etc.). AP adopts it to:
1. Provide a familiar programming model for developers experienced with modern distributed systems.
2. Allow code generators to produce type-safe, protocol-specific code while the application programmer writes against stable, high-level interfaces.
3. Enable portability: the same application source code compiles against any AP implementation's generated proxies and skeletons.

Keeping the Language Binding / Network Binding interface private is deliberate: it allows platform vendors to innovate in their transport implementations (e.g., zero-copy SOME/IP, hardware-offloaded DDS) without being constrained by a normative internal interface, while still guaranteeing the public ARA-level contract.

Service Contract Versioning is essential for OTA update scenarios where different ECUs in the vehicle may be at different software versions simultaneously. Without versioning, an update to one service provider could immediately break all clients.

## Implementation Notes for C++
- The Language Binding is typically implemented via a **source code generator** (part of the development toolchain) fed by the AUTOSAR meta-model service interface definition.
- Proxy classes are used directly by clients.
- Skeleton classes are abstract base classes; the service implementation derives from them and overrides virtual methods.
- `ara::core::Future::GetResult()` is the exception-less path to retrieve asynchronous results; `ara::core::Future::get()` throws on error (only for environments that support exceptions).

## Open Points / TBDs
- The normative specification of the Language Binding / Network Binding interface is currently out of scope; platform vendors define it independently.

## Cross-References
- **Source:** AUTOSAR_AP_EXP_PlatformDesign R25-11, §8
- **Related specs:**
  - AUTOSAR_AP_SWS_CommunicationManagement [15] — normative CM specification
  - AUTOSAR_FO_PRS_E2EProtocol [14] — E2E protection profiles
  - AUTOSAR_AP_TPS_ManifestSpecification [5] — Service Instance Manifest (network binding config)
- **Implements:** N/A
- **ARXML:** ServiceInterface, ServiceInstanceManifest
