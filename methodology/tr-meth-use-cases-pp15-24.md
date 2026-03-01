---
title: "Use Cases for the Adaptive Platform — High Level Architecture"
slug: "tr-meth-use-cases-pp15-24"
doc_source: "AUTOSAR_AP_TR_Methodology"
doc_version: "R25-11"
doc_type: "TR"
page_range: "15-24"
section_ids: ["2", "2.1", "2.1.1", "2.1.2"]
cluster: "Methodology"
tags: ["use-cases", "high-level-architecture", "vehicle-software-architecture", "vehicle-hardware-architecture", "function-architecture", "abstract-platform-specification", "sub-system", "top-down", "bottom-up", "AP-SWC", "CP-SWC", "service-oriented", "signal-based", "SOME/IP", "machine", "ECU-instance"]
related: ["tr-meth-introduction", "tr-meth-use-cases-pp25-34"]
depends_on: []
implements: []
arxml_refs: []
uml_artifacts:
  - figure: "Figure 2.1"
    caption: "Adaptive Methodology — overview of main methodology areas"
    extraction_method: "pending_vision"
  - figure: "Figure 2.2"
    caption: "High Level Architecture — tasks and work products overview"
    extraction_method: "pending_vision"
  - figure: "Figure 2.3"
    caption: "From the Function Architecture to a Vehicle Software Architecture"
    extraction_method: "pending_vision"
  - figure: "Figure 2.4"
    caption: "Extract sub-systems from Vehicle Software Architecture"
    extraction_method: "pending_vision"
  - figure: "Figure 2.5"
    caption: "Specify software clusters for sub-systems"
    extraction_method: "pending_vision"
  - figure: "Figure 2.6"
    caption: "Map software entities from Vehicle Software Architecture to ECU-Instances or Machines"
    extraction_method: "pending_vision"
status: "extracted"
extraction_date: "2026-02-28"
confidence: "high"
notes: "Contains the opening of Section 2 (use case domains, variant handling, overall methodology overview) and all of Section 2.1 covering High Level Architecture including sub-system derivation."
---

# Use Cases for the Adaptive Platform — High Level Architecture

## Purpose

This section introduces the overall use-case structure for the AUTOSAR Adaptive Platform methodology and describes the first major use case: **Define High Level Architecture**. The High Level Architecture spans the entire vehicle E/E system and serves as the starting point for all subsequent design and integration activities.

## Scope & Boundaries

Section 2 describes the main use cases for building a system based on the AUTOSAR Adaptive Platform, structured by the five development domains (Analysis; Architecture and Design; System Development; Software Development; Integration and Deployment). This chunk covers:

- The top-level domains of development (TR_AMETH_00200)
- How Classic Platform methodology specifications also apply to AP (TR_AMETH_00204)
- Variant handling on the AP (TR_AMETH_00251)
- Use Case 2.1: System — High Level Architecture, including:
  - 2.1.1 Overall System View (Function Architecture, Abstract Platform Specification, Vehicle Software Architecture, Vehicle Hardware Architecture)
  - 2.1.2 Derive Sub-Systems

## Key Concepts

| Term | Definition |
|------|------------|
| High Level Architecture | The top-level deliverable covering vehicle functions, features, and requirements on an abstract, platform-spanning level. Consists of Function Architecture, Abstract Platform Specification, Vehicle Software Architecture, and Vehicle Hardware Architecture. |
| Function Architecture | A vehicle-level model of vehicle functions and their interfaces, independent of implementation platform. Consists of function networks representing functionalities needed to execute particular vehicle functions. |
| Abstract Platform Specification | A platform-independent component model for vehicle functions and their interaction. Identifies abstract SWCs, abstract PortInterfaces, and connections, disregarding future AP/CP/non-AUTOSAR assignment. |
| Vehicle Software Architecture | A dedicated view of all AUTOSAR software entities (AP SWCs, CP SWCs, compositions) and their communication relations within the vehicle E/E system. |
| Vehicle Hardware Architecture | Specification of all ECUs and the communication infrastructure for a vehicle, including Machines (AP), ECU-Instances (CP), and interconnecting communication infrastructure. |
| Sub-system | A reduced part of the overall technical system emphasizing specific aspects. May be pure AP, pure CP, or a mixed AP/CP view. |
| AP SWC | An AUTOSAR software component of the Adaptive Platform, communicating via service-oriented interfaces. |
| CP SWC | An AUTOSAR software component of the Classic Platform, communicating via signal-based interfaces. |
| Service Topology Description | Specification of service interfaces, technology-specific service instances, and their allocation to Machines or ECU-Instances. |
| Abstract Port Interface | A platform-independent interface specifying commands, indications, and attributes that are later concretized as AP methods/events/fields or CP client-server/sender-receiver elements. |
| Software Cluster | A mandatory (for AP) grouping of SWCs that take part in building executables deployed on a specific Machine. Optional for CP. |

