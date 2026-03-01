---
title: "Operating System"
slug: "exp-pd-operating-system"
doc_source: "AUTOSAR_AP_EXP_PlatformDesign"
doc_version: "R25-11"
doc_type: "EXP"
page_range: "34-36"
section_ids: ["5", "5.1", "5.2", "5.3", "5.4", "5.5", "5.6", "5.7"]
cluster: "PlatformDesign"
tags: ["OS", "POSIX", "PSE51", "scheduling", "SCHED_FIFO", "SCHED_RR", "memory-management", "resource-control", "Ethernet", "TCP/IP", "VLAN", "IPSec", "freedom-from-interference"]
related: ["exp-pd-architecture-overview", "exp-pd-execution-management"]
depends_on: []
implements: []
arxml_refs: []
uml_artifacts: []
status: "extracted"
extraction_date: "2026-02-28"
confidence: "high"
notes: ""
---

# Operating System

## Purpose
The Operating System (OS) functional area defines the execution context and OS Interface (OSI) that the AUTOSAR Adaptive Platform requires from the underlying OS. The AP does not specify a new OS; instead, it profiles an existing POSIX-compliant OS (such as Linux) to provide multi-process, multi-threaded execution with defined scheduling, memory isolation, resource control, and networking capabilities for Adaptive Applications.

## Scope & Boundaries
Covers the OS role in AP (§5.1), the POSIX/PSE51 requirement (§5.2), scheduling policies (§5.3), memory management (§5.4), resource control (§5.5), device management (§5.6), and networking (§5.7). Does not specify which OS implementation to use — that is implementation-defined. The internals of AP (process creation APIs used by Execution Management) are also implementation-defined and not part of ARA.

## Key Concepts
| Term | Definition |
|------|------------|
| **OSI** | OS Interface — the standardised API subset that AP defines for Adaptive Applications to use |
| **PSE51** | IEEE 1003.13 single-process POSIX profile — the OS API subset mandatory for Adaptive Applications |
| **SCHED_FIFO** | POSIX first-in, first-out real-time scheduling policy |
| **SCHED_RR** | POSIX round-robin real-time scheduling policy |
| **SCHED_DEADLINE** | Linux-specific deadline scheduling policy (allowed but non-portable) |
| **Freedom from interference** | Property ensuring that a misbehaving process cannot disrupt other processes; achieved through memory isolation and resource control |
| **ResourceGroup** | OS construct that groups processes and enforces resource limits (CPU time, memory) |
| **ARA** | AUTOSAR Runtime for Adaptive Applications — OS-level interfaces for AA are a subset of ARA |

## Architecture
The OS sits at the foundation of AP, below all Functional Clusters and Adaptive Applications. [[exp-pd-execution-management|Execution Management]] uses OS-level primitives (not part of ARA) to create processes and configure scheduling. AAs use only PSE51 (via the OSI, which is part of ARA) plus the C++ Standard Library. Functional Clusters may use any OS service available on the platform. The networking stack (TCP/IP, UDP/IP) is expected to be provided by the OS and is consumed transparently by [[exp-pd-communication-management|Communication Management]].

## Requirements
| Req ID | Requirement | Rationale |
|--------|-------------|-----------|
| — | AP OS must provide multi-process POSIX capability | Process isolation enables freedom from interference between applications |
| — | Adaptive Applications must use only PSE51 as OS interface | Portability across any POSIX-compliant OS and isolation guarantee |
| — | Standard scheduling must include SCHED_FIFO and SCHED_RR | These are defined by POSIX; AP does not mandate other policies to preserve portability |
| — | OS must support resource control (ResourceGroups) | Prevents a misbehaving application from consuming more CPU or memory than allowed |
| — | OS must provide TCP/IP and UDP/IP networking stack | Ethernet-based communication is the primary inter-machine mechanism |

## API / Interface
| Element | Kind | Description |
|---------|------|-------------|
| PSE51 (C) | C API | POSIX single-process profile — the ARA OS interface for AA |
| C++ Standard Library | C++ API | Threading, containers, algorithms — available to AA as part of ARA |
| POSIX (full) | C API | Available to FC implementations; not restricted to PSE51 |

## Behavior & Constraints

### POSIX / PSE51
- AAs are restricted to PSE51; if more features are needed, they must come from the POSIX standard (not newly invented).
- Adaptive Platform Foundation and Services implementations may freely use additional POSIX calls.

### Scheduling
- Standard scheduling policies: **SCHED_FIFO** and **SCHED_RR** (POSIX-defined).
- Other policies (e.g., **SCHED_DEADLINE**, OS-specific) are permitted but may reduce portability across AP implementations.

### Memory Management
- Each process runs in an independent address space, separated and protected from other processes.
- Two instances of the same executable run in different address spaces: they share the same entry point and code (and initial data values), but data occupies different physical memory pages.
- This multi-process memory model is the primary mechanism for **freedom from interference**.

### Resource Control
- The OS groups every process into a **ResourceGroup**.
- Each ResourceGroup defines resource limits: CPU time and memory.
- A process cannot exceed the limits of its ResourceGroup, preventing a misbehaving AA from starving other applications.

### Device Management
- Device management is largely OS-specific and intentionally left open.
- AP Foundation favours the creation of services to expose system functionalities.
- Concrete device driver APIs are not currently planned for standardisation; higher-level functionality may be standardised through Adaptive Platform Services.

### Networking
- Primary inter-machine interconnect is **Ethernet**; TCP/IP and UDP/IP protocols are clearly prescribed.
- The OS must provide the networking stack; AAs benefit from it transparently through Communication Management.
- Additional features: **VLAN**, **IPSec**, and other secure communication mechanisms are available as part of AP Foundation.

## Rationale & Design Notes
The decision to profile an existing POSIX OS rather than define a new one is consistent with AP's broader strategy of reusing existing standards (§3.3.4). POSIX-compliant OSes (Linux, QNX, etc.) already have mature tool chains, debugging infrastructure, and security hardening — re-inventing this would be costly and delay ecosystem adoption.

Restricting AAs to PSE51 rather than the full POSIX API is a deliberate trade-off: the restriction enables portability (an AA written for one AP implementation can run on any other) and allows the platform to enforce isolation without AA code circumventing OS-level protections via direct IPC or unrestricted thread management.

The ResourceGroup concept maps to well-known OS mechanisms (Linux cgroups, QNX partition scheduling), allowing AP implementations to leverage existing OS resource management infrastructure.

## Implementation Notes for C++
- C++ Standard Library threading classes (e.g., `std::thread`) and native PSE51 threading (`pthread_*`) should not be mixed within AA code.
- Where PSE51 features are not covered by the C++ Standard Library (e.g., setting `SCHED_FIFO` policy), combined use of both interfaces may be necessary.

## Open Points / TBDs
Not specified in source.

## Cross-References
- **Source:** AUTOSAR_AP_EXP_PlatformDesign R25-11, §5
- **Related specs:**
  - IEEE 1003.13 (PSE51 POSIX profile)
  - AUTOSAR_AP_SWS_ExecutionManagement [6] — OS interaction for process lifecycle
- **Implements:** N/A
- **ARXML:** N/A
