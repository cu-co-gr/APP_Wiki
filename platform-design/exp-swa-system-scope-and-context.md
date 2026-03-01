---
title: "System Scope and Context of the AUTOSAR Adaptive Platform"
slug: "exp-swa-system-scope-and-context"
doc_source: "AUTOSAR_AP_EXP_SWArchitecture"
doc_version: "R25-11"
doc_type: "EXP"
page_range: "22-25"
section_ids: ["7"]
cluster: "PlatformDesign"
tags: ["system-context", "adaptive-application", "operating-system", "watchdog", "diagnostics", "backend", "TCP/IP", "DoIP", "ara-com", "classic-platform", "POSIX"]
related: ["exp-swa-overview-and-goals", "exp-swa-building-block-view-pp44-53"]
depends_on: []
implements: []
arxml_refs: []
uml_artifacts:
  - figure: "Figure 7.1 Overview of AUTOSAR Adaptive Platform and its context"
    extraction_method: "pending_vision"
  - figure: "Figure 7.2 Overview of AUTOSAR Adaptive Platform and external systems"
    extraction_method: "pending_vision"
status: "extracted"
extraction_date: "2026-02-28"
confidence: "high"
notes: ""
---

# System Scope and Context of the AUTOSAR Adaptive Platform

## Purpose
This section defines the system boundary of the AUTOSAR Adaptive Platform by identifying its communication partners. Three categories are covered: Adaptive Applications (users of the platform), Dependencies (components the platform relies upon), and External Systems (actors the platform communicates with via standard protocols).

## Scope & Boundaries
**Covers:** System context diagram, three categories of communication partners, description of each external system type and its communication mechanism.

**Does NOT cover:** Internal architecture of the platform (see §9 Building Block View). Detailed protocol specifications (see referenced PRS documents).

## Key Concepts
| Term | Definition |
|------|------------|
| **Adaptive Application** | Software built on top of the AUTOSAR Adaptive Platform, directly consuming interfaces provided by Functional Clusters. |
| **Middleware** | The conceptual role of the Adaptive Platform — it sits between the OS/hardware and Adaptive Applications. |
| **Crypto Provider** | External component providing cryptographic routine implementations and hash functions to the platform. |
| **Operating System** | The underlying OS (POSIX-based) that controls processes, threads, IPC, network interfaces, and storage. |
| **Watchdog** | Hardware/software component that supervises the Platform Health Management daemon; Platform Health Management in turn supervises all other processes. |
| **DoIP** | Diagnostics over IP — protocol used by Diagnostic Testers to access diagnostic services. |
| **ara::com** | The AUTOSAR Adaptive Platform's service-oriented communication API; used for inter-machine communication with both AP and Classic Platform instances. |

## Architecture
The AUTOSAR Adaptive Platform is conceptually a **middleware**. It sits between the Operating System/hardware layer and Adaptive Applications, providing services beyond those available from the OS alone.

**Communication partner categories:**

1. **Adaptive Application** — uses platform interfaces directly (§7.1)
2. **Dependencies** — components the platform uses (§7.2): Crypto Provider, Operating System, Watchdog
3. **External Systems** — systems the platform communicates with (§7.3)

The context diagram (Figure 7.1) shows the platform using:
- Multi-Process System Interface (aapInternal) — to the OS, for process control
- Single-Process POSIX API (aapInternal) — to the OS, for thread/IPC operations
- Non-volatile Storage (aapInternal) — to the OS filesystem
- TCP/IP Stack (aapInternal) — to the OS network stack
- Platform Health Management WatchdogInterface (aapNativeInterface) — to the hardware watchdog

## Requirements
Not specified in source.