## Architecture

**Overall methodology flow** (Figure 2.1): The Adaptive Methodology spans from High Level Architecture through System Design, Service Interface Design, Application Design, Adaptive Software Implementation, and Software Cluster Integration/Packaging.

**High Level Architecture** (Figure 2.2) is produced by the task `Define High Level Architecture`, which aggregates four contributing sub-tasks:
- `Develop Function Architecture` → produces `Function Architecture` artifact
- `Develop Abstract Platform Specification` → produces `Abstract Platform Specification` artifact
- `Develop Vehicle Software Architecture` → produces `Vehicle Software Architecture` artifact
- `Develop Vehicle Hardware Architecture` → produces `Vehicle Hardware Architecture` artifact

These four artifacts contribute to the `High Level Architecture` deliverable, which in turn is consumed by `Define System Topology` and `Identify Software Cluster`.

**From Function Architecture to Vehicle Software Architecture** (Figure 2.3):
```
Function Architecture
  └── abstract SWCs (Abstract Platform Specification)
        └── Vehicle Software Architecture
              ├── Adaptive SWCs (service-oriented communication)
              ├── Classic SWCs (signal-based communication)
              ├── AP↔CP via SOME/IP or signal/service translation
              └── Non-AUTOSAR SWCs (external communication)
```

**Sub-system derivation** (Figure 2.4): The Vehicle Software Architecture can be decomposed into:
- **AP View**: pure Adaptive Platform sub-system
- **AP/CP Mixed View**: mixed sub-system
- **CP VFB View**: pure Classic Platform sub-system

**Software cluster allocation** (Figures 2.5, 2.6):
- AP SWCs are grouped into Software Clusters (mandatory), each linked to one or more executables, deployed to a specific Machine.
- CP SWCs may optionally be grouped into software clusters deployed to ECU-Instances.
- The final mapping allocates software clusters to HW entities (Machines or ECU-Instances) in the Vehicle Hardware Architecture.

**Vehicle Hardware Architecture** topology consists of:
- Nodes: physical or virtual ECU-HW hosting CP ECU-Instances and/or AP Machines
- Connectors: CAN (signal-based), Ethernet (service-oriented via SOME/IP), Ethernet VLAN for signal/service translation, over-the-air links

## Requirements

| Req ID | Requirement | Rationale |
|--------|-------------|-----------|
| TR_AMETH_00200 | The AP methodology shall be structured by five development domains: Analysis; Architecture and Design; System Development; Software Development; Integration and Deployment. | Provides a clear organizational framework for the methodology, analogous to CP methodology domains. |
| TR_AMETH_00204 | Classic Platform methodology specifications for Develop the System and Two-phase development approach shall also apply to the Adaptive Platform (by following their general meanings), with extensions for Vehicle Software Architecture, Machines, and Machine-to-ECU-HW mappings. | Avoids redundant specification by reusing proven CP methodology concepts where they remain valid for AP. |
| TR_AMETH_00001 | Identify Abstract Port Interfaces: this optional activity specifies capabilities of PortInterfaces required for Abstract Platform Specification communication endpoints, using commands, indications, and attributes as abstracted forms of AP/CP interface elements. Not present in bottom-up approach. | Enables platform-independent interface design before committing to AP vs. CP implementation. |
| TR_AMETH_00201 | Develop a Function Architecture: an E/E system architect evaluates and specifies vehicle functions, features, and requirements. The Function Architecture consists of vehicle functions with interfaces and connections, with function blocks that may be realized in software or hardware. Optional in bottom-up approach. | Provides the starting point for top-down system decomposition. |
| TR_AMETH_00202 | Develop a Vehicle Software Architecture: a software architect derives a Vehicle Software Architecture from Function Architecture and/or Abstract Platform Specification. Covers AP SWCs, CP SWCs, compositions, and all intra-system and external communication. Optional in bottom-up approach. | Provides a complete AUTOSAR-level view of the vehicle software, needed before sub-system decomposition. |
| TR_AMETH_00203 | Derive Sub-Systems: sub-systems may be pure CP, pure AP, or mixed. Sub-systems scope by function, technology, or logistics. PortInterface descriptions are required at sub-system communication boundaries. This activity is optional. | Enables modular development by allowing different teams/suppliers to work on isolated sub-systems. |

