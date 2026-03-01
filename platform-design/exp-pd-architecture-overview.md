---
title: "Architecture"
slug: "exp-pd-architecture-overview"
doc_source: "AUTOSAR_AP_EXP_PlatformDesign"
doc_version: "R25-11"
doc_type: "EXP"
page_range: "19-28"
section_ids: ["4", "4.1", "4.2", "4.3"]
cluster: "PlatformDesign"
tags: ["ARA", "Functional-Cluster", "POSIX", "PSE51", "SOA", "IPC", "Machine", "virtualization", "Library-based", "Service-based", "IFC", "methodology", "manifest"]
related: ["exp-pd-manifest-design", "exp-pd-execution-management", "exp-pd-state-management", "exp-pd-communication-management", "exp-pd-operating-system"]
depends_on: []
implements: []
arxml_refs: []
uml_artifacts: [{"figure": "Figure 4.1", "description": "AP architecture logical view", "extraction_method": "pending_vision"}, {"figure": "Figure 4.2", "description": "Supported protocols overview", "extraction_method": "pending_vision"}, {"figure": "Figure 4.3", "description": "Safety features overview", "extraction_method": "pending_vision"}, {"figure": "Figure 4.4", "description": "Security features overview", "extraction_method": "pending_vision"}, {"figure": "Figure 4.5", "description": "Applications within and on AP", "extraction_method": "pending_vision"}, {"figure": "Figure 4.6", "description": "AP development workflow", "extraction_method": "pending_vision"}]
status: "extracted"
extraction_date: "2026-02-28"
confidence: "high"
notes: "Covers logical view (4.1), physical view (4.2), methodology (4.3). Protocol/safety/security tables fully extracted."
---

# Architecture

## Purpose
This section defines the logical and physical architecture of the AUTOSAR Adaptive Platform. It establishes the concept of ARA (AUTOSAR Runtime for Adaptive Applications), describes how Functional Clusters are structured and interact, explains the Machine abstraction, and introduces the methodology and Manifest concepts that govern how AP software is developed and deployed.

## Scope & Boundaries
Covers the logical view (ARA, Functional Cluster taxonomy, protocols, safety/security features, language binding, application lifecycle, application interactions), the physical view (OS/process/thread model, library-based vs. service-based FC implementations, FC-to-FC interaction, Machine/hardware abstraction), and the methodology/Manifest overview. Detailed Manifest content is deferred to §4.4–4.8 (see [[exp-pd-manifest-design]]).

## Key Concepts
| Term | Definition |
|------|------------|
| **ARA** | AUTOSAR Runtime for Adaptive Applications — the full set of C++ APIs exposed to Adaptive Applications by Functional Clusters |
| **Adaptive Application (AA)** | Application software running on top of ARA; restricted to PSE51 for OS interaction |
| **Functional Cluster (FC)** | A module of the Adaptive Platform providing a defined service or foundational capability |
| **Adaptive Platform Foundation** | FCs providing fundamental platform capabilities (e.g., Execution Management, OS interface) — typically library-based |
| **Adaptive Platform Services** | FCs providing standard platform services accessible remotely — service-based |
| **Standard Application / Interfaces** | Applications or interfaces standardised by AP |
| **Vehicle Services** | FCs providing vehicle-level functionalities (e.g., Automotive API Gateway, Sensor Interfaces) |
| **PSE51** | Single-process POSIX profile (IEEE 1003.13) — the OS API subset mandatory for AA |
| **Machine** | The hardware abstraction on which a single AP instance runs; may be physical, fully virtualised, para-virtualised, or containerised |
| **IPC** | Inter-Process Communication — the OS-level mechanism used between processes; AAs may not use IPC directly, only via ARA |
| **IFC** | Inter-Functional-Cluster interface — describes what one FC exposes to other FCs (not part of ARA; introduced in AP R18-03) |
| **Library-based FC** | FC whose interface library is linked directly into the AA process; calls IPC internally |
| **Service-based FC** | FC implemented as a separate process reached via Communication Management; transparent for local or remote access |

