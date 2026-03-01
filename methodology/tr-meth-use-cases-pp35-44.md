---
title: "Use Cases for the Adaptive Platform — Service Interface Design and Application Design"
slug: "tr-meth-use-cases-pp35-44"
doc_source: "AUTOSAR_AP_TR_Methodology"
doc_version: "R25-11"
doc_type: "TR"
page_range: "35-44"
section_ids: ["2.3", "2.3.1", "2.4", "2.4.1", "2.4.2"]
cluster: "Methodology"
tags: ["service-interface-design", "application-design", "service-interface", "data-types", "SW-component", "executable", "process-design", "SW-composition", "SW-interaction", "functional-cluster", "port", "top-down", "bottom-up", "ara-com", "SOME-IP", "header-file-generation"]
related: ["tr-meth-use-cases-pp25-34", "tr-meth-use-cases-pp45-54"]
depends_on: []
implements: []
arxml_refs: []
uml_artifacts:
  - figure: "Figure 2.13"
    caption: "Service Interface Design — tasks and work products overview"
    extraction_method: "pending_vision"
  - figure: "Figure 2.14"
    caption: "How to elaborate Service Interface Design"
    extraction_method: "pending_vision"
  - figure: "Figure 2.15"
    caption: "Application Design — tasks and work products overview"
    extraction_method: "pending_vision"
  - figure: "Figure 2.16"
    caption: "AP Software Layers"
    extraction_method: "pending_vision"
  - figure: "Figure 2.17"
    caption: "How to elaborate Application Design (top-down approach)"
    extraction_method: "pending_vision"
  - figure: "Figure 2.18"
    caption: "How to elaborate Application Design (bottom-up approach)"
    extraction_method: "pending_vision"
status: "extracted"
extraction_date: "2026-02-28"
confidence: "high"
notes: "Covers Service Interface Design (§2.3) including data types and service interface aggregation, and Application Design (§2.4) including SWC design, executable definition, process design, and SW interaction, with both top-down and bottom-up usage scenarios."
---

# Use Cases for the Adaptive Platform — Service Interface Design and Application Design

## Purpose

This section describes two closely related use cases: **Service Interface Design**, which defines the service interfaces and data types that form the communication contracts for Adaptive Software, and **Application Design**, which models the software component structure, executables, process design, and interaction configuration needed to implement adaptive application-level and platform-level software.

## Scope & Boundaries

**Section 2.3 — Service Interface Design** covers:
- Defining service interfaces (events, methods, fields, namespaces)
- Aggregating fine-grained interfaces into coarser-grained interfaces for bus load reduction
- Defining AP data types (including C++ implementation types)
- Top-down (create/change) and bottom-up (re-use) usage scenarios

**Section 2.4 — Application Design** covers:
- SW Component Design (ports, PortInterfaces)
- Executable Definition (SW Composition)
- Process Design (design-time process proxy)
- SW Interaction Description (application-level and platform-level port interactions)
- Top-down (starting from executable perspective) and bottom-up (starting from SWC perspective)

## Key Concepts

| Term | Definition |
|------|------------|
| Service Interface Description | The primary deliverable of Service Interface Design. Contains event, method, and field definitions plus namespace for header file generation. Used for service proxy/skeleton generation. |
| Service Interface Mapping | Optional artifact mapping fine-grained service interfaces to coarser-grained interfaces to reduce bus load. Extends Service Interface Description. |
| Datatypes for the Adaptive Platform | AP-specific data types including application data types, C++ implementation data types (vectors, strings, maps), and base types. Used in service interface definitions. |
| SW Component Design | Description of an adaptive software component with its Ports. R-Ports require a service interface; P-Ports provide a service interface. May also have ports for functional cluster interfaces. |
| Executable Description | Description of an executable containing one or more software components (flat or hierarchical SW composition). May be application-level or platform-level. |
| SW Composition Description | Description of the (hierarchical) software component structure within an Executable. Extends Executable Description. |
| Process Design Description | Design-time proxy for an OS process instantiating a specific executable. Allows distinguishing different Executable instances at design time. |
| Application Design Description | Container deliverable for all Application Design elements: Executable Description, Process Design Description, SW Interaction Description, and SW Component Design. |
| SW Interaction Description | Describes how Executable instances access ports of application-level and platform-level software. Consists of port instance context (inside SW composition) and the Process Design representing the Executable instance. |
| Functional Cluster Interface Description | Deliverable from AUTOSAR SWS documents defining the dedicated interfaces and C++ APIs for functional clusters, used in platform-level ports of SWCs. |
| R-Port | Required Port — a software component port that requires a service interface. |
| P-Port | Provided Port — a software component port that provides a service interface. |

