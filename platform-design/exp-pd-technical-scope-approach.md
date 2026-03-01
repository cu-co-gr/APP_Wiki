---
title: "Technical Scope and Approach"
slug: "exp-pd-technical-scope-approach"
doc_source: "AUTOSAR_AP_EXP_PlatformDesign"
doc_version: "R25-11"
doc_type: "EXP"
page_range: "13-18"
section_ids: ["3"]
cluster: "PlatformDesign"
tags: ["AUTOSAR-AP", "SOA", "C++", "heterogeneous-computing", "Ethernet", "manycore", "safety", "security", "planned-dynamics", "agile", "OTA", "Classic-Platform"]
related: ["exp-pd-architecture-overview"]
depends_on: []
implements: []
arxml_refs: []
uml_artifacts: [{"figure": "Figure 3.1", "description": "Exemplary deployment of different platforms", "extraction_method": "pending_vision"}, {"figure": "Figure 3.2", "description": "Exemplary interactions of AP and CP", "extraction_method": "pending_vision"}]
status: "extracted"
extraction_date: "2026-02-28"
confidence: "high"
notes: ""
---

# Technical Scope and Approach

## Purpose
This section explains why the AUTOSAR Adaptive Platform (AP) was created, what technology trends drove its design, and what fundamental characteristics distinguish it from the Classic Platform (CP). It establishes the conceptual foundation that shapes every subsequent architectural decision in AP.

## Scope & Boundaries
Covers the motivation for AP (§3.1), the two principal technology drivers — Ethernet and advanced processors (§3.2), the seven defining characteristics of AP (§3.3), integration with CP and non-AUTOSAR ECUs (§3.4), and the scope of the AP specification itself (§3.5). Does not cover concrete functional cluster design; that is addressed in sections 4 onward.

## Key Concepts
| Term | Definition |
|------|------------|
| **Adaptive Platform (AP)** | AUTOSAR's second software platform targeting high-performance computing ECUs with flexible, service-oriented software |
| **Classic Platform (CP)** | AUTOSAR's original platform for deeply-embedded, signal-based ECUs |
| **SOA** | Service-Oriented Architecture — applications communicate by offering or consuming services, transparently across local and remote boundaries |
| **ARA** | AUTOSAR Runtime for Adaptive Applications — the standardised C++ API surface exposed to Adaptive Applications |
| **Heterogeneous computing** | Use of mixed computing resources (manycore CPUs, GPGPU, FPGA, dedicated accelerators) to achieve high performance-per-watt |
| **Planned dynamics** | Deliberate restriction of dynamic behaviour at integration time to bound risk and enable safety qualification |
| **PSE51** | POSIX single-process profile (IEEE 1003.13) — the OS API subset available to Adaptive Applications |
| **OTA** | Over-The-Air software update — a key capability enabled by AP's flexible deployment model |
| **Pollack's Rule** | Empirical rule that processor performance scales with the square root of complexity at fixed frequency, motivating parallel multi-core designs |
| **NoC** | Network-on-Chip — high-speed intra-chip interconnect enabling fast communication among many cores |

## Architecture
AP sits alongside CP in the vehicle network rather than replacing it. The two platforms interoperate via shared protocols such as SOME/IP. Figure 3.1 (pending vision extraction) illustrates a typical mixed deployment; Figure 3.2 shows AP–CP interaction patterns. AP machines communicate with each other, with CP ECUs, and with external backend infrastructure. Applications on AP run on top of [[exp-pd-architecture-overview|ARA]] and are isolated from low-level OS details.

## Requirements
| Req ID | Requirement | Rationale |
|--------|-------------|-----------|
| — | AP must support high-performance computing with manycore, GPGPU, FPGA | Classical MCU-based CP cannot scale to automated driving workloads |
| — | AP must support Ethernet as primary interconnect | Bandwidth demands of sensor fusion and V2X exceed CAN/FlexRay capacity |
| — | AP must provide OTA software update | Evolving external systems and improved functionality require in-service updates |
| — | AP must support C++ as primary application language | C++ is the industry choice for performance-critical complex algorithms |
| — | AP must allow limiting dynamic behaviour for safety qualification | Uncontrolled dynamism is incompatible with ISO 26262 ASIL certification |

## API / Interface
| Element | Kind | Description |
|---------|------|-------------|
| ARA | C++ API surface | All Adaptive Applications interact with the platform exclusively through ARA |
| PSE51 | OS API | Restricted POSIX profile available to AA processes |

## Behavior & Constraints
- AP supports **incremental deployment**: resources and communication paths are managed dynamically to enable short iteration cycles.
- For production, the system integrator can **limit dynamic behaviour** through constraints in the Execution manifest. Examples include: pre-determined service discovery, memory allocation only at startup, fixed CPU-core assignment, and authenticated-code-only execution.
- AP does not replace CP; both coexist in the same vehicle and communicate via shared protocols (e.g., SOME/IP).
- Non-standard interfaces may be used by Functional Clusters internally, provided they do not conflict with standard AP functionality or safety/security requirements.

## Rationale & Design Notes
**Why C++?** C++ is the dominant language for novel algorithm development (e.g., neural networks for perception) and brings a rich ecosystem of libraries and tooling. Adopting it reduces adaptation time and improves developer productivity.

**Why SOA?** SOA decouples service providers from consumers, enabling transparent communication regardless of whether a service is local or remote. This inherent distribution supports parallel processing and scales naturally with manycore heterogeneous hardware.

**Why reuse existing standards?** Re-inventing interfaces already covered by open standards (POSIX, C++ STL, SOME/IP, DDS, IEEE 802.1AS, etc.) would fragment the ecosystem and increase development cost. AP therefore profiles and adapts existing standards rather than creating proprietary alternatives wherever possible.

**Why planned dynamics?** Full dynamism (arbitrary runtime allocation, unlimited service discovery) makes formal safety analysis intractable. AP's architecture allows an integrator to progressively remove dynamic capabilities for production builds while preserving flexibility during development — a balance between agility and certifiability.

**Technology driver — Ethernet:** Higher bandwidth, switched topology, point-to-point capability, and existing ecosystem (TCP/IP stack, TLS, IPSec) make Ethernet the natural choice for AP's primary interconnect.

**Technology driver — Processors:** Pollack's Rule prevents frequency scaling; performance must come from parallelism. Manycore + heterogeneous computing (GPGPU, FPGA, accelerators) offers the required performance-per-watt. NoC interconnects make intra-chip communication orders of magnitude faster than inter-ECU buses, further enabling distributed-computing patterns within a single SoC.

## Implementation Notes for C++
Not specified in source.

## Open Points / TBDs
Not specified in source.

## Cross-References
- **Source:** AUTOSAR_AP_EXP_PlatformDesign R25-11, §3
- **Related specs:**
  - AUTOSAR_AP_EXP_SWArchitecture — detailed internal AP architecture
  - AUTOSAR_AP_TR_Methodology — adaptive development methodology
- **Implements:** N/A
- **ARXML:** N/A