## Architecture

### Logical View
Figure 4.1 (pending vision extraction) shows the layered structure: Adaptive Applications sit on top of ARA, which is composed of interfaces from Functional Clusters. Clusters are grouped into four categories:

1. **Adaptive Platform Foundation** — fundamental platform capabilities (EM, OS, PHM, Crypto, Persistency, etc.)
2. **Adaptive Platform Services** — standard services (DM, UCM, Log and Trace, NM, TS, etc.)
3. **Standard Application / Interfaces** — standardised AP applications
4. **Vehicle Services** — vehicle-level FCs (Automotive API Gateway, Sensor Interfaces)

Any AA can also provide services to other AAs via the same [[exp-pd-communication-management|Communication Management]] infrastructure.

### Supported Protocols (Table 4.1)
| Functional Cluster | Protocols |
|--------------------|-----------|
| Communication Management | SOME/IP (incl. service discovery), S2S Signal2Service, DDS (OMG), zero-copy IPC |
| Diagnostic Management | DoIP (ISO 13400-2), UDS (ISO 14229-1), SOVD (ASAM) |
| Intrusion Detection System Manager | IDS protocol |
| Sensor Interfaces | ISO 23150 |
| Network Management | UdpNM |
| Time Synchronization | gPTP (IEEE 802.1AS) + AUTOSAR TS Profile |
| Raw Data Stream | TCP/UDP for IPv4 and IPv6 |
| Log and Trace | DLT |

### Safety Features (Table 4.2)
| Functional Cluster | Safety Feature |
|--------------------|---------------|
| Communication Management | Safe E2E Communication |
| Execution Management | Trusted Platform, Resource Groups |
| Update and Configuration Management | Safe update |
| Persistency | Safe Storage |
| Time Synchronization | Safe Time |
| State Management | Coordination of Degradation |
| Platform Health Management | Alive/Deadline/Logical Supervision, Watchdog |
| Core | Exception-less API design |
| Safe Hardware Acceleration | Exception-less API design |

### Security Features (Table 4.3)
| Functional Cluster | Security Feature |
|--------------------|-----------------|
| Communication Management | SecOC, (D)TLS, IPSec, MACsec (IEEE 802.1AE) |
| Execution Management | Trusted Platform |
| Diagnostic Management | SecurityAccess (UDS 0x27), Authentication (UDS 0x29), SOVD authorization |
| Intrusion Detection System Manager | IDS monitoring and reporting |
| Update and Configuration Management | Secure update (confidentiality/authenticity/downgrade protection) |
| Persistency | Secure storage (confidentiality/authenticity) |
| Time Synchronization | Authenticated time synchronization |
| Cryptography | Certificate and key management, crypto primitives, TPM/HSM/TEE access |
| Log and Trace | Authenticated logging services |
| Firewall | Rule-based inbound message filtering |

### Language Binding
ARA language binding is based on **C**, and the **C++ Standard Library** is also available. Adaptive Applications are restricted to **PSE51** as their OS interface. C++ Standard Library threading (e.g., `std::thread`) and native PSE51 threading (`pthread_*`) should not be mixed; where PSE51 features are needed that C++ STL does not cover (e.g., setting thread scheduling policy), combined use may be necessary.

### Application Launch and Shutdown
Application lifecycles are managed by [[exp-pd-execution-management|Execution Management]] (EM). All FCs are themselves applications from EM's perspective and are launched the same way. [[exp-pd-state-management|State Management]] (SM) decides which applications start or terminate by commanding EM based on system design. SM must use only standard ARA interfaces to maintain portability.

### Application Interactions
PSE51 does not include IPC; AAs communicate exclusively via [[exp-pd-communication-management|Communication Management]] (CM), which provides Service-Oriented Communication transparently for both intra-machine and inter-machine scenarios.

