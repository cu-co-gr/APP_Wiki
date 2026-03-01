---
title: "Use Cases for the Adaptive Platform — Adaptive Software Implementation and Diagnostic Design"
slug: "tr-meth-use-cases-pp45-54"
doc_source: "AUTOSAR_AP_TR_Methodology"
doc_version: "R25-11"
doc_type: "TR"
page_range: "45-54"
section_ids: ["2.5", "2.6"]
cluster: "Methodology"
tags: ["adaptive-software-implementation", "diagnostic-design", "source-code", "object-code", "build-configuration", "service-proxy", "service-skeleton", "header-file-generation", "DEXT", "diagnostic-mapping", "diagnostic-extract", "diagnostic-interface", "diagnostic-manager", "process-design", "executable", "ara-com", "SOME-IP-serialization"]
related: ["tr-meth-use-cases-pp35-44", "tr-meth-use-cases-pp55-64"]
depends_on: []
implements: []
arxml_refs: []
uml_artifacts:
  - figure: "Figure 2.19"
    caption: "Adaptive Software Implementation — tasks and work products overview"
    extraction_method: "pending_vision"
  - figure: "Figure 2.20"
    caption: "Diagnostic Design — tasks and work products overview"
    extraction_method: "pending_vision"
  - figure: "Figure 2.21"
    caption: "Example data exchange for diagnostic purpose"
    extraction_method: "pending_vision"
status: "extracted"
extraction_date: "2026-02-28"
confidence: "high"
notes: "Covers Adaptive Software Implementation (§2.5) with source/object code delivery models and header file generation, and Diagnostic Design (§2.6) with the DEXT-based diagnostic mapping approach for AP."
---

# Use Cases for the Adaptive Platform — Adaptive Software Implementation and Diagnostic Design

## Purpose

This section describes two use cases: **Adaptive Software Implementation**, which covers all activities needed to develop, compile, and deliver application-level and platform-level Adaptive Software; and **Diagnostic Design**, which establishes the mapping between diagnostic resources and adaptive software port instances, enabling the Diagnostic Manager to communicate with application components.

## Scope & Boundaries

**Section 2.5 — Adaptive Software Implementation** covers:
- Code development (source or object code, depending on build configuration availability)
- Header file generation for service proxies and skeletons
- Compilation and linking of software components
- Platform-level software development (main function + Execution Manifest prerequisite)

**Section 2.6 — Diagnostic Design** covers:
- Diagnostic Interface Description (typed diagnostic ports for SWCs)
- DEXT (Diagnostic Extract) configuration for AP
- Diagnostic Contribution Description (which DEXT content applies to a given Software Cluster)
- SW to Diagnostics Interaction Description (port-level diagnostic mapping)
- The three-phase approach to completing diagnostic mappings (Application Design → Diagnostic Design → Software Cluster Integration)

## Key Concepts

| Term | Definition |
|------|------------|
| Adaptive Software Implementation | Container deliverable for all implementation artifacts: Source Code, Object Code, Generated Item, Build Configuration. |
| Adaptive Software Source Code | SW component source code plus a main function per Executable. Delivered when the developer does not have the build configuration. |
| Adaptive Software Object Code | Compiled result of source code. Delivered when the developer receives the build configuration from the integrator beforehand. |
| Adaptive Software Generated Item | Generated header files and implementations for adaptive interfaces — service proxies (for R-Ports) and service skeletons (for P-Ports), plus optionally SOME/IP serialization source code. |
| Adaptive Software Build Configuration | Build chain configuration (compiler and linker settings), platform-implementation-specific. |
| Adaptive Software Binary | The final linked executable, produced at integration time by linking object code, glue code, and libraries. |
| DEXT | Diagnostic Extract — collection of diagnostic descriptions (properties, resources, mappings) as defined in TPS_DEXT and TPS_MANI. |
| Diagnostic Interface Description | Specification of typed diagnostic interfaces (Condition, DataIdentifier, DTCInformation, Event, Indicator, Monitor, OperationCycle, SecurityLevel, ServiceValidation) to be used in adaptive SWC diagnostic ports. |
| Diagnostic Contribution Description | Specifies which elements of a DEXT shall be applied in the Diagnostic Manager for Executables in a specific Software Cluster. |
| SW to Diagnostics Interaction Description | Early-phase design artifact describing how Executables access diagnostic ports; an early form of Diagnostic Mappings for Adaptive SW. |
| Diagnostic Mappings for Adaptive SW | Fully completed mapping of diagnostic resources to Executable port instances in Process context; finalized during Software Cluster Integration. |
| Diagnostic Manager | The AP functional cluster handling all diagnostic communication and event management. |
| Instance Specifier | A stringified reference identifying a specific port instance in the context of an Executable Description; used in diagnostic mapping. |

## Architecture

**Adaptive Software Implementation** (Figure 2.19):

