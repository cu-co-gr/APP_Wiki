---
title: "Raw Data Stream"
slug: "exp-pd-raw-data-stream"
doc_source: "AUTOSAR_AP_EXP_PlatformDesign"
doc_version: "R25-11"
doc_type: "EXP"
page_range: "98-99"
section_ids: ["21", "21.1", "21.2"]
cluster: "PlatformDesign"
tags: ["Raw-Data-Stream", "ara::rds", "TCP", "UDP", "IEEE-1722", "ADAS", "sensor", "audio-video-streaming", "Ethernet", "data-link-layer", "network-layer", "binary-stream", "safety-analysis"]
related: ["exp-pd-communication-management", "exp-pd-architecture-overview"]
depends_on: []
implements: []
arxml_refs: []
uml_artifacts: []
status: "extracted"
extraction_date: "2026-02-28"
confidence: "high"
notes: ""
---

# Raw Data Stream

## Purpose
The Raw Data Stream (RDS) Functional Cluster provides standalone Communication APIs for processing raw binary data streams to communicate with external ECUs — for example, sensors in an ADAS system or to support audio/video streaming. RDS operates at a lower level than the service-oriented Communication Management, providing direct byte-stream and datagram-stream access over IP-based protocols (TCP/UDP) and the IEEE 1722 data-link-layer protocol.

## Scope & Boundaries
Covers both RDS variants: IP-based protocols over Ethernet at the network layer (§21.1) and IEEE 1722 at the data-link layer (§21.2). RDS does **not** provide E2E protection for the exchanged data — that is the responsibility of the application layer using RDS. Safety analysis for safety-critical applications using RDS must be performed by the application developer. RDS complements (but does not replace) [[exp-pd-communication-management|Communication Management]]; it is for raw streams, not structured service-oriented communication.

## Key Concepts
| Term | Definition |
|------|------------|
| **Raw Data Stream (RDS)** | AP FC providing byte-stream and datagram APIs for raw binary data communication |
| **ara::rds** | C++ namespace for all Raw Data Stream APIs |
| **TCP/IP** | Connection-oriented, bidirectional byte stream over IPv4 or IPv6 |
| **UDP/IP** | Connectionless, unidirectional datagram stream over IPv4 or IPv6 |
| **IEEE 1722** | AVB Transport Protocol (AVTP) — a data-link layer protocol for audio/video streaming over Ethernet |
| **IEEE 1722 stream** | A unidirectional datagram communication channel identified by a stream ID; statically configured |
| **Stream ID** | Unique identifier for an IEEE 1722 stream |
| **Stream producer** | IEEE 1722 application that writes (produces) datagrams to a stream |
| **Stream consumer** | IEEE 1722 application that reads (consumes) datagrams from a stream |
| **RDS channel** | A configured communication channel (TCP/UDP endpoint or IEEE 1722 stream) over which RDS transfers raw data |
| **Deployment information** | Integrator-provided configuration containing network endpoint (IP, port) or stream ID / destination MAC address |

## Architecture
RDS is an **Adaptive Platform Service** (service-based FC) providing two API sub-sets, both in the `ara::rds` namespace:

1. **IP-based RDS** (network layer): Client-server model over TCP or UDP. Configuration includes IP address, port, and selected protocol. Future extensibility allows additional transport protocols.

2. **IEEE 1722 RDS** (data-link layer): Producer-consumer model over IEEE 1722 streams. Configuration includes stream ID and destination MAC address. IEEE 1722 streams are statically configured (not discovered at runtime). Future extensibility allows additional data-link-layer protocols.

Both sub-sets use static APIs — no dynamic protocol negotiation at runtime.

## Requirements
| Req ID | Requirement | Rationale |
|--------|-------------|-----------|
| — | RDS must support TCP (bidirectional byte stream) and UDP (unidirectional datagram stream) over IPv4 and IPv6 | Covers common sensor and streaming communication patterns over Ethernet |
| — | RDS must support IEEE 1722 at the data-link layer | Audio/video streaming (camera feeds, ADAS sensor data) requires low-latency data-link-layer transport |
| — | RDS channel configuration must be done by an integrator via deployment information | Applications remain configuration-independent; deployment specifies network endpoints |
| — | RDS must NOT provide E2E protection | E2E for raw streams must be application-layer responsibility; RDS keeps a simple, low-overhead interface |

