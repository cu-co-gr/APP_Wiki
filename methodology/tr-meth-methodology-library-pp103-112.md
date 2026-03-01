---
title: "Adaptive Methodology Library — Diagnostic Design, Machine Design, and Machine Manifest"
slug: "tr-meth-methodology-library-pp103-112"
doc_source: "AUTOSAR_AP_TR_Methodology"
doc_version: "R25-11"
doc_type: "TR"
page_range: "103-112"
section_ids: ["3.5", "3.5.1", "3.5.2", "3.6", "3.6.1", "3.6.2", "3.7", "3.7.1", "3.7.2"]
cluster: "Methodology"
tags: ["methodology-library", "diagnostic-design", "machine-design", "machine-manifest", "task-definition", "work-product", "DEXT", "diagnostic-interface", "diagnostic-contribution", "SW-to-diagnostics", "ECU-resource-description", "machine-description", "platform-module-configuration", "ARXML", "SPEM"]
related: ["tr-meth-methodology-library-pp93-102", "tr-meth-methodology-library-pp113-122"]
depends_on: []
implements: []
arxml_refs: []
uml_artifacts: []
status: "extracted"
extraction_date: "2026-02-28"
confidence: "high"
notes: "Covers formal task and work product definitions for Diagnostic Design (§3.5), Machine Design (§3.6), and Machine Manifest (§3.7) in the Methodology Library."
---

# Adaptive Methodology Library — Diagnostic Design, Machine Design, and Machine Manifest

## Purpose

This section provides the formal Methodology Library definitions for **Diagnostic Design** (§3.5), **Machine Design** (§3.6), and **Machine Manifest** (§3.7). These three method content packages cover: the diagnostic resource and mapping workflow for AP software; the network communication configuration for prospective Machines; and the complete machine-specific configuration manifest.

## Scope & Boundaries

**§3.5 — Diagnostic Design** covers 3 tasks and 5 work products:
- Tasks: Define Diagnostic Contribution Description, Define Diagnostic Interface Description, Provide DEXT for Application Set-up
- Work Products: Diagnostic Design (deliverable), DEXT, Diagnostic Contribution Description, Diagnostic Interface Description, SW to Diagnostics Interaction Description

**§3.6 — Machine Design** covers 1 task and 2 work products:
- Task: Define Machine Design
- Work Products: Machine Design, ECU Resource Description

**§3.7 — Machine Manifest** covers 1 task and 2 work products:
- Task: Define Machine Manifest
- Work Products: Machine Manifest, Machine Description

## Key Concepts

| Term | Definition |
|------|------------|
| Diagnostic Design | Deliverable (ARXML) — collection of all artifacts in scope of a specific Diagnostic Design: Diagnostic Interface Descriptions, DEXT, and Diagnostic Contribution Description. |
| DEXT | Artifact (ARXML) — Diagnostic Extract. Specifies diagnostic properties, resources (data identifiers, enable conditions, events, operation cycles), and diagnostic mappings to adaptive software port instances. Extends both Application Design Description and Diagnostic Design. |
| Diagnostic Interface Description | Artifact (ARXML) — specification of all nine kinds of diagnostic interfaces used in diagnostic ports of adaptive software. Extends Diagnostic Design. |
| Diagnostic Contribution Description | Artifact (ARXML) — collection of references to DEXT elements in scope of the Diagnostic Manager for a specific Software Cluster. Extends both Application Design Description and Diagnostic Design. |
| SW to Diagnostics Interaction Description | Artifact (ARXML) — describes how Executables access diagnostic ports; the complete port instance context = port instance inside SW composition + Process Design representing the Executable instance. Extends Application Design Description, DEXT, Diagnostic Mappings for Adaptive SW, and SW Interaction Description. |
| Machine Design | Deliverable (ARXML) — design-time proxy for a Machine, defining network connections and service discovery configuration. Extends both Machine Manifest and System Topology Description. |
| ECU Resource Description | Deliverable (ARXML) — definition of hardware resources available on an ECU-HW (physical memory sections, peripherals, pins, hardware connections). Provided by ECU-HW manufacturer/provider. Consumed by Define Machine Manifest. |
| Machine Manifest | Deliverable (ARXML) — complete Machine configuration. Extends-by: Machine Design, Machine Description, Platform Module Configuration. Consumed by Define Execution Manifest. |
| Machine Description | Artifact (ARXML) — description of deployment content for Machine configuration, independent of service instances or applications. Extends Machine Manifest. |