### Physical View — OS, Processes, and Threads
- AP requires a **multi-process POSIX OS**.
- Each AA is an independent process with its own logical memory space. A single AA may contain multiple processes.
- FCs are typically implemented as one or more processes.
- All processes (AA and FC) are single-threaded or multi-threaded; AA processes are restricted to PSE51, FC processes may use any OS service.

### Library-based vs. Service-based FC
- **Library-based** (Adaptive Platform Foundation): interface library is linked into AA; calls IPC directly. Simpler and more efficient for local-only use.
- **Service-based** (Adaptive Platform Services): separate server process reached via CM; supports transparent local or remote access.
- An FC may also be realised as a pure library running in the AA process context (no IPC), provided it fulfils the FC's RS and SWS.

### FC-to-FC Interaction
FCs interact in implementation-specific ways. From AP R18-03, **IFC (Inter-Functional-Cluster) interfaces** formally describe what one FC exposes to another. IFC is not part of ARA and does not constitute formal requirements to AP implementations, but aids specification development and architectural understanding.

### Machine / Hardware
The Machine abstraction allows AP to run identically on a physical machine, a fully-virtualised VM, a para-virtualised OS, or an OS-level container. Only one AP instance runs per Machine. Multiple Machines may coexist on one hardware chip; conversely, multiple chips may form one Machine.

### Methodology and Manifest
Figure 4.6 (pending vision extraction) illustrates the adaptive development workflow. The AUTOSAR adaptive methodology standardises work products for describing services, applications, machines, and their configuration, and defines tasks for the exchange of design information. Detailed Manifest partitions are described in [[exp-pd-manifest-design]].

## Requirements
| Req ID | Requirement | Rationale |
|--------|-------------|-----------|
| — | AP OS must provide multi-process POSIX capability | Memory isolation between processes enables freedom from interference |
| — | AA processes must be restricted to PSE51 | Portability and freedom from interference between applications |
| — | SM must use only standard ARA interfaces | Portability of SM across different AP stack implementations |

## API / Interface
| Element | Kind | Description |
|---------|------|-------------|
| ARA | C++ API | The complete AUTOSAR Runtime for Adaptive Applications interface surface |
| PSE51 | C OS API | IEEE 1003.13 single-process POSIX profile — mandatory OS subset for AA |
| C++ Standard Library | C++ API | Available as part of ARA; threading classes should not be mixed with native PSE51 threading |
| IFC | Internal API | Inter-Functional-Cluster interfaces (Annex of respective FC SWS); not part of ARA |

## Behavior & Constraints
- Non-AA processes (FCs) are free to use any OS services.
- AA processes may not use IPC directly; all inter-application communication routes through CM.
- Non-standard interfaces used by FCs must not conflict with standard AP functionality and must conform to project safety/security requirements; their use should be kept minimal to preserve portability.
- The C++ Standard Library does not fully cover PSE51 (e.g., thread scheduling policy); combined use is permitted in those cases.

## Rationale & Design Notes
The separation of ARA from the underlying OS (PSE51 restriction) serves two goals simultaneously: portability of AA source code across any POSIX-compliant OS, and isolation enforced by the OS memory model. Functional Clusters in the Foundation layer are library-based because they are always local and benefit from simpler, lower-latency access. Services in the Services layer are service-based because they may be accessed from remote AP instances and must be discoverable. The Machine abstraction deliberately avoids coupling AP to any specific virtualisation technology, future-proofing the platform as hypervisor and container technologies evolve.

## Implementation Notes for C++
Not specified in source.

## Open Points / TBDs
- Figure 4.1 intentionally includes Functional Clusters not yet in the current release; further FCs may be added in future releases.

## Cross-References
- **Source:** AUTOSAR_AP_EXP_PlatformDesign R25-11, §4.1–4.3
- **Related specs:**
  - AUTOSAR_AP_EXP_SWArchitecture — detailed internal AP architecture [3]
  - The 4+1 View Model of Architecture [4]
  - AUTOSAR_AP_TPS_ManifestSpecification [5]
- **Implements:** N/A
- **ARXML:** N/A