## Architecture

**Service Interface Design** (Figure 2.13):
Three main tasks contribute:
- `Define Service Interface` (consuming `Datatypes for the Adaptive Platform`) → produces/updates `Service Interface Description`
- `Aggregate Service Interfaces for reducing the bus load` → produces `Service Interface Mapping` (extends `Service Interface Description`)
- `Define Datatypes for the Adaptive Platform` → produces `Datatypes for the Adaptive Platform`

Supporting tasks:
- `Define provided and required service instances` → outputs to SW Cluster Design
- `Define Interaction with Applications` → outputs to Application Design
- `Define Signal to Service Translation` consumes `Service Interface Description`

**Application Design** (Figure 2.15):
Main tasks:
- `Define SW Component Design` (consuming `Service Interface Description` and `Functional Cluster Interface Description`) → produces `SW Component Design`
- `Define Executable with enclosed SW Composition` (consuming `SW Component Design`) → produces `Executable Description` + `SW Composition Description`
- `Define Process Design` (consuming `Executable Description`) → produces `Process Design Description`
- `Define Interaction with Applications` + `Define Interaction with Functional Clusters` → produces `SW Interaction Description`

All contribute to `Application Design Description`.

**AP Software Layers** (Figure 2.16): Distinguishes application-level software (user code using ara::com service proxies/skeletons) from platform-level software (functional cluster implementations). Both layers use the same design methodology; platform-level software additionally supports the Port/PortInterface concept in some modules.

**Top-down Application Design** (Figure 2.17):
1. `Define Executable with enclosed SW Composition`:
   - Define or re-use SW Components (specify SWC ports)
   - Define Executable (instantiate SWCs in SW composition)
2. `Define Executable Run-time Behavior`: Define Process Design
3. `Define SW Interaction`: Define Interaction with Application SW + with Functional Clusters

Activities must be executed in this order due to predecessor dependencies.

**Bottom-up Application Design** (Figure 2.18):
1. `Define SW Components for re-use`: Define re-usable SW Component
   - Produces SW Component Description independently of Executable or Process context.

## Requirements

| Req ID | Requirement | Rationale |
|--------|-------------|-----------|
| TR_AMETH_00008 | All service interfaces used in Adaptive Software must be defined as Service Interface Description with event, method, and field details. They are the basis for header file generation. Namespaces within a service interface directly influence the generated code structure. | Service interfaces are the fundamental communication contracts for AP software; their formal description enables toolchain-driven proxy/skeleton generation. |
| TR_AMETH_00009 | Optionally, service interfaces can be aggregated to more coarse-grained service interfaces by defining a Service Interface Mapping. The coarse-grained interfaces are then used for network-based communication. | Reduces bus load by consolidating multiple fine-grained service calls into fewer, larger messages, without changing the application-level interface contracts. |
| TR_AMETH_00007 | Datatypes for the Adaptive Platform can be defined based on standardized AUTOSAR data types. They include application data types, implementation data types, and base types. C++ implementation data types (supporting vectors, strings, maps) are included to cope with the C++ programming language. | AP's C++ programming model requires richer data type support than CP's C-based model, particularly collection types and dynamic-size types. |
| TR_AMETH_00010 | An Adaptive Software of category application-level is a collection of Executables. Any application-level Executable may compose one or more software components. | Establishes the basic structural unit of AP application software. |
| TR_AMETH_00011 | Based on service interfaces, development of adaptive application software starts with the design of software components. SW components may have a hierarchical structure. Each SW component design defines interaction endpoints via required (R-Port) and provided (P-Port) Ports instantiating service interfaces (application-level) or functional cluster interfaces (platform-level). | Provides the SW component model that connects service interface design to executable implementation. |
| TR_AMETH_00035 | An Adaptive Software of category platform-level is a collection of Executables. A platform-level Executable may consist of software components if based on standardized service interfaces, or may be directly implemented without a SW component model. | Acknowledges that platform-level software (functional clusters) may bypass the full SWC model when standardized interfaces are not applicable. |

## API / Interface