## API / Interface

Not specified in source.

## Behavior & Constraints

- In a **top-down** approach, High Level Architecture activities start with Function Architecture and/or Abstract Platform Specification, then proceed to Vehicle Software Architecture and Vehicle Hardware Architecture.
- In a **bottom-up** approach, Vehicle Software Architecture is optional and may be aggregated from independently created CP and/or AP sub-systems.
- The activity `Identify Abstract Port Interfaces` (TR_AMETH_00001) is **optional** and does not appear in a bottom-up approach.
- For AP, grouping SWCs into Software Clusters is **mandatory** (required to build executables for a Machine). For CP, it is optional.
- At sub-system communication boundaries, PortInterface descriptions are required at least for the ports interfacing to other sub-systems.
- Non-AUTOSAR software is explicitly out of scope for Vehicle Software Architecture; it is handled via "external communication" with compatible bus-level messages.

## Rationale & Design Notes

**Why four separate architecture views?**
The separation into Function Architecture, Abstract Platform Specification, Vehicle Software Architecture, and Vehicle Hardware Architecture reflects a deliberate decoupling of concerns:
- Function Architecture abstracts away implementation entirely — it describes "what" the vehicle shall do, not "how."
- Abstract Platform Specification adds a platform-independent component structure — it answers "how are functions structured?" without committing to AP or CP.
- Vehicle Software Architecture commits to AUTOSAR platforms — it answers "which components run on AP and which on CP?"
- Vehicle Hardware Architecture commits to hardware — it answers "which ECU-HW hosts which software?"

This layered approach is valuable in OEM/supplier collaboration: the OEM may define Function Architecture and Vehicle Software Architecture while leaving Machine-level design to Tier 1 suppliers.

**Why is the AP/CP mixed-system scenario explicitly addressed?**
Modern vehicles are expected to have a hybrid ECU landscape for many years, with safety-critical functions remaining on CP while new, update-driven features (e.g., ADAS, infotainment) migrate to AP. The methodology must provide clear guidance on how these two worlds communicate and how their architectures relate.

**Two-phase development (OEM/Supplier collaboration):**
The CP methodology's two-phase development model (TR_METH_01047) applies to AP as well. This separates the "what is required" phase (OEM-driven) from the "how it is implemented" phase (Tier 1/supplier-driven). The Vehicle Software Architecture and Vehicle Hardware Architecture are typically OEM responsibilities, while Machine Design and Software Cluster Integration are Tier 1 responsibilities.

## Implementation Notes for C++

Not specified in source.

## Open Points / TBDs

- The Abstract Platform Specification ([8] Specification of Abstract Platform) uses abstract PortInterfaces whose mapping to concrete AP/CP interfaces is an ongoing modeling activity.
- The degree to which Vehicle Software Architecture is mandatory in bottom-up projects is left to project discretion.

## Cross-References

- **Source:** AUTOSAR_AP_TR_Methodology R25-11, §2, §2.1, §2.1.1, §2.1.2 (pp. 15–24)
- **Related specs:**
  - [1] AUTOSAR Classic Platform Methodology (TR_METH_01046, TR_METH_01047, TR_METH_01048, TR_METH_01049)
  - [5] AUTOSAR Manifest Specification
  - [6] Explanation of Adaptive Platform Software Architecture
  - [7] Layered Software Architecture (CP)
  - [8] Specification of Abstract Platform
  - [9] System Template
- **Implements:** TR_AMETH_00200, TR_AMETH_00204, TR_AMETH_00251, TR_AMETH_00001, TR_AMETH_00201, TR_AMETH_00202, TR_AMETH_00203
- **ARXML:** Function Architecture (non-AUTOSAR + ARXML), Abstract Platform Specification (ARXML), Vehicle Software Architecture (ARXML), Vehicle Hardware Architecture (ARXML + non-AUTOSAR)
