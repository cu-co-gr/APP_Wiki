---
title: "Introduction to the AUTOSAR Adaptive Platform Methodology"
slug: "tr-meth-introduction"
doc_source: "AUTOSAR_AP_TR_Methodology"
doc_version: "R25-11"
doc_type: "TR"
page_range: "11-14"
section_ids: ["1", "1.1", "1.2", "1.3", "1.4", "1.5", "1.6", "1.7"]
cluster: "Methodology"
tags: ["methodology", "adaptive-platform", "classic-platform", "machine", "manifest", "process", "work-product", "task", "use-case", "SPEM", "design-vs-deployment", "variant-handling"]
related: []
depends_on: []
implements: []
arxml_refs: []
uml_artifacts: []
status: "extracted"
extraction_date: "2026-02-28"
confidence: "high"
notes: "Covers document scope, conventions, abbreviations, methodology concepts, known limitations, and design vs. deployment distinction."
---

# Introduction to the AUTOSAR Adaptive Platform Methodology

## Purpose

This section establishes the scope, conventions, and foundational concepts of the methodology for the AUTOSAR Adaptive Platform (AP). It explains why a separate methodology is required beyond the existing Classic Platform (CP) methodology and describes the structural approach used throughout the document.

## Scope & Boundaries

The methodology for the AUTOSAR Adaptive Platform describes the main aspects (use cases, tasks, work products, and their relationships) necessary to build an Adaptive AUTOSAR system. It does **not** provide a complete process description, nor does it stipulate a precise order of activities. Iterations are possible but their scheduling is left to the adopting organization.

The document focuses on AP-specific aspects to avoid duplication with CP methodology. Common platform aspects (e.g., system topology, hardware capability descriptions) may be addressed in a future foundation document.

Structure:
- Section 2: Use Cases for the Adaptive Platform
- Section 3: Adaptive Methodology Library (all tasks and work products)

**Known Limitations (R25-11):**
- Elaboration of chapter 2.10 / 3.10 Software Cluster Integration is pending.
- Elaboration of chapter 2.11 / 3.11 Software Packaging is pending.

## Key Concepts

| Term | Definition |
|------|------------|
| Machine | A virtualized ECU-HW entity where Adaptive Software is deployed. One physical ECU-HW may host one or more Machines; the simplest case is a 1:1 mapping. |
| Adaptive Software | An application-level or platform-level software entity tailored for the AUTOSAR Adaptive Platform. May consist of multiple Executables running in multiple OS Processes. |
| Process | An OS-managed entity in which an instance of an Adaptive Executable runs. Processes may be started, executed, or stopped at any time during a Machine lifecycle. |
| Manifest | Deployment-time configuration data for AP software. Replacing manifest files can change Adaptive Software behavior without recompilation. |
| Work Product | An artifact or deliverable produced or consumed by a methodology task. May be of kind ARXML, source code, object code, executable, text, or custom. |
| Task | A reusable methodology element that processes input work products to generate new output work products. |
| Use Case | A description of major development activities structured by the tasks and work products involved. |
| Top-down approach | Design flow from abstract/coarse-grained to concrete/fine-grained: System → Software Cluster → Binary → SWC. |
| Bottom-up approach | Design flow from concrete/fine-grained to abstract/coarse-grained: SWC → Binary → Software Cluster → System. |
| Function Group | A state-machine for a set of cohesive Process instances likely having run-time interdependencies. Each Process specifies its participation in exactly one Function Group. |
| Instance Specifier | A shortened, stringified representation of an instance reference; only the Instance Specifier is visible in target configuration data. |
| Diagnostic Manager | Placeholder for the complete functionality of diagnostic communication and event handling. |
| SPEM | Software Process Engineering Meta-Model Specification; the notation used throughout this document for tasks and work products. |

## Architecture

The Adaptive Platform methodology is structured around five domains of development:
1. Analysis
2. Architecture and Design
3. System Development
4. Software Development
5. Integration and Deployment

The document follows the same structural policies as the Classic Platform methodology, using SPEM notation with Enterprise Architect tool symbols. Key architectural differences from CP that motivate the separate methodology:

- **Process-based execution:** AP software runs in OS Processes, enabling dynamic start/stop at runtime.
- **Machine abstraction:** Decouples software from physical ECU-HW; one ECU-HW may host multiple Machines.
- **Manifest-based configuration:** Enables OTA updates and field-reconfiguration without recompilation.
- **Service-oriented communication:** AP software communicates via ara::com / SOME/IP rather than signal-based CP ports.
- **Software Package lifecycle:** Software delivery is an ongoing OTA lifecycle management activity.