## Architecture

**Diagnostic Design — Task-to-work-product relationships:**

| Task (Table #) | Consumes | Produces |
|---|---|---|
| Define Diagnostic Contribution Description (3.42) | DEXT (1) | Diagnostic Contribution Description (1) |
| Define Diagnostic Interface Description (3.43) | — | Diagnostic Interface Description (1) |
| Provide DEXT for Application Set-up (3.44) | — | DEXT (1) |

**Diagnostic Design — Work product inheritance:**
```
Diagnostic Design (Deliverable)
  ├── DEXT (Artifact, extends Diagnostic Design AND Application Design Description)
  │     └── SW to Diagnostics Interaction Description (extends DEXT, SW Interaction Description, AppDesign, DiagMappings)
  ├── Diagnostic Contribution Description (Artifact, extends Diagnostic Design AND Application Design Description)
  └── Diagnostic Interface Description (Artifact, extends Diagnostic Design)
```

**Diagnostic Design consumption relationships:**
- `Diagnostic Design` is consumed by `Associate Diagnostic Address and Contribution` and `Integrate Diagnostics`.
- `DEXT` is consumed by `Define Diagnostic Contribution Description` (1:1).
- `Diagnostic Interface Description` is produced by `Define Diagnostic Interface Description` (consumed implicitly by Application Design for SWC port typing).

**Machine Design — Task-to-work-product relationships:**

| Task (Table #) | Consumes | In/out |
|---|---|---|
| Define Machine Design (3.50) | Network Endpoint Description (1) | Machine Design (1) |

**Machine Design — Work product relationships:**
- `Machine Design` extends `Machine Manifest` and `System Topology Description` simultaneously.
- `Machine Design` is consumed by: `Associate content elements` (1), `Define Machine Manifest` (1), `Map provided and required service instances to contained executables` (1).
- `ECU Resource Description` is consumed by `Define Machine Manifest` (1).

**Machine Manifest — Task-to-work-product relationships:**

| Task (Table #) | Consumes | In/out | Produces |
|---|---|---|---|
| Define Machine Manifest (3.53) | ECU Resource Description (1), Machine Design (1) | Machine Manifest (1) | Machine Description (1) |

**Machine Manifest — Work product relationships:**
- `Machine Manifest` extended by: `Machine Design`, `Machine Description`, `Platform Module Configuration`.
- `Machine Manifest` consumed by `Define Execution Manifest` (1:1).

## Requirements

| Req ID | Requirement | Rationale |
|--------|-------------|-----------|
| (Table 3.42) | Define Diagnostic Contribution Description: consumes DEXT (1), produces Diagnostic Contribution Description (1). Specifies what content of a DEXT shall be used in the Diagnostic Manager tailored for the Executables and Processes in a specific Software Cluster. | Allows multiple Software Clusters to share a single DEXT while each cluster applies only the relevant diagnostic subset. |
| (Table 3.43) | Define Diagnostic Interface Description: produces Diagnostic Interface Description (1). Covers: DiagnosticConditionInterface, DiagnosticDataIdentifierInterface, DiagnosticDTCInformationInterface, DiagnosticEventInterface, DiagnosticIndicatorInterface, DiagnosticMonitorInterface, DiagnosticOperationCycleInterface, DiagnosticSecurityLevelInterface, DiagnosticServiceValidationInterface. Used in diagnostic ports of adaptive software. | Provides the typed port interface vocabulary for all AP diagnostic use cases, enabling formal model-driven diagnostic port specification. |
| (Table 3.44) | Provide DEXT for Application Set-up: produces DEXT (1). Collects applicable DEXT content specified during Application Design, Diagnostic Design, Software Cluster Design, and Software Cluster Integration. Includes all activities to: specify diagnostic resources; specify diagnostic mappings of resources to adaptive software port instances. | Establishes the single task responsible for assembling the complete DEXT from contributions across multiple design phases. |
| (Table 3.50) | Define Machine Design: consumes Network Endpoint Description (1), in/out Machine Design (1). Defines and configures the network communication of a prospective Machine (network connections + service discovery configuration). See TR_AMETH_00021. | Formal library entry for Machine Design creation task. |
| (Table 3.51) | Machine Design deliverable extends both Machine Manifest and System Topology Description. Consumed by Associate content elements, Define Machine Manifest, Map provided/required service instances to contained executables — all with multiplicity 1. | Machine Design serves as a bridge artifact between System Design (topology) and Machine Manifest (deployment), making it central to the integration workflow. |
| (Table 3.52) | ECU Resource Description: definition of resources available on an ECU-HW (physical memory sections, peripherals, pins, hardware connections). Focuses on describing an already-engineered hardware piece. Is a deliverable of the ECU-HW manufacturer/provider. Kind: ARXML. Consumed by Define Machine Manifest (1:1). | Establishes the hardware baseline that constrains all Machine-level software configuration decisions. |
| (Table 3.53) | Define Machine Manifest: consumes ECU Resource Description (1) and Machine Design (1); in/out Machine Manifest (1); produces Machine Description (1). Describes configuration content for a Machine not depending on deployment information of applications or service instances. Considers: communication configuration from Machine Design, links to ECU resources, platform module configurations. See TR_AMETH_00214, TR_AMETH_00215, TR_AMETH_00217, TR_AMETH_00019, TR_AMETH_00023. | Formal library entry for the complete Machine Manifest creation task, with cross-references to all relevant specification items. |
| (Table 3.54) | Machine Manifest deliverable: considers communication configuration from Machine Design, ECU resource links, and platform module configurations. Kind: ARXML. Extended by Machine Design, Machine Description, Platform Module Configuration. Consumed by Define Execution Manifest (1:1). | Establishes Machine Manifest as the central integration-time configuration container for a Machine. |
| (Table 3.55) | Machine Description artifact: description of deployment content for Machine configuration independent of service instances or applications. Kind: ARXML. Extends Machine Manifest. Produced by Define Machine Manifest (1:1). | Separates hardware-capability description from service-instance and application configuration within the Machine Manifest. |

## API / Interface

**Package paths for Diagnostic Design:**

| Element | Package Path |
|---|---|
| All Diagnostic Design tasks and work products | AUTOSARRoot::M2::Methodology::AdaptiveMethodology::DiagnosticDesign |

**Package paths for Machine Design:**

| Element | Package Path |
|---|---|
| Define Machine Design task | AUTOSARRoot::M2::Methodology::AdaptiveMethodology::MachineDesign |
| Machine Design deliverable | AUTOSARRoot::M2::Methodology::AdaptiveMethodology::MachineDesign |
| ECU Resource Description | AUTOSARRoot::M2::Methodology::AdaptiveMethodology::MachineDesign |

**Package paths for Machine Manifest:**

| Element | Package Path |
|---|---|
| Define Machine Manifest task | AUTOSARRoot::M2::Methodology::AdaptiveMethodology::MachineManifest |
| Machine Manifest deliverable | AUTOSARRoot::M2::Methodology::AdaptiveMethodology::MachineManifest |
| Machine Description | AUTOSARRoot::M2::Methodology::AdaptiveMethodology::MachineManifest |

**Diagnostic Interface kinds (9 types):**

| Interface Kind | Diagnostic Use Case |
|---|---|
| DiagnosticConditionInterface | Diagnostic condition monitoring |
| DiagnosticDataIdentifierInterface | Data identifier (DID) access |
| DiagnosticDTCInformationInterface | DTC information access |
| DiagnosticEventInterface | Diagnostic event reporting |
| DiagnosticIndicatorInterface | Warning indicator control |
| DiagnosticMonitorInterface | Diagnostic monitor status |
| DiagnosticOperationCycleInterface | Operation cycle notification |
| DiagnosticSecurityLevelInterface | Security level management |
| DiagnosticServiceValidationInterface | Service validation |

## Behavior & Constraints

**Diagnostic Design library constraints:**
- `SW to Diagnostics Interaction Description` has the most complex extension inheritance in the library: it simultaneously extends `Application Design Description`, `DEXT`, `Diagnostic Mappings for Adaptive SW`, and `SW Interaction Description`.
- `Diagnostic Design` deliverable is consumed by both `Associate Diagnostic Address and Contribution` (Software Cluster Design) and `Integrate Diagnostics` (Software Cluster Integration) — spanning two different method content packages.
- The `DEXT` artifact also extends `Application Design Description` (in addition to `Diagnostic Design`), reflecting that DEXT content is referenced throughout the Application Design workflow.
- `Diagnostic Contribution Description` similarly extends both `Application Design Description` and `Diagnostic Design`.

**Machine Design library constraints:**
- `Machine Design` extends **two** deliverables simultaneously: `Machine Manifest` and `System Topology Description`. This dual inheritance reflects that Machine Design contributes to both system-level topology (for OEM system design) and machine-level manifest (for Tier 1 integration).
- The three tasks consuming `Machine Design` span three different method content packages: Software Cluster Design, Machine Manifest, and Software Cluster Design (map service instances).

**Machine Manifest library constraints:**
- `Machine Manifest` is extended by `Machine Design`, `Machine Description`, and `Platform Module Configuration` — from three different method content packages (Machine Design, Machine Manifest, Software Cluster Integration).
- `Machine Manifest` is the only deliverable consumed by `Define Execution Manifest` from outside the Software Cluster Integration package.

## Rationale & Design Notes

**Why does SW to Diagnostics Interaction Description extend four different base types?**
This unusual multiple-inheritance pattern reflects the artifact's role as a cross-cutting concern:
- It is part of Application Design (application port context)
- It is part of DEXT (diagnostic resource specification)
- It contributes to Diagnostic Mappings for Adaptive SW (the final integration output)
- It extends SW Interaction Description (the general SW port interaction pattern)

This artifact is the bridge between the application model world and the diagnostic protocol world. Its complex inheritance ensures that toolchains can find it through any of the four relevant model access patterns.

**Why does Machine Design extend both Machine Manifest and System Topology Description?**
Machine Design is created at two different points in the methodology:
- When it extends System Topology Description: it contributes to the vehicle-wide topology (used by OEM during System Design)
- When it extends Machine Manifest: it provides the network configuration that is part of the deployed Machine configuration (used by Tier 1 integrators)

By extending both, the Machine Design artifact serves as the link between the OEM's system-level view and the Tier 1's integration-level view without requiring duplication.

**Why is ECU Resource Description not in the Machine Manifest package?**
ECU Resource Description is technically classified under Machine Design in the model package, even though it is consumed by Define Machine Manifest. This reflects its origin: it comes from the ECU-HW manufacturer and is an input to the Machine Design process (to understand what hardware is available before designing the network configuration), not a product of the Machine Manifest process itself.

## Implementation Notes for C++

Not applicable — this section describes ARXML model artifacts, not C++ code. However, the Diagnostic Interface Descriptions (especially DiagnosticDataIdentifierInterface) directly correspond to C++ interface classes in the ara::diag functional cluster API.

## Open Points / TBDs

- The relationship between `SW to Diagnostics Interaction Description` and the final `Diagnostic Mappings for Adaptive SW` (finalized at Software Cluster Integration) implies a model evolution workflow that toolchains must support incrementally.
- The ECU Resource Description format and content are defined by the ECU-HW manufacturer, not by AUTOSAR; there is no standardized schema beyond the ARXML metaclass.

## Cross-References

- **Source:** AUTOSAR_AP_TR_Methodology R25-11, §3.5–§3.7 (pp. 103–112)
- **Related specs:**
  - Tables 3.42–3.55 in the source document
  - [11] Diagnostic Extract Template (TPS_DEXT)
  - [5] AUTOSAR Manifest Specification (TR_AMETH_00214, TR_AMETH_00215, TR_AMETH_00217, TR_AMETH_00019, TR_AMETH_00023)
- **Implements:** All TR_AMETH items from §3.5–§3.7 (cross-references to §2.6, §2.7, §2.8)
- **ARXML:** All artifacts kind ARXML
