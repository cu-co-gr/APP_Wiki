---
title: "Use Cases for the Adaptive Platform — Software Cluster Design (Part 2) and Software Cluster Integration (Part 1)"
slug: "tr-meth-use-cases-pp65-74"
doc_source: "AUTOSAR_AP_TR_Methodology"
doc_version: "R25-11"
doc_type: "TR"
page_range: "65-74"
section_ids: ["2.9.3", "2.9.4", "2.9.5", "2.10", "2.10.1", "2.10.2"]
cluster: "Methodology"
tags: ["software-cluster-design", "software-cluster-integration", "execution-manifest", "process-configuration", "function-group", "function-group-configuration", "build-sw", "glue-code", "serialization", "service-proxy", "service-skeleton", "UCM", "adaptive-software-binary", "top-down", "bottom-up", "process-to-machine-mapping"]
related: ["tr-meth-use-cases-pp55-64", "tr-meth-use-cases-pp75-82"]
depends_on: []
implements: []
arxml_refs: []
uml_artifacts:
  - figure: "Figure 2.26"
    caption: "Software Cluster Design (Part 2) — tasks and work products overview"
    extraction_method: "pending_vision"
  - figure: "Figure 2.27"
    caption: "How to elaborate Software Cluster Design (top-down approach)"
    extraction_method: "pending_vision"
  - figure: "Figure 2.28"
    caption: "How to elaborate Software Cluster Design (bottom-up approach)"
    extraction_method: "pending_vision"
  - figure: "Figure 2.29"
    caption: "Software Cluster Integration (part 1) — tasks and work products overview"
    extraction_method: "pending_vision"
status: "extracted"
extraction_date: "2026-02-28"
confidence: "high"
notes: "Covers SW Cluster Design §2.9.3–§2.9.5 (associate content elements, top-down/bottom-up scenarios) and Software Cluster Integration §2.10 through §2.10.2 (build, execution manifest, function groups, process configuration)."
---

# Use Cases for the Adaptive Platform — Software Cluster Design (Part 2) and Software Cluster Integration (Part 1)

## Purpose

This section completes the **Software Cluster Design** use case (associating content elements, top-down and bottom-up design scenarios) and introduces the **Software Cluster Integration** use case, covering the build of Adaptive Software for test environments, the creation of the Execution Manifest, and the specification of Function Group configurations and Process configurations.

## Scope & Boundaries

**Section 2.9.3–2.9.5 — SW Cluster Design (cont.)** covers:
- `Associate content elements`: registering Process Design Descriptions, diagnostic addresses, and uploadable elements in the SW Cluster Design Description
- Top-down SW Cluster Design usage scenario (starting from System Design)
- Bottom-up SW Cluster Design usage scenario (starting from Application Design)

**Section 2.10–2.10.2 — Software Cluster Integration (Part 1)** covers:
- Overview of Software Cluster Integration and its major activities
- `Build SW for test environment` (linking binaries for test)
- `Create Execution Manifest` (Define Execution Manifest, Function Group Configuration, Process Configuration)

## Key Concepts

| Term | Definition |
|------|------------|
| Associated uploadable elements | Artifact within SW Cluster Design Description registering all required uploadable elements (Machine Design, Process Design Descriptions, etc.) associated with the software cluster. |
| Software Cluster Description | Integration-time deliverable containing Executables, Execution Manifests, Service Instance Manifests, Machine Manifests, and Diagnostic Mappings for a deployed software cluster. The target-uploaded artifact (as opposed to the design-phase SW Cluster Design Description). |
| Execution Manifest | Integration-time deliverable specifying how Executables are instantiated as OS Processes on a Machine. Includes Process Configuration, Function Group Configuration, and execution dependencies. |
| Process Configuration | Top-level element of the Execution Manifest; references the Executable, defines startup configuration, scheduling policies, timeouts, and associates the Process to a Function Group and a specific Machine. |
| Function Group Configuration | Defines Function Groups as state-machines for a set of cohesive Process instances. A Process associates to exactly one Function Group. Platform-level software may use the standardized "MachineFG" Function Group. |
| Adaptive Software Glue Code | Integration-time generated code including serialization source code, service proxy and skeleton implementations, etc. Produced alongside or instead of design-time Generated Items for the specific build. |
| Adaptive Software Binary | Final linked executable per Executable Description; produced by Build SW for test/target environment. |
| Diagnostic Manager Binary | Binary for the Diagnostic Manager module, produced alongside Adaptive Software Binaries during integration. |
| UCM | Update and Configuration Management — the platform module responsible for uploading and installing Adaptive Software Packages on a Machine. |

