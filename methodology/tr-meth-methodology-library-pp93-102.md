---
title: "Adaptive Methodology Library — Application Design and Adaptive Software Implementation"
slug: "tr-meth-methodology-library-pp93-102"
doc_source: "AUTOSAR_AP_TR_Methodology"
doc_version: "R25-11"
doc_type: "TR"
page_range: "93-102"
section_ids: ["3.3", "3.3.1", "3.3.2", "3.4", "3.4.1", "3.4.2"]
cluster: "Methodology"
tags: ["methodology-library", "application-design", "adaptive-software-implementation", "task-definition", "work-product", "executable", "SW-component", "SW-composition", "process-design", "SW-interaction", "functional-cluster-interface", "source-code", "object-code", "generated-code", "build-configuration", "ARXML", "SPEM"]
related: ["tr-meth-methodology-library-pp83-92", "tr-meth-methodology-library-pp103-112"]
depends_on: []
implements: []
arxml_refs: []
uml_artifacts: []
status: "extracted"
extraction_date: "2026-02-28"
confidence: "high"
notes: "Covers the formal task and work product definitions for Application Design (§3.3) and Adaptive Software Implementation (§3.4) in the Methodology Library."
---

# Adaptive Methodology Library — Application Design and Adaptive Software Implementation

## Purpose

This section provides the formal, tabular Methodology Library definitions for the **Application Design** (§3.3) and **Adaptive Software Implementation** (§3.4) method content packages. It specifies every task and work product with their package paths, descriptions, kinds, and relationships, forming the normative basis for toolchain implementation of these methodology areas.

## Scope & Boundaries

**§3.3 — Application Design** covers 5 tasks and 7 work products:
- Tasks: Define Executable with enclosed SW Composition, Define Interaction with Applications, Define Interaction with Functional Clusters, Define SW-Component Design, Define Process Design
- Work Products: Application Design Description, Functional Cluster Interface Description, Process Design Description, Executable Description, SW Component Design, SW Composition Description, SW Interaction Description

**§3.4 — Adaptive Software Implementation** covers 1 task and 5 work products:
- Task: Develop Adaptive Software
- Work Products: Adaptive Software Implementation, Adaptive Software Source Code, Adaptive Software Object Code, Adaptive Software Generated Item, Adaptive Software Build Configuration

## Key Concepts

| Term | Definition |
|------|------------|
| Application Design Description | Container Deliverable (ARXML) for all Application Design elements. Extended by Executable Description, Process Design Description, SW Component Design, SW Interaction Description, SW Composition Description, DEXT, Diagnostic Contribution Description, Function Group Configuration, Platform Module Configuration. |
| Functional Cluster Interface Description | Deliverable (ARXML + SWS) defining the standardized functional cluster interfaces and C++ APIs. Input to Define SW Component Design. |
| Process Design Description | Deliverable (ARXML) — design-time proxy for a Process; extends Application Design Description. Input to Define Execution Manifest, Define Interaction with Applications/Functional Clusters, and Associate content elements. |
| Executable Description | Artifact (ARXML) describing an Executable containing one or more SWCs. Extended by SW Composition Description. Extends Application Design Description. Input to Define Process Design. |
| SW Component Design | Artifact (ARXML) describing an adaptive SW component with its Ports (R-Ports for requiring service interfaces, P-Ports for providing service interfaces). Extends Application Design Description. Input to Define Executable with enclosed SW Composition. |
| SW Composition Description | Artifact (ARXML) describing the (hierarchical) software component structure within an Executable. Extends Executable Description. Input to Define Interaction with Applications/Functional Clusters. |
| SW Interaction Description | Artifact (ARXML) describing how Executables access ports of application-level and platform-level software (communication ports + functional cluster access points). Extends Application Design Description. Extended by SW to Diagnostics Interaction Description. |
| Adaptive Software Implementation | Deliverable — container for all implementation artifacts. Extended by Source Code, Object Code, Generated Item, and Build Configuration. |
| Adaptive Software Source Code | Artifact (kind: SourceCode) — SW component source code + main function per Executable. |
| Adaptive Software Object Code | Artifact (kind: ObjectCode) — compiled result; delivered when integrator is not responsible for compilation. |
| Adaptive Software Generated Item | Artifact (kind: GeneratedCode) — generated header files and implementations for adaptive interfaces (proxy/skeleton headers + SOME/IP serialization source code). |
| Adaptive Software Build Configuration | Artifact (kind: build scripts) — compiler/linker settings defining the build chain. Platform-implementation-specific. |

## Architecture

**Application Design — Task dependency graph:**
```
Functional Cluster Interface Description ─┐
Service Interface Description ────────────┼──► Define SW Component Design ──► SW Component Design
                                           │
SW Component Design ──────────────────────────► Define Executable with enclosed SW Composition
                                                    │
                                         Executable Description + SW Composition Description
                                                    │
Executable Description ─────────────────────────────► Define Process Design ──► Process Design Description
                                                                                         │
Process Design Description ─┐                                                            │
SW Composition Description ─┼──► Define Interaction with Applications ──────────────────┤
                             └──► Define Interaction with Functional Clusters ──────────► SW Interaction Description
```