```
Service Interface Description ──► Develop Adaptive Software ──► Adaptive Software Implementation
Application Design Description ─┘                                        │
                                                                    ┌─────┴──────┐
                                                                    │            │
                                                          Source Code  Build Config
                                                            (always)   (if known)
                                                                │            │
                                                                └────────────┘
                                                                       │
                                                              Build SW for target ──► Adaptive Software Binary
```

Two delivery models:
1. **With Build Configuration** (TR_AMETH_00014): Integrator hands the build chain to the developer; developer delivers Object Code.
2. **Without Build Configuration** (TR_AMETH_00015): Developer delivers Source Code; integrator compiles it.

**Diagnostic Design** (Figure 2.20):

```
Diagnostic Interface Description ──► used in Application Design ──► SWC diagnostic Ports
                                                                                │
DEXT ──► SW to Diagnostics Interaction Description (early mapping)              │
         │                                                                      │
         └──► Diagnostic Contribution Description                               │
                   │                                                            │
                   └──► (finalized at Software Cluster Integration) ──► Diagnostic Mappings for Adaptive SW
```

**Data exchange for diagnostics** (Figure 2.21): The Diagnostic Manager queries an adaptive SWC through its diagnostic ports. A `Diagnostic Data Port Mapping` (from Diagnostic Mappings for Adaptive SW) formalizes the connection between the Diagnostic Data Identifier (on the Diagnostic Manager side) and the diagnostic Port instance (on the SWC side), associated with a specific Process.

**Three-phase diagnostic mapping completion:**
1. **During Application Design**: `Define Interaction with Diagnostics` produces an early SW to Diagnostics Interaction Description. TR_AMETH_00212 expectations may be met; TR_AMETH_00213 may be met depending on DEXT availability.
2. **During Diagnostic Design**: `Define Diagnostic Mappings` (part of `Provide DEXT for Application Set-up`) consolidates mappings. TR_AMETH_00212 shall be fulfilled; TR_AMETH_00213 may be fulfilled.
3. **During Software Cluster Integration**: `Finalize Diagnostic Mappings` (part of `Integrate Diagnostics`) completes the association with actual Process Designs. Both TR_AMETH_00212 and TR_AMETH_00213 shall be fulfilled.

## Requirements

| Req ID | Requirement | Rationale |
|--------|-------------|-----------|
| TR_AMETH_00002 | Development of application-level and/or platform-level Adaptive Software can start when the adaptive (service) interfaces have been defined. May include analysis, design, implementation, and test sub-activities. The most important outcome is source code or object code, depending on whether the developer knows the Build Configuration beforehand. The developer forwards the resulting Adaptive Software Implementation to an integrator. | Establishes the primary responsibility boundary between software developer and integrator; the interface between them is the Adaptive Software Implementation deliverable. |
| TR_AMETH_00012 | Generation of header files for service interfaces is independent of SWC design: headers are generated for any number of service interfaces in scope. The resulting Generated Items include service proxies (for R-Ports) and service skeletons (for P-Ports), including platform-independent headers and optionally platform-specific implementations. | Allows header file generation to begin as soon as service interfaces are defined, enabling parallel development of service infrastructure and application code. |
| TR_AMETH_00013 | The generated header files are the basis for implementation of the core functionality of a software component. | Enforces the service interface → code generation → implementation dependency chain. |
| TR_AMETH_00014 | In this approach, the integrator hands over the Adaptive Software Build Configuration to the developer beforehand. The developer builds against this chain and delivers Object Code back to the integrator. | Protects source code IP: the supplier delivers only compiled object code, not source. |
| TR_AMETH_00015 | When the developer is not aware of the Build Configuration, they deliver Source Code. The integrator takes care of compilation. | Supports scenarios where the integrator controls the build environment and the developer cannot compile against it. |
| TR_AMETH_00020 | Platform modules (executables) must be developed. Similar to application-level software, they are later instantiated via an Execution Manifest and deployed on the Machine. Each executable requires a corresponding main function. | Establishes that platform-level software follows the same deployment model as application-level software, requiring Execution Manifests. |
| TR_AMETH_00212 | Diagnostic mapping design covers: Map Diagnostic Clear/Data/Enable Condition/Event/Generic Service/Indicator/Memory Destination/Operation Cycle/Security Level/SW Service to Port(s). Requires the DEXT and Executable Description with SW Composition as input. Results in partly filled Diagnostic Mappings for Adaptive SW (represented at design time by SW to Diagnostics Interaction Description). | Defines the comprehensive set of diagnostic resource types that must be mapped, ensuring no diagnostic function is omitted. |

## API / Interface