## Architecture

**SW Cluster Design — Associate content elements** (Figure 2.26):
```
Application Design Description ─┐
Machine Design ─────────────────┼──► Associate content elements ──► Associated uploadable elements
Process Design Description ─────┘

Diagnostic Design ──────────────────► Associate Diagnostic Address and Contribution ──► SW Cluster Design Description
```

**SW Cluster Design — Top-down** (Figure 2.27):
```
System Topology Description  ──┐
Software Cluster Description  ─┤
Vehicle Software Architecture  ┘
                    │
    ┌───────────────────────────────────────────────────────────────────┐
    │ SW Cluster Design (top-down approach)                             │
    │  1. Define Service Instance                                       │
    │  2. Define SW Cluster with Communication Endpoints                │
    │  3. Map Service Instance                                          │
    │  4. Associate Content (+ Associate Diagnostic Address)            │
    └───────────────────────────────────────────────────────────────────┘
    Outputs: Service Instance Description, Software Cluster Description with SW Black-Box,
             Service Instance Mapping, Associated Items
```

**SW Cluster Design — Bottom-up** (Figure 2.28):
```
Application Design ──────────────────────────────────────────────────────
 (Executable Description, SW Interaction, SW Component, Process Design)
                    │
    ┌───────────────────────────────────────────────────────────────────┐
    │ SW Cluster Design (bottom-up approach)                            │
    │  1. Define Service Instance (from Application Design endpoints)   │
    │  2. Define SW Cluster with Communication Endpoints                │
    │  3. (Map Service Instance — already resolved)                     │
    │  4. Associate Content                                             │
    └───────────────────────────────────────────────────────────────────┘
    Outputs: Service Instance Description, Service Deployment Description,
             Software Cluster Description with SW Black-Box, Service Instance Mapping, Associated Items
```

**Software Cluster Integration overview** (Figure 2.29):
Major activities:
1. `Build SW for test environment` → `Adaptive Software Binary`, `Diagnostic Manager Binary`
2. `Define Execution Manifest` → `Execution Manifest` (with `Function Group Configuration` + `Process Configuration`)
3. `Create or Finalize Service Instance Manifest` → `Service Instance Manifest`
4. `Configure Platform Modules` → `Platform Module Configuration`
5. `Integrate Diagnostics` → `Diagnostic Mappings for Adaptive SW`

All contribute to `Software Cluster Description`.

## Requirements

