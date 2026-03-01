---
title: "Adaptive Methodology Library — Software Cluster Integration"
slug: "tr-meth-methodology-library-pp123-132"
doc_source: "AUTOSAR_AP_TR_Methodology"
doc_version: "R25-11"
doc_type: "TR"
page_range: "123-132"
section_ids: ["3.10", "3.10.1", "3.10.2"]
cluster: "Methodology"
tags: ["methodology-library", "software-cluster-integration", "task-definition", "work-product", "build-sw", "execution-manifest", "configure-platform-modules", "service-instance-manifest", "integrate-diagnostics", "software-cluster-description", "adaptive-software-binary", "diagnostic-manager-binary", "diagnostic-mappings", "function-group-configuration", "process-configuration", "glue-code", "platform-module-configuration", "ARXML", "SPEM", "POSIX"]
related: ["tr-meth-methodology-library-pp113-122", "tr-meth-methodology-library-pp133-139"]
depends_on: []
implements: []
arxml_refs: []
uml_artifacts: []
status: "extracted"
extraction_date: "2026-02-28"
confidence: "high"
notes: "Covers the formal task and work product definitions for Software Cluster Integration (§3.10) — all 5 tasks and 10 work products including the Software Cluster Description deliverable and its full inheritance tree."
---

# Adaptive Methodology Library — Software Cluster Integration

## Purpose

This section provides the formal Methodology Library definitions for the **Software Cluster Integration** method content package (§3.10). It is the most artifact-rich integration phase in the AP methodology, producing the complete Software Cluster Description that is the basis for Software Packaging and OTA deployment.

## Scope & Boundaries

**§3.10 — Software Cluster Integration** covers 5 tasks and 10 work products:

Tasks:
1. Build SW for test environment
2. Define Execution Manifest
3. Configure Platform Modules
4. Create or Finalize Service Instance Manifest
5. Integrate Diagnostics

Work Products:
1. Software Cluster Description (Deliverable)
2. Adaptive Software Binary (Artifact)
3. Diagnostic Manager Binary (Artifact)
4. Diagnostic Mappings for Adaptive SW (Deliverable)
5. Execution Manifest (Deliverable)
6. Service Instance Manifest (Deliverable)
7. Function Group Configuration (Artifact)
8. Adaptive Software Glue Code (Artifact)
9. Platform Module Configuration (Artifact)
10. Process Configuration (Artifact)

## Key Concepts

| Term | Definition |
|------|------------|
| Software Cluster Description | Deliverable — the description for a Software Cluster made up of manifests and executables. Contains Executable(s), Execution Manifest(s), Service Instance Manifest(s), Machine Manifest(s), and Diagnostic Mapping(s). From UCM perspective: the bundle uploaded together for installation. Extended by: Diagnostic Mappings for Adaptive SW, Execution Manifest, Platform Module Configuration, Service Instance Manifest. |
| Adaptive Software Binary | Artifact — the final linked executable containing one or more software components. Produced by both Build SW for test environment and Build SW for target runtime environment. |
| Diagnostic Manager Binary | Artifact — the compiled Diagnostic Manager binary. Produced alongside Adaptive Software Binaries. Extends Adaptive Software Package. |
| Diagnostic Mappings for Adaptive SW | Deliverable — maps parts of the diagnostic protocol to one or more service port instances of a particular Executable instance. Defined per TR_AMETH_00212. Extended by SW to Diagnostics Interaction Description. Extends Software Cluster Description. Produced by Integrate Diagnostics. |
| Execution Manifest | Deliverable — specifies all properties of one Process that executes on a specific Machine. References modes of the Process in startup configuration. Extended by: Function Group Configuration, Process Configuration. Extends Software Cluster Description. |
| Process Configuration | Artifact (extends Execution Manifest) — top-level element of the Execution Manifest; references an Executable. Unit of deployment on the AUTOSAR Adaptive Platform; refers to a POSIX process. Includes Process-to-Machine-Mapping. |
| Function Group Configuration | Artifact (extends Execution Manifest AND Application Design Description) — configuration of Function Groups defining state-machines for cohesive Process sets. |
| Service Instance Manifest | Deliverable — defines and configures required and provided service instances per transport layer, including search/offer criteria for service discovery. Extends Software Cluster Description. |
| Platform Module Configuration | Artifact — machine-specific configuration settings for platform modules (OS, Log and Trace, DoIP, NM module). Extends Application Design Description, Machine Manifest, and Software Cluster Description. |
| Adaptive Software Glue Code | Artifact — integration-time generated code (serialization, proxy/skeleton implementations, etc.). In/out relationship with Build SW for test environment. |
| Process Configuration | Artifact (extends Execution Manifest) — top-level element of the Execution Manifest; references the Executable. Unit of deployment; refers to a POSIX process. Includes Process-to-Machine-Mapping. |