| Element | Kind | Description |
|---------|------|-------------|
| Service Interface | Deliverable (ARXML) | Defines events, methods, fields, and namespace for header file generation. Basis for service proxy and skeleton generation. |
| R-Port | Port kind | Required Port — the SW component consumes a service via this port. Generates a service proxy in the header files. |
| P-Port | Port kind | Provided Port — the SW component offers a service via this port. Generates a service skeleton in the header files. |
| Functional Cluster Interface | Deliverable (ARXML + SWS) | Defines dedicated interfaces for functional cluster access, used in platform-level ports of adaptive SWCs. Also defines the C++ API level access. |

## Behavior & Constraints

**Service Interface Design constraints:**
- Service interface design may be done independently or as support for application/system design activities.
- In top-down approach: service interfaces are created or changed as part of system and/or application design activities.
- In bottom-up approach: existing service interfaces are re-used as-is or with data type extensions.
- Service Interface Mapping (bus load aggregation) is optional; if omitted, fine-grained interfaces are used directly on the network.

**Application Design constraints:**
- Application Design activities have inter-dependencies; the top-down approach requires them in a specific order: SWC Design → Executable Definition → Process Design → SW Interaction.
- The bottom-up approach only defines SW Components for re-use — the Executable and Process context is not required.
- Application Design activities may also apply to platform-level software, especially if it supports the Port/PortInterface concept.
- For diagnostics, SW Interaction Description may include/anticipate Diagnostic Design-related SW to Diagnostics Interaction Description contributions.
- A Process Design Description must be available before SW Interaction can be defined (it provides the Executable instance context).

## Rationale & Design Notes

**Why is Service Interface Design a separate use case from Application Design?**
Service interfaces are shared artifacts: the same service interface may be used by many software components across many executables. By treating Service Interface Design as a standalone use case, the methodology allows service interfaces to be defined, reviewed, and stabilized before any application software is developed. This is analogous to how API contracts are agreed before implementation.

**Why does Application Design define a Process Design (proxy) rather than the actual Process?**
At design time, the actual OS Process does not yet exist — it is created at integration time by the Execution Manifest. The Process Design Description acts as a design-time proxy that allows port instances to be uniquely identified (e.g., for mapping service instances to specific Executable instances). Without this proxy, the designer cannot distinguish between multiple instances of the same executable running as different processes.

**Why does Application Design Description include SW Interaction Description?**
SW Interaction Description captures the integration-relevant interaction configuration — specifically which ports in which process context connect to which services or functional cluster access points. This information is needed by the integrator to generate the Service Instance Manifest and Execution Manifest, so it must be captured as a design artifact before integration begins.

**Why are C++ data types a first-class concern?**
The AP's use of C++ as the implementation language (rather than C as in CP) changes the available data type space significantly. C++ STL types (vector, map, string) have no direct equivalent in CP's data type model. Including them explicitly in the AP data type taxonomy ensures that toolchains can generate correct header files and serialization code.

## Implementation Notes for C++

The service interfaces defined in Service Interface Description are the direct input to header file generation for C++ service proxies and skeletons. The namespace defined within a service interface directly controls the C++ namespace structure of the generated headers. Service Interface Mapping (aggregation) affects the class structure of the generated code on the network communication side while keeping application-facing APIs unchanged.

## Open Points / TBDs

- The exact relationship between Service Interface Mapping and the generated network-facing code (e.g., how ara::com handles aggregated vs. individual service interfaces) is toolchain-specific.
- For diagnostics port interactions in Application Design, the full specification of `Define Interaction with Diagnostics` (as part of `Define Interaction with Functional Clusters`) requires the DEXT to be available, which may not be the case at early design stages.

## Cross-References

- **Source:** AUTOSAR_AP_TR_Methodology R25-11, §2.3–§2.4.2 (pp. 35–44)
- **Related specs:**
  - [5] AUTOSAR Manifest Specification
  - [10] Software Component Template
  - [11] Diagnostic Extract Template (DEXT)
- **Implements:** TR_AMETH_00008, TR_AMETH_00009, TR_AMETH_00007, TR_AMETH_00010, TR_AMETH_00011, TR_AMETH_00035
- **ARXML:** Service Interface Description (ARXML), Datatypes for Adaptive Platform (ARXML), Application Design Description (ARXML), Executable Description (ARXML), SW Component Design (ARXML), SW Composition Description (ARXML), Process Design Description (ARXML), SW Interaction Description (ARXML)
