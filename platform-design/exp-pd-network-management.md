---
title: "Network Management"
slug: "exp-pd-network-management"
doc_source: "AUTOSAR_AP_EXP_PlatformDesign"
doc_version: "R25-11"
doc_type: "EXP"
page_range: "59-61"
section_ids: ["12", "12.1", "12.2"]
cluster: "PlatformDesign"
tags: ["Network-Management", "UdpNM", "NM-algorithm", "partial-network", "VLAN", "sleep-mode", "bus-sleep", "State-Management", "FunctionGroup", "Ethernet", "IEEE-802.3"]
related: ["exp-pd-state-management", "exp-pd-architecture-overview", "exp-pd-operating-system"]
depends_on: ["exp-pd-state-management"]
implements: []
arxml_refs: []
uml_artifacts: [{"figure": "Figure 12.1", "description": "Overview NM architecture", "extraction_method": "pending_vision"}]
status: "extracted"
extraction_date: "2026-02-28"
confidence: "medium"
notes: "Source notes that architecture chapter 12 does not yet fully reflect the final design at time of publication."
---

# Network Management

## Purpose
Network Management (NM) coordinates the transition of ECUs and their network nodes between normal operation and bus-sleep mode. It uses a decentralised algorithm based on periodic NM messages exchanged among all nodes in a network cluster, enabling cooperative sleep/wake management without a central coordinator. In AP, NM is controlled via [[exp-pd-state-management|State Management]] and operates independently of the underlying communication media.

## Scope & Boundaries
Covers the NM algorithm overview (§12.1) and the AP NM architecture (§12.2). The specification is media-independent; currently only Ethernet MAC (IEEE 802.3) is considered for the data-link layer. Partial Network (PN) management is also covered. Note that the source explicitly states the architecture in this chapter does not yet fully reflect the final design.

## Key Concepts
| Term | Definition |
|------|------------|
| **Network Management (NM)** | AP Service FC coordinating normal-operation/sleep mode transitions of network nodes |
| **NM-cluster** | The set of nodes that exchange NM messages and jointly decide on sleep/wake state |
| **NM message** | Periodic multicast message sent by a node to signal it wants the cluster to remain awake |
| **Bus-sleep mode** | Low-power state entered by a node when no NM messages are received for a configured timeout |
| **Partial Network (PN)** | A subset of the NM cluster that can independently wake/sleep; NM messages may carry PN request bits |
| **Network Handle** | An identifier for a specific network (VLAN, physical channel) within the NM |
| **UdpNM** | AUTOSAR Network Management Protocol over UDP — the NM protocol used in AP |
| **State Management (SM)** | FC that controls NM via a service interface; partial network management is coordinated through SM's FunctionGroup States |

## Architecture
Figure 12.1 (pending vision extraction) shows the NM overview. NM is implemented as an **Adaptive Platform Service** (service-based FC) and is controlled by [[exp-pd-state-management|State Management]]. The control of partial networks must be coordinated with the set of relevant applications via the FunctionGroup State of EM (as controlled by SM).

NM exposes a **service interface to State Management** for requesting and releasing networks and querying their current state. NM coordinates requests from multiple `Network Handles` (representing different VLANs or physical channels) and provides an aggregated machine-level network request over the network.

The architecture is kept **bus-independent** at the AP specification level, though currently only Ethernet (IEEE 802.3) is considered at the data-link layer.

## Requirements
| Req ID | Requirement | Rationale |
|--------|-------------|-----------|
| — | NM algorithm must be decentralised | No single point of failure; each node decides independently based on received messages |
| — | NM must be controlled via State Management | Partial network management must be coordinated with application state via FunctionGroups |
| — | NM architecture must be bus-independent | Future extensibility to non-Ethernet data-link layers |
| — | NM must support Partial Networks | Allows sub-groups of ECUs to enter sleep while others remain active |

## API / Interface
| Element | Kind | Description |
|---------|------|-------------|
| NM service interface (to SM) | Service | SM uses this to request network activation/deactivation and query network state |
| Network Handle | Identifier | References a specific network (VLAN or physical channel) managed by NM |

## Behavior & Constraints

### NM Algorithm (§12.1)
The AUTOSAR NM algorithm is **decentralised**:
- Every node acts independently based only on received NM messages.
- NM messages are sent **periodically** and received by all nodes via multicast.
- **Staying awake:** Reception of NM messages from any node signals that the cluster should stay awake. A node that wants to keep the cluster awake continues transmitting NM messages.
- **Going to sleep:** A node ready to sleep **stops sending** NM messages. As long as NM messages from other nodes are received, sleep is postponed.
- **Sleep transition:** When a configurable timer elapses without any NM messages being received, every node transitions to sleep mode.
- **Wake-up:** Any node needing bus communication can restart NM message transmission to wake the cluster.

### Architecture (§12.2)
- NM's **main purpose** is to coordinate transitions between normal operation and bus-sleep mode for underlying networks (Partial Networks, VLANs, or physical channels) using internally coordinated state machines.
- NM provides a **service interface to SM** for requesting/releasing networks and querying their state.
- NM coordinates requests from different **Network Handles** and produces an aggregated machine-level network request across the network.
- **Partial Network (PN) support:** NM messages can carry PN request bits. A node can ignore NM messages that do not request any PN relevant to it, enabling the node (or parts of it) to enter sleep while communication continues in other Partial Networks.

## Rationale & Design Notes
The decentralised NM algorithm is well-established in AUTOSAR (originally from CAN-based NM) and its adaptation to Ethernet (UdpNM) follows the same principles. The decentralised design is inherently robust: there is no network master whose failure would prevent sleep/wake coordination.

Integrating NM control with State Management (via FunctionGroup states) is a natural fit: entering and leaving sleep modes is a system state transition that must be coordinated with application lifecycles. SM can ensure that all relevant applications have cleanly shut down before requesting network sleep, and can restart them after network wake-up.

The Partial Network feature is particularly valuable for power management in complex vehicle architectures where different sub-systems have very different usage patterns (e.g., an ADAS system that should sleep when the vehicle is parked but the entertainment system remains active).

## Implementation Notes for C++
Not specified in source.

## Open Points / TBDs
- The source notes that the contents of §12 do not yet fully reflect the final architectural design.

## Cross-References
- **Source:** AUTOSAR_AP_EXP_PlatformDesign R25-11, §12
- **Related specs:**
  - AUTOSAR_AP_SWS_NetworkManagement — normative NM specification for AP
  - AUTOSAR_AP_SWS_StateManagement [9] — SM interface for network control
  - IEEE 802.3 — Ethernet data-link layer
- **Implements:** N/A
- **ARXML:** N/A