## Architecture

**Software Cluster Integration — Task-to-work-product relationships:**

| Task (Table #) | Consumes | In/out | Produces |
|---|---|---|---|
| Build SW for test environment (3.73) | Adaptive Software Implementation (1) | Adaptive Software Glue Code (1) | Adaptive Software Binary (1), Diagnostic Manager Binary (1) |
| Define Execution Manifest (3.74) | Machine Manifest (1), Process Design Description (1) | — | Execution Manifest (1) |
| Configure Platform Modules (3.75) | — | — | Platform Module Configuration (1) |
| Create or Finalize Service Instance Manifest (3.76) | Service Instance Description (1), Service instance mapping (1) | — | Service Instance Manifest (1) |
| Integrate Diagnostics (3.77) | Diagnostic Design (1) | — | Diagnostic Mappings for Adaptive SW (1) |

**Software Cluster Integration — Work product inheritance:**
```
Software Cluster Description (Deliverable)
  ├── Diagnostic Mappings for Adaptive SW (Deliverable, extends SCD)
  │     └── SW to Diagnostics Interaction Description (extends DiagMappings)
  ├── Execution Manifest (Deliverable, extends SCD)
  │     ├── Function Group Configuration (Artifact, extends Execution Manifest + App Design Description)
  │     └── Process Configuration (Artifact, extends Execution Manifest)
  ├── Platform Module Configuration (Artifact, extends SCD + Machine Manifest + App Design Description)
  └── Service Instance Manifest (Deliverable, extends SCD)

Adaptive Software Binary (Artifact, extends Adaptive Software Package)
Diagnostic Manager Binary (Artifact, extends Adaptive Software Package)
Adaptive Software Glue Code (Artifact — standalone, no extension hierarchy)
```

**Define Execution Manifest task detail (Table 3.74):**
- Associate Process with Process Design: create the reference from an actual Process to its Process Design placeholder used during design phase.
- Define the instantiation of executables (multiple instantiations with different startup parameters → different Processes).
- Define Function Groups as state-machines for cohesive Process sets with run-time interdependencies.
- Define Execution Dependencies to function group states (for platform-level software to MachineFG; between Processes for start/stop sequencing).
- Define Startup Configuration: program arguments, environment variable settings, etc.
- Create security Event references to report a Security Event from a Process.

**Configure Platform Modules task detail (Table 3.75):**
- Configure OS (resource groups, timer granularity).
- Define Machine-specific configuration settings for platform modules listed in chapter "Create Platform Module Configuration".

## Requirements

| Req ID | Requirement | Rationale |
|--------|-------------|-----------|
| (Table 3.73) | Build SW for test environment: during development, running software in a test environment (differing from target) allows testing at an earlier stage. May require additional Adaptive Software Glue Code. Consumes: Adaptive Software Implementation (1). In/out: Adaptive Software Glue Code (1). Produces: Adaptive Software Binary (1), Diagnostic Manager Binary (1). | Formal library entry establishing the test build task, acknowledging its dependency on glue code that may differ from the production build. |
| (Table 3.74) | Define Execution Manifest: provides information required to deploy an application onto the AUTOSAR Adaptive Platform. Consumes: Machine Manifest (1), Process Design Description (1). Produces: Execution Manifest (1). Full task description covers: Process-to-Process Design association; executable instantiation; Function Group definition; execution dependencies; startup configuration; security event references. | Formal library entry with the most detailed description of any integration task, reflecting its central role in Process lifecycle management. |
| (Table 3.75) | Configure Platform Modules: configures the platform modules of the adaptive stack. Produces: Platform Module Configuration (1). No explicit consumes specified. | Formal library entry for platform module configuration, with the configuration targets described in the task description text. |
| (Table 3.76) | Create or Finalize Service Instance Manifest: service deployment and instance IDs must be system-wide unambiguous; configuration may be prepared during Software Cluster Design and must be finalized during Software Cluster Integration. Consumes: Service Instance Description (1), Service instance mapping (1). Produces: Service Instance Manifest (1). | Establishes the formal finalization responsibility: service instance configuration started in SW Cluster Design must be completed here. |
| (Table 3.77) | Integrate Diagnostics: a relation between a particular diagnostic mapping and a particular Process must be established. Mappings prepared during Diagnostic Design must be finalized at Integrate Diagnostics per TR_AMETH_00212. Consumes: Diagnostic Design (1). Produces: Diagnostic Mappings for Adaptive SW (1). | Formal library entry establishing Integrate Diagnostics as the final step that resolves the Process Design proxy to a concrete Process for all diagnostic mappings. |
| (Table 3.78) | Software Cluster Description: a SoftwareCluster may contain Executable(s), Execution Manifest(s), Service Instance Manifest(s), Machine Manifest(s), and Diagnostic Mapping(s). From UCM perspective: identifies a bundle of software artifacts uploaded together for installation. May be structured into sub-blocks to enable update campaigns. Both definitions match: the bundle uploaded together forms the set of installed software entities addressed by the same diagnostic address. Extended by: Diagnostic Mappings for Adaptive SW, Execution Manifest, Platform Module Configuration, Service Instance Manifest. | Formal definition of the primary integration output artifact, reconciling the development perspective (software structure) with the UCM perspective (installation unit). |
| (Table 3.82) | Execution Manifest: specifies all properties of one Process executing on a specific Machine. References modes in startup configuration. Process is the top-level element (references executable, POSIX process). Mode-dependent Startup Configuration per process per machine mode. Execution Dependencies definition. Extended by: Function Group Configuration, Process Configuration. | Formal definition combining the Execution Management specification with the methodology work product description. |
| (Table 3.87) | Process Configuration: the Process is the top-level element of the Execution Manifest and references an executable. It is the unit of deployment on the AUTOSAR Adaptive Platform and refers to a POSIX process. Includes Process-to-Machine-Mapping. Extends: Execution Manifest. | Formal definition explicitly identifying the POSIX process as the deployment unit, linking methodology to OS concepts. |
| (Table 3.86) | Platform Module Configuration: includes configuration for OS (resource groups, timer granularity), Log and Trace functional cluster (machine-specific), DoIP (machine-specific), and NM module (machine-specific). Extends: Application Design Description, Machine Manifest, Software Cluster Description. | The triple-extension of Platform Module Configuration reflects that it simultaneously contributes to application design context, machine manifest, and software cluster — spanning three layers. |

## API / Interface

**Package paths:**

| Element | Package Path |
|---|---|
| All SW Cluster Integration tasks | AUTOSARRoot::M2::Methodology::AdaptiveMethodology::SWClusterIntegration |
| Software Cluster Description | AUTOSARRoot::M2::Methodology::AdaptiveMethodology::SWClusterIntegration |
| Adaptive Software Binary | AUTOSARRoot::M2::Methodology::AdaptiveMethodology::SWPackaging (note: different package) |
| Diagnostic Manager Binary | AUTOSARRoot::M2::Methodology::AdaptiveMethodology::SWClusterIntegration |
| Diagnostic Mappings for Adaptive SW | AUTOSARRoot::M2::Methodology::AdaptiveMethodology::SWClusterIntegration |
| Execution Manifest | AUTOSARRoot::M2::Methodology::AdaptiveMethodology::SWClusterIntegration |
| Service Instance Manifest | AUTOSARRoot::M2::Methodology::AdaptiveMethodology::SWClusterIntegration |
| Function Group Configuration | AUTOSARRoot::M2::Methodology::AdaptiveMethodology::SWClusterIntegration |
| Adaptive Software Glue Code | AUTOSARRoot::M2::Methodology::AdaptiveMethodology::SWClusterIntegration |
| Platform Module Configuration | AUTOSARRoot::M2::Methodology::AdaptiveMethodology::SWClusterIntegration |
| Process Configuration | AUTOSARRoot::M2::Methodology::AdaptiveMethodology::SWClusterIntegration |

Note: `Adaptive Software Binary` is classified under SWPackaging package even though it is also produced by `Build SW for test environment` in SWClusterIntegration.

## Behavior & Constraints

**Software Cluster Description library constraints:**
- `Software Cluster Description` has no explicit "Consumed by" relationships in the library tables — it is the terminal deliverable of the integration phase, consumed by the packaging phase (not formally linked within the library as defined in this document).
- No explicit "kind" is specified for `Software Cluster Description` — this is unusual; all other major deliverables have a kind specified (ARXML, etc.).

**Adaptive Software Binary library constraints:**
- `Adaptive Software Binary` extends `Adaptive Software Package` (from SW Packaging package) despite being produced by integration-phase tasks. This reflects that the binary is part of both the integration output (test binary) and the packaging output (target binary).
- Produced by both `Build SW for target runtime environment` (1:1) and `Build SW for test environment` (1:1).

**Function Group Configuration library constraints:**
- `Function Group Configuration` extends **two** deliverables simultaneously: `Application Design Description` (from Application Design package) and `Execution Manifest` (from SW Cluster Integration package). This dual extension makes it accessible from both design-time and integration-time access patterns.

**Platform Module Configuration library constraints:**
- `Platform Module Configuration` extends **three** deliverables: `Application Design Description`, `Machine Manifest`, and `Software Cluster Description`. This triple extension is the widest inheritance span of any artifact in the library.

## Rationale & Design Notes

**Why does Adaptive Software Binary belong to the SWPackaging package despite being produced during integration?**
The binary is produced during integration (for test) and during packaging (for target runtime). Its placement in SWPackaging reflects that the final, deployable binary is a packaging-phase artifact. The test binary shares the same work product type but is an integration-phase output. This is a modeling compromise that avoids creating two separate work product types for essentially the same artifact.

**Why does Software Cluster Description have no explicit "kind" metadata?**
The `Software Cluster Description` is a composite deliverable whose content spans multiple artifact kinds (ARXML manifests, binary executables, generated code). Unlike simpler artifacts, it cannot be characterized as a single kind. The library deliberately leaves the kind unspecified to acknowledge this heterogeneous nature.

**Why does Platform Module Configuration extend three different deliverables?**
Platform Module Configuration is a cross-cutting concern that needs to be accessible from three different structural contexts:
- From `Application Design Description`: because platform module configuration is linked to application-level deployment (e.g., PHM configuration depends on application checkpoint definitions)
- From `Machine Manifest`: because platform modules are machine-specific
- From `Software Cluster Description`: because platform modules are part of the installable software cluster

The triple extension allows toolchains and models to navigate from any of these three starting points to find the relevant platform module configurations.

**Why is Function Group Configuration linked to both Application Design Description and Execution Manifest?**
Function Group Configuration is defined at integration time (it is part of the Execution Manifest), but it has direct design-time significance: application designers need to know which Function Group states their Processes will participate in. By extending Application Design Description, the Function Group Configuration can be referenced during Application Design activities that plan for Function Group participation.

## Implementation Notes for C++

The `Execution Manifest` and `Process Configuration` collectively define how C++ executables are launched as POSIX processes:
- Program arguments → passed to `int main(int argc, char* argv[])`
- Environment variables → set in the process environment before launch
- Scheduling policies → may be configured via OS-specific calls after process start
- Execution dependencies → enforced by the Execution Manager before allowing a process to proceed past its initialization phase

## Open Points / TBDs

- `Software Cluster Description` has no specified kind; the actual encoding (ARXML manifest + binary payload container) is platform-implementation-specific.
- The relationship between `Adaptive Software Glue Code` (Artifact, in/out) and the resulting binary is not formalized as a Produces relationship — glue code is consumed by the link step but not modeled as a separate consumed input.
- `Adaptive Software Glue Code` has no description, brief description, or kind in the library table (Table 3.85), indicating this artifact definition is minimal and may be elaborated in future releases.

## Cross-References

- **Source:** AUTOSAR_AP_TR_Methodology R25-11, §3.10 (pp. 123–132)
- **Related specs:**
  - Tables 3.73–3.87 in the source document
  - [12] SWS Execution Management (defines MachineFG and standardized Function Group states)
  - [13] Specification of UCM (Software Cluster as installation unit)
  - TR_AMETH_00212 (diagnostic mapping design tasks referenced by Integrate Diagnostics)
- **Implements:** All TR_AMETH items from §3.10 (cross-references to §2.10)
- **ARXML:** Execution Manifest, Service Instance Manifest, Diagnostic Mappings for Adaptive SW, Function Group Configuration, Process Configuration, Platform Module Configuration (all ARXML); Software Cluster Description (unspecified kind); Adaptive Software Binary, Diagnostic Manager Binary, Adaptive Software Glue Code (non-ARXML, kind unspecified)