## API / Interface
| Element | Kind | Description |
|---------|------|-------------|
| Multi-Process System Interface | aapInternal | Used by Execution Management to start, configure, and terminate OS-level processes |
| Single-Process POSIX API | aapInternal | POSIX PSE51 profile; used by OS Interface Functional Cluster |
| Non-volatile Storage | aapInternal | Filesystem access; used by Log and Trace, Persistency |
| TCP/IP Stack | aapInternal | IP networking; used by Communication Management, Log and Trace, Network Management |
| WatchdogInterface | aapNativeInterface (Platform Extension) | Hardware watchdog control; used by Platform Health Management |

## Behavior & Constraints

### 7.2 Dependencies

**Crypto Provider (§7.2.1)**
External component that provides implementations of cryptographic routines and hash functions to the platform. The Cryptography Functional Cluster acts as the platform-side interface to the Crypto Provider.

**Operating System (§7.2.2)**
The main dependency. Provides:
- Process and thread control
- Inter-process communication facilities
- Network interface access (TCP/IP)
- Non-volatile storage access

**Watchdog (§7.2.3)**
Controls the hardware watchdog of the machine. Platform Health Management interfaces to it via the WatchdogInterface platform extension.

### 7.3 External Systems

**Diagnostic Tester (§7.3.1)**
Physical or virtual device external to the Vehicle Network. Sends diagnostic requests (e.g., UDS requests) processed by Diagnostic Management, typically via Ethernet/DoIP.

**Backend (§7.3.2)**
Network node or gateway exchanging data with the AP via TCP/IP (public or private IP address). Examples: OEM cloud service, home network node, public internet node.

**AdHoc Endpoint (§7.3.3)**
Node communicating via wireless links (single-hop or multi-hop) within regional proximity (meters to hundreds of meters). Examples: roadside infrastructure, pedestrian devices (V2X).

**AUTOSAR Adaptive Platform (§7.3.4)**
Another AP instance. Communication occurs via ara::com over Ethernet. Example: Vehicle Update and Configuration Management distributing Software Packages to multiple AP instances in the same vehicle.

**AUTOSAR Classic Platform (§7.3.5)**
Classic Platform ECU communicating with the AP instance via ara::com over Ethernet. Example: a Classic Platform ECU bridges CAN bus controller signals to ara::com services.

**Third-Party Platform (§7.3.6)**
Non-AUTOSAR platform. AUTOSAR aims to enable service-oriented communication with third-party platforms; however, a gateway/protocol mapping function has not yet been fully specified.

**Data Repository (§7.3.7)**
External repository hosting data associated with platform-generated events — log events from Log and Trace, security events from Intrusion Detection System Manager. Located external to the AP instance.

## Rationale & Design Notes
The explicit categorization of Crypto Provider, OS, and Watchdog as "dependencies" rather than "external systems" reflects their special role: they are required by the platform for its own operation, whereas external systems interact with applications running on the platform.

The inclusion of the Classic Platform as an external system is architecturally significant. It positions the Adaptive Platform not as a replacement for Classic Platform but as a peer in a heterogeneous vehicle architecture. The ara::com interface over Ethernet serves as the bridge between these two worlds.

The Third-Party Platform entry, while currently underspecified (no gateway mapping defined), signals the AUTOSAR intent to eventually support open service-oriented communication across all vehicle computing nodes regardless of the underlying platform. This is consistent with the move toward Software-Defined Vehicles and open vehicle APIs.

The Data Repository pattern (for log and security event sinks) is deliberately external — storing platform event data externally decouples the platform from the data management concerns of specific OEM/Tier1 backends.

## Implementation Notes for C++
Not specified in source.

## Open Points / TBDs
- §7.3.6 Third-Party Platform: "a gateway function to map protocol data on both endpoints has not yet been specified" — this is a known gap.

## Cross-References
- **Source:** AUTOSAR_AP_EXP_SWArchitecture R25-11, §7
- **Related specs:** AUTOSAR_AP_SWS_CommunicationManagement (ara::com), AUTOSAR_FO_PRS_SOMEIPProtocol, AUTOSAR_FO_PRS_LogAndTraceProtocol, AUTOSAR_FO_PRS_IntrusionDetectionSystem
- **Implements:**
- **ARXML:**