## Requirements

| Req ID | Requirement | Rationale |
|--------|-------------|-----------|
| TR_AMETH_00100 | The methodology for the AUTOSAR Adaptive Platform describes main aspects (use cases, tasks, work products) necessary to build an Adaptive AUTOSAR system and how they relate. It does not provide a complete process description or stipulate a precise order of activities; iterations are possible but not prescribed. | The AP introduces new concepts (Machine, Manifest, OTA updates) requiring dedicated treatment separate from CP methodology. |
| TR_AMETH_00101 | The methodology describes typical use cases by means of activities aggregating tasks and their corresponding work products. Tasks are defined as reusable elements: input information is processed to generate new work products. | Ensures a modular, reusable methodology structure consistent with SPEM. |
| TR_AMETH_00102 | Work products are either artifacts or deliverables and can be of kind AUTOSAR XML, source code, object code, executable, text, or custom. | Provides a taxonomy for classifying and managing methodology outputs. |
| TR_AMETH_00226 | Each work product may aggregate a corresponding documentation to record design decisions or restrictions during the development process. | Supports traceability and knowledge transfer across development organizations. |
| TR_AMETH_00251 | Variant mechanisms as known from CP apply to AP only for configuration items shared with CP. Any design-time AP configuration item has a latest binding time of code-generation or pre-compile time. Any AP manifest content item is subject to post-build and runtime variance. | Clarifies how AP handles configuration variability differently from CP: manifest-based items can vary at runtime without recompilation. |

## API / Interface

Not specified in source.

## Behavior & Constraints

**Design vs. Deployment boundary:** The boundary between design-time and deployment-time activities is less clearly defined on AP than on CP. An artifact may be:
1. Associated exclusively to design steps (e.g., service interface descriptions).
2. Associated to both design and deployment steps (e.g., for service interfaces).
3. Associated exclusively to deployment steps.
4. Associated to deployment steps depending on design-level information — this may include design data items replicated into deployment artifacts (e.g., PHM configuration and checkpoint IDs) or may need only structural information from design level (e.g., an instance specifier reflects the content of a reference to a SWC port; content of references marked `atpUriDef` is in scope of design only).
5. Associated to deployment steps with direct design counterparts (e.g., Process vs. ProcessDesign).

## Rationale & Design Notes

The need for a separate AP methodology stems from several fundamental differences relative to CP:

1. **Process-based execution model:** Unlike CP where tasks are scheduled by an RTOS within a single ECU image, AP software runs as OS Processes that can be independently started, stopped, and restarted. This requires design-time proxies (ProcessDesign) and integration-time instantiation (Execution Manifest).

2. **Machine abstraction as virtualization boundary:** The Machine concept quasi-virtualizes ECU-HW. Methodology artifacts must specify the Machine as a target rather than a concrete ECU-HW, allowing the same software artifacts to be deployed to different hardware.

3. **Manifest-driven runtime configuration:** The decision to separate configuration into Manifests (rather than generating a monolithic ECU image) directly enables OTA updates. This makes the Software Packaging phase a first-class methodological concern, not an afterthought.

4. **Service-oriented architecture throughout:** AP's use of service-oriented communication (SOME/IP, ara::com) requires explicit service interface design, service instance configuration, and service discovery setup — all of which are absent in CP's signal-based world.

5. **Deliberate coexistence with CP:** A typical vehicle will have both AP Machines and CP ECU-Instances. The methodology explicitly addresses the design of mixed AP/CP systems, including signal-to-service translation and Vehicle Software Architecture spanning both platforms.

## Implementation Notes for C++

Not specified in source.

## Open Points / TBDs

- A "foundation document" covering aspects common to both AP and CP platforms is mentioned as a potential future deliverable but is not yet defined.
- Software Cluster Integration (§2.10 / §3.10) elaboration is pending.
- Software Packaging (§2.11 / §3.11) elaboration is pending.

## Cross-References

- **Source:** AUTOSAR_AP_TR_Methodology R25-11, §1 (pp. 11–14)
- **Related specs:**
  - [1] AUTOSAR Classic Platform Methodology (TR_METH)
  - [2] Standardization Template (TPS_STDT_00080)
  - [3] AUTOSAR Glossary of Terms and Abbreviations
  - [4] Software Process Engineering Meta-Model Specification (SPEM)
  - [5] AUTOSAR Manifest Specification (TPS_MANI)
- **Implements:** TR_AMETH_00100, TR_AMETH_00101, TR_AMETH_00102, TR_AMETH_00226, TR_AMETH_00251
- **ARXML:** Not applicable (introductory section)