All outputs contribute to `Application Design Description`.

**Adaptive Software Implementation — Task:**
```
Application Design Description ──► Develop Adaptive Software ──► Adaptive Software Implementation
                                            (consumes also Service Interface Description)
```

`Adaptive Software Implementation` is consumed by:
- `Build SW for target runtime environment`
- `Build SW for test environment`

**Work product inheritance:**
```
Application Design Description (Deliverable)
  ├── Executable Description (Artifact, extends AppDesign)
  │     └── SW Composition Description (Artifact, extends Executable)
  ├── SW Component Design (Artifact, extends AppDesign)
  ├── Process Design Description (Deliverable, extends AppDesign)
  ├── SW Interaction Description (Artifact, extends AppDesign)
  │     └── SW to Diagnostics Interaction Description (extends SW Interaction Description)
  ├── DEXT (extends AppDesign — cross-domain)
  ├── Diagnostic Contribution Description (extends AppDesign — cross-domain)
  ├── Function Group Configuration (extends AppDesign — cross-domain)
  └── Platform Module Configuration (extends AppDesign — cross-domain)

Adaptive Software Implementation (Deliverable)
  ├── Adaptive Software Source Code (Artifact, extends)
  ├── Adaptive Software Object Code (Artifact, extends)
  ├── Adaptive Software Generated Item (Artifact, extends)
  └── Adaptive Software Build Configuration (Artifact, extends)
```

## Requirements

| Req ID | Requirement | Rationale |
|--------|-------------|-----------|
| (Table 3.24) | Define Executable with enclosed SW Composition: consumes SW Component Design (1:1), produces Executable Description (1:1). An Executable can contain flat or hierarchical software compositions, including multiple instantiation of SWCs. | Establishes the formal task-to-artifact relationship for Executable definition. |
| (Table 3.25) | Define Interaction with Applications: consumes Process Design Description (1:1) and SW Composition Description (1:1), produces SW Interaction Description (1:1). The communication endpoint context consists of port instance inside SW composition and Process Design representing the Executable instance. | Establishes the formal traceability from application port configuration to the Process context. |
| (Table 3.26) | Define Interaction with Functional Clusters: consumes Process Design Description (1:1) and SW Composition Description (1:1), produces SW Interaction Description (1:1). The functional cluster access point context consists of port instance inside SW composition and Process Design representing the Executable instance. | Separates platform-level interaction configuration from application-level interaction configuration while using the same work product structure. |
| (Table 3.27) | Define SW Component Design: consumes Functional Cluster Interface Description (1:1) and Service Interface Description (1:1), produces SW Component Design (1:1). Adaptive SWCs communicate via service interfaces using R-Port (requires) and P-Port (provides) patterns; additionally via dedicated interfaces and ports for functional clusters; additionally via functional cluster API as specified in SWS. | Establishes the three modes of SW component interaction: service-oriented, functional-cluster-port-based, and direct-API-based. |
| (Table 3.28) | Define Process Design: consumes Executable Description (1:1), produces Process Design Description (1:1). Executables are started by Processes, which are only defined at integration time; Process Design is the design-time proxy allowing Executable instances to be distinguished at design time. | Establishes the formal link between Executable Definition and the integration-time Process concept. |
| (Table 3.36) | Develop Adaptive Software: consumes Application Design Description (1:1), produces Adaptive Software Implementation (1:1). Development can start when adaptive (service) interfaces are defined. May include analysis, design, implementation, and test sub-activities. See TR_AMETH_00002, TR_AMETH_00012–TR_AMETH_00015, TR_AMETH_00020. | Establishes the formal task entry for the complete software development activity. |

## API / Interface

**Package paths for Application Design:**

| Element | Package Path |
|---|---|
| All Application Design tasks | AUTOSARRoot::M2::Methodology::AdaptiveMethodology::ApplicationDesign |
| Application Design Description | AUTOSARRoot::M2::Methodology::AdaptiveMethodology::ApplicationDesign |
| Functional Cluster Interface Description | AUTOSARRoot::M2::Methodology::AdaptiveMethodology::ApplicationDesign |
| Process Design Description | AUTOSARRoot::M2::Methodology::AdaptiveMethodology::ApplicationDesign |
| Executable Description | AUTOSARRoot::M2::Methodology::AdaptiveMethodology::ApplicationDesign |
| SW Component Design | AUTOSARRoot::M2::Methodology::AdaptiveMethodology::ApplicationDesign |
| SW Composition Description | AUTOSARRoot::M2::Methodology::AdaptiveMethodology::ApplicationDesign |
| SW Interaction Description | AUTOSARRoot::M2::Methodology::AdaptiveMethodology::ApplicationDesign |

**Package paths for Adaptive Software Implementation:**