## API / Interface
| Element | Kind | Description |
|---------|------|-------------|
| `ara::rds` | C++ namespace | Namespace for all RDS APIs |
| **IP-based (TCP/UDP)** | | |
| Connect (client) | API function | Client establishes a communication channel to a server |
| Listen / Accept (server) | API function | Server waits for incoming client connections |
| Read | API function | Read raw bytes from the established channel |
| Write | API function | Write raw bytes to the established channel |
| Shutdown | API function | Cleanly close the established channel |
| **IEEE 1722** | | |
| Connect (producer/consumer) | API function | Connect locally to an IEEE 1722 stream communication channel |
| Read (consumer) | API function | Read datagrams from the IEEE 1722 stream |
| Write (producer) | API function | Write datagrams to the IEEE 1722 stream |
| Shutdown | API function | Shutdown the local connection to the stream channel |

## Behavior & Constraints

### IP-Based RDS (§21.1)
- Supports **TCP**: connection-oriented, **bidirectional** byte stream between client and server
- Supports **UDP**: connectionless, **unidirectional** datagram stream
- Current transport layer: **TCP/IP sockets** (other alternatives may be added in future)
- Channels are **configured by an integrator** via deployment information (network endpoint, protocol selection)
- API is **static** — no dynamic protocol negotiation

### IEEE 1722 RDS (§21.2)
- API supports:
  - **Consumer** applications: read datagrams from an IEEE 1722 stream
  - **Producer** applications: write datagrams to an IEEE 1722 stream
- IEEE 1722 streams are identified by a **stream ID**; a stream represents a virtual connection between producer and consumer
- Streams are **statically configured** — stream IDs and destination MAC addresses are fixed in deployment configuration
- Transport layer: **data-link-layer sockets** (not IP-layer)
- Other data-link-layer protocols may be added in future

### Safety Note
- RDS does **not** provide protection of exchanged data (no E2E).
- For safety-critical applications, the application developer must perform a **safety analysis** to identify relevant communication faults for the stream data.
- Application-layer E2E or other protection mechanisms must be implemented by the application itself if required.

## Rationale & Design Notes
RDS exists because [[exp-pd-communication-management|Communication Management]]'s service-oriented model (with serialisation, service discovery, and method/event/field abstractions) is unnecessarily complex and introduces latency for high-bandwidth, continuous data streams such as camera feeds or raw radar data. RDS provides a lean, direct byte-stream interface for scenarios where the application manages its own data format and protocol.

The choice to support both IP-based (network layer) and IEEE 1722 (data-link layer) reflects the dual needs of ADAS systems:
- **IP-based** is suitable when the sensor/ECU is addressable via standard IP networking and the application needs flexible, configuration-driven endpoint management.
- **IEEE 1722** (AVTP) is the standard for audio/video streaming over AVB (Audio Video Bridging) Ethernet and provides deterministic, low-latency transmission needed for real-time sensor data fusion.

Delegating E2E protection to the application layer is consistent with RDS's role as a thin transport abstraction. The overhead of E2E (counter, CRC computation) is non-trivial for high-frequency sensor streams, and only the application knows the appropriate E2E profile and the tolerable overhead for its use case.

## Implementation Notes for C++
- Both IP-based and IEEE 1722 RDS interfaces are in the `ara::rds` namespace.
- Channel configuration is deployment-time (integrator-provided); the application only reads from / writes to the channel.
- For IEEE 1722, applications must know their stream ID at configuration time.

## Open Points / TBDs
- Additional transport protocols (beyond TCP/IP sockets) may be added in future releases for IP-based RDS.
- Additional data-link-layer protocols may be added beyond IEEE 1722 in future releases.

## Cross-References
- **Source:** AUTOSAR_AP_EXP_PlatformDesign R25-11, §21
- **Related specs:**
  - AUTOSAR_AP_SWS_RawDataStream — normative RDS specification
  - IEEE 1722 (AVTP) — IEEE standard for audio/video transport over Ethernet
  - AUTOSAR_FO_PRS_E2EProtocol [14] — for application-layer E2E protection when needed
- **Implements:** N/A
- **ARXML:** N/A