| Req ID | Requirement | Rationale |
|--------|-------------|-----------|
| TR_AMETH_00205 | An integrator takes source code and/or object code delivered as Adaptive Software Implementation by the software development organization and binds them together to build an (Adaptive) Executable targeting a specific Machine. This activity does NOT include instantiation (binding of Executable to a Process context). | Separates the build activity (creating the binary) from the instantiation activity (configuring how the binary runs as a process). |
| TR_AMETH_00016 | Development of serialization properties: how data in service interfaces shall be serialized for transport on the network, especially important for SOME/IP communication between CP and AP. For SOME/IP: alignment, length field configuration for arrays and structures. Serialization code may be generated as Adaptive Software Generated Item (during development) or as Adaptive Software Glue Code (during integration). | Correct serialization is required for interoperability between AP and CP nodes on the same vehicle network. |
| TR_AMETH_00017 | Service proxy and skeleton signatures are generated as header files for Service Interfaces before software development begins. The implementation (preferably) shall be generated during integration time as Adaptive Software Glue Code considering the applicable serialization properties. | Defers the binding of serialization implementation to integration time, where the exact serialization properties are known. |
| TR_AMETH_00018 | The (adaptive) Executable is built from application-level or platform-level Adaptive Software Object Code together with a main function (part of Adaptive Software Source Code). Adaptive Software Glue Code (serialization, proxy/skeleton implementations) and all necessary libraries are generated, compiled, and linked. | Defines the complete set of inputs required to produce a valid Adaptive Software Binary. |
| TR_AMETH_00004 | Creation of the Execution Manifest: the integrator's `Define Execution Manifest` specifies how Executables are instantiated by OS Processes. Instantiation binds an Executable to the context of specific Processes. The Execution Manifest includes Process Configuration defining startup configurations, Function Group association, and dependencies. Different Processes may start the same Executable with different startup configurations depending on Function Group states. | Provides the mechanism for configuring runtime behavior of Executables on a Machine without modifying the binary. |
| TR_AMETH_00022 | Function Group Configuration defines Function Groups as state-machines for a set of cohesive Executable instances (Processes) likely having run-time interdependencies. A Function Group itself does not depend on Processes; each Process specifies its association to exactly one Function Group. Platform-level software may use the standardized "MachineFG" Function Group. | Enables coordinated lifecycle management of groups of related processes, analogous to a system state machine. |
| TR_AMETH_00024 | Define the instantiation of an (adaptive) Executable for a specific purpose on a specific Machine in terms of a Process Configuration. An executable may be instantiated several times with different startup behavior in arbitrary order. Multiple Processes are needed for concurrent instances of the same Executable. | Supports multi-instance deployment of the same software component with different configurations (e.g., redundant ADAS functions). |
| TR_AMETH_00025 | For each Process, the startup behavior can depend on one or more states of the same Function Group. The Process may have different startup behavior in different Function Group states (e.g., varying scheduling priority or execution dependencies). If an Executable runs in multiple Processes, multiple Function Groups may be effective. | Enables state-dependent activation patterns (e.g., different startup sequences for normal operation vs. degraded mode). |
| TR_AMETH_00026 | The Execution Manifest specifies the Process Configuration with: startup configuration of the associated Executable; association to exactly one Function Group with dependencies on its states; dependencies to other processes; timeouts and resource demand; scheduling policies. | Defines the complete set of integration-time configuration parameters for a deployed Process. |
| TR_AMETH_00216 | Process Configuration is Machine-specific; the Execution Manifest shall include a Process-to-Machine mapping. | Ensures that the integration-time configuration explicitly ties a Process to its target Machine, preventing misconfiguration in multi-Machine scenarios. |

## API / Interface

| Element | Kind | Description |
|---------|------|-------------|
| Execution Manifest | Deliverable | Specifies Process Configuration including executable reference, Function Group association, startup configuration, dependencies, timeouts, scheduling. Part of Software Cluster Description. |
| Process Configuration | Artifact (extends Execution Manifest) | Top-level element of Execution Manifest; references executable and is the unit of deployment on the AUTOSAR Adaptive Platform; refers to a POSIX process. |
| Function Group Configuration | Artifact (extends Execution Manifest + Application Design Description) | Defines the state-machine structure of a Function Group with its states and participating Process associations. |
| Adaptive Software Glue Code | Artifact | Integration-time generated serialization code, proxy/skeleton implementations, and other binding-specific code produced by the integrator. |

## Behavior & Constraints

**SW Cluster Design — top-down dependencies:**
- Application Design can only start after `Software Cluster Description with SW Black-Box` specifies the communication endpoints.
- `Define SW Interaction` in Application Design preferably uses Service Instance Description.
- `Map Service Instance` requires detailed Executable Descriptions and Process Designs from Application Design.