| Element | Kind | Description |
|---------|------|-------------|
| Adaptive Software Generated Items | Artifact (generated code) | Service proxy and skeleton header files (and optionally implementations), generated from Service Interface Descriptions. Input to SW component implementation. |
| Adaptive Software Build Configuration | Artifact (build scripts) | Compiler/linker settings defining the build chain. Shared from integrator to developer in the "with build config" delivery model. |
| Diagnostic Interface (9 kinds) | Deliverable (ARXML) | DiagnosticConditionInterface, DiagnosticDataIdentifierInterface, DiagnosticDTCInformationInterface, DiagnosticEventInterface, DiagnosticIndicatorInterface, DiagnosticMonitorInterface, DiagnosticOperationCycleInterface, DiagnosticSecurityLevelInterface, DiagnosticServiceValidationInterface |

## Behavior & Constraints

**Software Implementation constraints:**
- Application-level and platform-level Adaptive Software both need a main function and an Execution Manifest.
- If Build Configuration is provided: developer delivers Object Code; integrator links it.
- If Build Configuration is not provided: developer delivers Source Code; integrator compiles and links.
- Generated Items (proxies/skeletons) can be generated before SWC design is finalized.

**Diagnostic Design constraints:**
- The Diagnostic Manager queries adaptive SWC diagnostic ports via the formal port mapping.
- An adaptive SWC may be multiply instantiated in an Executable, and an Executable may be multiply instantiated in Processes. Therefore, each diagnostic Port instance must have an unambiguous Instance Specifier in the context of an Executable Description.
- The association of a diagnostic mapping to a specific OS Process per Process Design Description may be done at design time but **shall** be finalized at integration time (during Integrate Diagnostics).
- DEXT may hold diagnostic configuration for multiple Executables, Diagnostic Managers, and Software Clusters.
- A DEXT can be divided into parts applying to CP ECU-Instances and parts applying to AP Machines that belong to the same vehicle.

## Rationale & Design Notes

**Why are there two distinct delivery models (source vs. object code)?**
The choice reflects a fundamental IP protection concern in the automotive supply chain. Many software suppliers do not want to expose source code to OEMs or system integrators. The "with build configuration" model allows the supplier to compile against the integrator's toolchain and deliver only object code. The "without build configuration" model is used when the integrator manages the build environment and the supplier cannot predict the compiler/linker settings.

**Why is header file generation independent of SWC design?**
Service proxy and skeleton headers can be generated as soon as service interfaces are finalized, regardless of whether anyone has started designing a software component that uses them. This allows parallel development: the infrastructure team generates headers while the application team designs components that will use them.

**Why does the AP use dedicated diagnostic PortInterfaces instead of CP-style interfaces?**
The CP uses Sender/Receiver and Client/Server interfaces for diagnostics (which are general-purpose communication interfaces). The AP introduces dedicated diagnostic port interface types (DiagnosticDataIdentifierInterface, etc.) tailored to specific diagnostic use cases. This provides type safety at the model level and enables cleaner toolchain support for the diagnostic workflow.

**Why is diagnostic mapping completion a three-phase process?**
The three phases reflect the information that becomes available at different stages of the development lifecycle:
- Phase 1 (Application Design): SWC port structure is known; DEXT resources may or may not be finalized.
- Phase 2 (Diagnostic Design): DEXT resources are defined; Process context is not yet available.
- Phase 3 (Software Cluster Integration): Both DEXT and Process context are available; final mapping can be completed.

This staged approach allows independent teams (e.g., OEM providing DEXT, Tier 1 providing application design) to work in parallel and converge at integration time.

## Implementation Notes for C++

Service proxy and skeleton header files (Adaptive Software Generated Items) are the primary C++ interface between the service interface model and the developer's code. The namespace defined in the Service Interface Description maps directly to C++ namespace nesting. Platform-specific implementations of proxies and skeletons (e.g., SOME/IP binding) may optionally be delivered as Generated Items or produced as Adaptive Software Glue Code during integration.

## Open Points / TBDs

- The exact format of SOME/IP serialization code generation (as part of Adaptive Software Generated Items or Glue Code) is toolchain/platform-implementation-specific.
- The split of DEXT content between OEM and supplier parties is a project-level concern not fully specified by the methodology.

## Cross-References

- **Source:** AUTOSAR_AP_TR_Methodology R25-11, §2.5–§2.6 (pp. 45–54)
- **Related specs:**
  - [11] Diagnostic Extract Template (TPS_DEXT)
  - [5] AUTOSAR Manifest Specification
  - [12] SWS Execution Management (SWS_EM_CONSTR_02556)
- **Implements:** TR_AMETH_00002, TR_AMETH_00012, TR_AMETH_00013, TR_AMETH_00014, TR_AMETH_00015, TR_AMETH_00020, TR_AMETH_00212
- **ARXML:** Adaptive Software Implementation (various kinds), DEXT (ARXML), Diagnostic Interface Description (ARXML), Diagnostic Contribution Description (ARXML), SW to Diagnostics Interaction Description (ARXML)