| Element | Package Path |
|---|---|
| Develop Adaptive Software task | AUTOSARRoot::M2::Methodology::AdaptiveMethodology::AdaptiveSoftwareImplementation |
| Adaptive Software Implementation | AUTOSARRoot::M2::Methodology::AdaptiveMethodology::AdaptiveSoftwareImplementation |
| All Implementation sub-artifacts | AUTOSARRoot::M2::Methodology::AdaptiveMethodology::AdaptiveSoftwareImplementation |

## Behavior & Constraints

**Application Design library constraints:**
- `Application Design Description` is consumed by three tasks: `Associate content elements`, `Develop Adaptive Software`, and `Map provided and required service instances to contained executables`.
- `Functional Cluster Interface Description` is consumed only by `Define SW Component Design` (1:1).
- `Process Design Description` is consumed by four tasks: `Associate content elements`, `Define Execution Manifest`, `Define Interaction with Applications`, and `Define Interaction with Functional Clusters`.
- `SW Composition Description` is consumed by `Define Interaction with Applications` and `Define Interaction with Functional Clusters` (both 1:1).
- `Executable Description` is consumed by `Define Process Design` (1:1) and extended by `SW Composition Description`.
- `SW Component Design` is consumed by `Define Executable with enclosed SW Composition` (1:1).
- `SW Interaction Description` is extended by `SW to Diagnostics Interaction Description` (cross-reference to Diagnostic Design).

**Application Design Description extensions (cross-domain):**
The `Application Design Description` Deliverable is also extended by artifacts from other methodology areas:
- `DEXT` (from Diagnostic Design)
- `Diagnostic Contribution Description` (from Diagnostic Design)
- `Function Group Configuration` (from Software Cluster Integration)
- `Platform Module Configuration` (from Software Cluster Integration)

This cross-domain extension structure reflects that the Application Design Description serves as the central design-time container that multiple later activities (diagnostic design, integration) refer back to.

**Adaptive Software Implementation constraints:**
- `Adaptive Software Implementation` is consumed by both `Build SW for target runtime environment` and `Build SW for test environment`.
- `Adaptive Software Generated Item` includes: proxy/skeleton header files, proxy/skeleton implementations, and SOME/IP serialization source code.
- `Adaptive Software Build Configuration` contains compiler and linker settings that are platform-implementation-specific (not standardized by AUTOSAR).
- `Adaptive Software Source Code` includes both SW component source code and a main function per Executable.

## Rationale & Design Notes

**Why does SW Interaction Description extend Application Design Description rather than being a separate top-level deliverable?**
The SW Interaction Description captures integration-relevant configuration that is part of the application design context — specifically, which ports in which Process context connect to which services. By making it an extension of Application Design Description, the model makes clear that SW Interaction Description is not standalone: it requires the Process Design and SW Composition context from Application Design. This prevents it from being misused as a freestanding configuration artifact.

**Why does the Adaptive Software Implementation Deliverable have no "kind" in the metadata?**
The `Adaptive Software Implementation` container itself does not have a specific artifact kind because it is purely an organizational container. The actual artifacts (Source Code, Object Code, Generated Code, Build Configuration) carry their individual kinds. The container just groups them for consumption by build tasks.

**Why does Functional Cluster Interface Description include both ARXML and SWS (Software Specification)?**
Functional clusters are specified in AUTOSAR SWS documents that define both the ARXML-level interface model and the C++ API level. A developer using a functional cluster needs both: the ARXML description for the modeling toolchain (to define SWC ports) and the SWS document for the C++ API (to write implementation code). Including both in the Functional Cluster Interface Description recognizes this dual-nature of the specification.

## Implementation Notes for C++

The `SW Component Design` artifact directly drives C++ code generation:
- R-Port → generates a service proxy class (ara::com::Proxy subtype) in the proxy header
- P-Port → generates a service skeleton class (ara::com::Skeleton subtype) in the skeleton header

The `Adaptive Software Generated Item` (proxy/skeleton headers + optionally SOME/IP serialization) represents the generated C++ artifacts that are the direct input to the developer's implementation work.

## Open Points / TBDs

- The exact content of `Adaptive Software Build Configuration` (compiler/linker settings) is platform-implementation-specific and not standardized — each AP stack vendor defines their own build system format.
- The cross-domain extension of `Application Design Description` by `Function Group Configuration` and `Platform Module Configuration` implies that integration-time artifacts can extend design-time containers, which requires careful version management in toolchains.

## Cross-References

- **Source:** AUTOSAR_AP_TR_Methodology R25-11, §3.3–§3.4 (pp. 93–102)
- **Related specs:**
  - Tables 3.24–3.41 in the source document (formal task and work product definitions)
  - [4] SPEM — Software Process Engineering Meta-Model Specification
- **Implements:** All TR_AMETH items from §3.3 and §3.4 (cross-references to §2.4 and §2.5)
- **ARXML:** Application Design Description (ARXML), all sub-artifacts (ARXML), Functional Cluster Interface Description (ARXML + SWS)