**SW Cluster Design — bottom-up:**
- All service instance and communication endpoint information is already available from Application Design at the start of Software Cluster Design.
- The bottom-up approach immediately allows `Map Service Instance` to be finalized.

**Software Cluster Integration constraints:**
- A Process can start exactly one Executable, but an Executable may be started by any number of Processes in arbitrary order.
- `Build SW for test environment` anticipates and enables the deployment-time `Build SW for target runtime environment`.
- Adaptive Software Glue Code (e.g., proxy/skeleton implementations) is produced by/for the integrator, not the software developer.
- `Define Execution Manifest` consumes `Machine Manifest` and `Process Design Description`; it shall include the Process-to-Machine mapping.
- Function Group states drive process startup behavior: a process may behave differently (different scheduling, different dependencies) in different Function Group states.

## Rationale & Design Notes

**Why is there a "test environment" build separate from the "target runtime" build?**
Test environments often differ from target Machines (different OS, different hardware, simulation frameworks). The `Build SW for test environment` activity allows software to be integrated and tested before the target Machine hardware is available. The test build may require additional Adaptive Software Glue Code specific to the test environment. The target runtime build (done during Software Packaging) produces the final deployable binary.

**Why does the Execution Manifest specify scheduling policies and timeouts?**
Unlike CP's RTOS task configuration (which is part of the ECU software image), AP's process-level scheduling and resource constraints are specified in the Execution Manifest, which is uploaded as part of the Software Package. This allows these parameters to be tuned in the field without recompiling the application binary, supporting OTA-driven parameter optimization.

**Why is the Function Group association exclusive (one Process, one Function Group)?**
The exclusive binding simplifies state management: the Execution Manager only needs to track one state machine per Process. If a Process needed to participate in multiple Function Groups simultaneously, conflict resolution between contradictory state transitions would become complex. The exclusive model is a deliberate simplification that the design notes acknowledge may require multiple Processes if multiple Function Group associations are needed.

**Why is the Process-to-Machine mapping in the Execution Manifest?**
In multi-Machine scenarios, the same Execution Manifest content might theoretically be deployed to different Machines. Making the Machine association explicit prevents a Process from accidentally running on the wrong Machine. This is especially important when a Software Cluster spans multiple Machines (e.g., a distributed function with components on Machine A and Machine B).

## Implementation Notes for C++

The Adaptive Software Glue Code (produced during integration) typically includes:
- SOME/IP serialization code for each data type used in service interfaces (alignment, length field configuration from Service Deployment Description)
- Service proxy class implementations (the application-facing API wrapping the network transport)
- Service skeleton class implementations (the provider-side API dispatching network requests to application handlers)

These are typically generated by AUTOSAR toolchains from the Service Interface Description + Service Deployment Description, not hand-coded.

## Open Points / TBDs

- The exact format and content of Adaptive Software Glue Code is platform-implementation-specific.
- The `MachineFG` Function Group for platform-level software is defined in SWS Execution Management [12]; its exact state set is standardized there.
- The diagnostic address assignment and contribution association workflow between OEM and Tier 1 is described at a high level but not fully formalized.

## Cross-References

- **Source:** AUTOSAR_AP_TR_Methodology R25-11, §2.9.3–§2.10.2 (pp. 65–74)
- **Related specs:**
  - [12] SWS Execution Management (SWS_EM_CONSTR_02556 for MachineFG)
  - [5] AUTOSAR Manifest Specification
  - [13] Specification of Update and Configuration Management (UCM)
- **Implements:** TR_AMETH_00205, TR_AMETH_00016, TR_AMETH_00017, TR_AMETH_00018, TR_AMETH_00004, TR_AMETH_00022, TR_AMETH_00024, TR_AMETH_00025, TR_AMETH_00026, TR_AMETH_00216
- **ARXML:** Software Cluster Description, Execution Manifest, Process Configuration, Function Group Configuration, Adaptive Software Glue Code
