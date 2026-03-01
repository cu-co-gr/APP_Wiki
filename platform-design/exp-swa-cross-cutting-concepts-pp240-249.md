---
title: "Cross-Cutting Concepts: Platform Entities, Manifest Types, Diagnostics Deployment, and Error Handling (pp 240-249)"
slug: "exp-swa-cross-cutting-concepts-pp240-249"
doc_source: "AUTOSAR_AP_EXP_SWArchitecture"
doc_version: "R25-11"
doc_type: "EXP"
page_range: "240-249"
section_ids: ["13.1", "13.2", "13.3", "13.4", "13.5", "13.6", "13.7", "13.8", "13.9", "13.10", "13.11", "13.12"]
cluster: "PlatformDesign"
tags:
  - "CrossCuttingConcepts"
  - "PlatformEntities"
  - "FunctionGroup"
  - "FunctionGroupState"
  - "SoftwareCluster"
  - "SoftwarePackage"
  - "Machine"
  - "Manifest"
  - "ApplicationDesign"
  - "ExecutionManifest"
  - "ServiceInstanceManifest"
  - "MachineManifest"
  - "DiagnosticsDeployment"
  - "DiagnosticContributionSet"
  - "ErrorHandling"
  - "Process"
  - "StartupConfiguration"
  - "ExecutionManagement"
  - "StateManagement"
  - "PlatformHealthManagement"
related:
  - "exp-swa-cross-cutting-concepts"
  - "exp-swa-cross-cutting-concepts-pp250-259"
  - "exp-swa-cross-cutting-concepts-pp260-269"
  - "exp-swa-deployment-view"
depends_on: []
implements: []
arxml_refs:
  - "SoftwareCluster"
  - "ModeDeclarationGroup"
  - "ModeDeclaration"
  - "Process"
  - "StartupConfig"
  - "DiagnosticContributionSet"
uml_artifacts:
  - figure: "13.1"
    caption: "Overview of platform entities and their logical relationships"
    extraction_method: "pending_vision"
  - figure: "13.2"
    caption: "Exemplary Software Cluster during application design"
    extraction_method: "pending_vision"
  - figure: "13.3"
    caption: "Impact of exemplary Software Cluster during runtime"
    extraction_method: "pending_vision"
  - figure: "13.4"
    caption: "Example defining a single diagnostic address for the whole Machine"
    extraction_method: "pending_vision"
  - figure: "13.5"
    caption: "Example using one diagnostic address for each Software Cluster"
    extraction_method: "pending_vision"
status: "extracted"
extraction_date: "2026-03-01"
confidence: "high"
notes: "Covers §13.1 Overview of Platform Entities (Figure 13.1: SoftwarePackage, SoftwareCluster, Executable, Process, FunctionGroup, FunctionGroupState, StartupConfiguration, PhmSupervision, SupervisionCheckpoint); §13.2 Function Group (ModeDeclarationGroup); §13.3 Function Group State (ModeDeclaration, Machine State Off/Startup/Shutdown/Restart); §13.4 Software Cluster (packaging, versioned dependencies, DiagnosticContributionSet reference, non-runtime entity); §13.5 Machine (hardware abstraction, virtualization agnostic); §13.6 Manifest (three partitions: Application Design, Execution Manifest, Service Instance Manifest, Machine Manifest); §13.7 Application Design; §13.8 Execution Manifest; §13.9 Service Instance Manifest; §13.10 Machine Manifest; §13.11 Diagnostics Deployment (shared vs per-cluster diagnostic address scenarios, Figures 13.4-13.5); §13.12 Error Handling (Error/Violation/Corruption/FailedDefaultAllocation taxonomy)."
---

# Cross-Cutting Concepts: Platform Entities, Manifest Types, Diagnostics Deployment, and Error Handling (pp 240-249)

## Purpose

This section documents the foundational cross-cutting concepts of the AUTOSAR Adaptive Platform that span multiple Functional Clusters: the platform entity model (Software Package, Software Cluster, Function Group, Process, Startup Configuration, Supervision), the Machine abstraction, the four-partition Manifest model (Application Design, Execution Manifest, Service Instance Manifest, Machine Manifest), the diagnostics deployment model, and the error handling taxonomy (Error, Violation, Corruption, failed default allocation).

## Scope & Boundaries

Covers §13.1 (Platform Entity overview), §13.2 (Function Group), §13.3 (Function Group State), §13.4 (Software Cluster design and packaging), §13.5 (Machine), §13.6 (Manifest overview and three partitions), §13.7 (Application Design), §13.8 (Execution Manifest), §13.9 (Service Instance Manifest), §13.10 (Machine Manifest), §13.11 (Diagnostics Deployment: DiagnosticContributionSet, shared vs per-cluster address scenarios), §13.12 (Error Handling: Error/Violation/Corruption/FailedDefaultAllocation).

## Key Concepts

| Term | Definition |
|------|------------|
| Software Package | Digitally signed installable unit managed by Update and Configuration Management; contains exactly one Software Cluster. |
| Software Cluster | Configuration grouping entity: refers to a set of Executables, Processes, and Function Groups for a given purpose; packaged into one Software Package; has version and optional dependency constraints on other Software Clusters; not a runtime entity. |
| Executable | The executable file holding executable code for the Machine; referenced by one or more Processes. |
| Process | Runtime unit of execution; references an Executable and provides Startup Configurations for different Function Group States; multiple Processes per Executable are possible. |
| Startup Configuration | Configuration for how a Process starts in a specific Function Group State: parameters, scheduling priority, resource constraints. |
| Function Group | Meta-class ModeDeclarationGroup; logical grouping of Processes that together provide a certain functionality (e.g. an application or a service). The Machine State is a special Function Group grouping all Platform processes. |
| Function Group State | Meta-class ModeDeclaration; defines which Processes of a Function Group are running and with what configuration. Machine State defines at minimum: Off, Startup, Shutdown, Restart. |
| PhmSupervision | PHM entity referring to Supervision Checkpoints; defines rules (logical sequence, deadlines) for process supervision. |
| Supervision Checkpoint | A point in a process's control flow that the process must report to PHM to demonstrate liveness and correctness. |
| Machine | AUTOSAR abstraction for the hardware a platform instance runs on; virtualization-agnostic (can be physical, fully virtualized, para-virtualized, OS-level container, or any other virtualized environment). One AUTOSAR AP instance runs per Machine. |
| Manifest | A piece of AUTOSAR model description that configures an AP product and is uploaded to the platform, potentially with executable artifacts. Subdivided into four kinds. |
| Application Design | Manifest partition describing design-related aspects (data types, service interfaces, persistency interfaces, crypto access, PHM access, time base access, serialization properties); deployment-independent. |
| Execution Manifest | Manifest partition bundled with executable code; specifies deployment of an application onto the AP (startup configuration, resource management, resource group assignments). |
| Service Instance Manifest | Manifest partition bundled with executable code; specifies how service-oriented communication is configured for specific transport protocols (service interface deployment, E2E, security, Log and Trace). |
| Machine Manifest | Manifest partition bundled with the platform software; configures the machine itself (network, service discovery, machine states, function groups, FC implementations, crypto, PHM, TimeSync, hardware resources). |
| DiagnosticContributionSet | Bundles a set of diagnostic model elements and specifies a physical diagnostic address (and optional functional addresses); may be shared across Software Clusters or unique per cluster. |
| Error | Inability of an ARA API function to fulfill its specified purpose; often caused by invalid/unexpected input; recoverable — shall be handled by the application. |
| Violation | Consequence of failed pre/post-conditions of internal ARA state; non-recoverable; leads to immediate process termination. |
| Corruption | Consequence of corrupted system resources (stack/heap overflow, hardware memory flaw); non-recoverable; leads to immediate process termination. |
| Failed Default Allocation | Inability of ARA's default memory allocation to satisfy an allocation request (e.g. insufficient free memory). |

## Architecture

### Platform Entity Relationships (Figure 13.1)

```
Update and Configuration Management
└── Software Package [1]
    └── Software Cluster [1]
        ├── Executable [1..*]
        └── Process [0..*]
            └── Startup Configuration [1..*]
                └── applies to → Function Group State [1..*]

State Management
└── Function Group [2..*]
    └── Function Group State [1..*]
        └── +state → Process [via StartupConfig]

Execution Management
└── controls → Process lifecycle (per Function Group State)

Platform Health Management
└── PhmSupervision [1..*]
    └── Supervision Checkpoint [1..*]
        └── reported by → Process (Adaptive Application) at runtime
```

### Software Cluster Design vs Runtime (Figures 13.2 and 13.3)

```
Application Design (ARXML model):
  SoftwareCluster_a
  ├── Executable_e1
  ├── Process_p1 (→ cfg1: StartupConfig → fg1: FunctionGroup → off/normal/degraded states)
  └── (per-cluster Manifest)

  SoftwareCluster_b
  ├── Executable_e2
  ├── Process_p2 (→ cfg2: StartupConfig → fg2: FunctionGroup → off/normal states)
  └── (per-cluster Manifest)

Runtime (Execution Management merges all installed Software Package Manifests):
  :ExecutionManagement
  ├── fg1 EM Configuration (from SoftwareCluster_a + platform)
  │   ├── off state → (no processes)
  │   ├── normal state → launches p1 with cfg1
  │   └── degraded state → launches p1 with cfg1 (degraded params)
  └── fg2 EM Configuration (from SoftwareCluster_b)
      ├── off state → (no processes)
      └── normal state → launches p2 with cfg2

Note: SoftwareCluster has NO runtime entity. Only Processes are runtime entities.
```

### Manifest Partition Model

```
Development artifacts (ARXML):
├── Application Design     [deployment-independent; data types, ServiceInterfaces, PersistencyInterfaces]
├── Execution Manifest     [bundled with executable; startup config, resource groups]
├── Service Instance Manifest [bundled with executable; transport config, E2E, security, DLT]
└── Machine Manifest       [bundled with platform software; network, discovery, states, HW resources]

Uploaded to Machine at deployment time:
├── Execution Manifest → Execution Management
├── Service Instance Manifest → Communication Management
└── Machine Manifest → Platform Functional Clusters
```

### Diagnostics Deployment Scenarios (Figures 13.4 and 13.5)

```
Scenario 1: Single shared diagnostic address for entire Machine
  Platform Core SC (PLATFORM_CORE) ──┐
  Platform SC (PLATFORM)             ├──→ shared: DiagnosticContributionSet
  App SC_1 (APPLICATION_LAYER)       │     diagnosticAddress = 0x1234
  App SC_2 (APPLICATION_LAYER)       ┘

Scenario 2: One diagnostic address per Software Cluster
  Platform Core SC ──→ DiagnosticContributionSet (addr = 0x03)
  Platform SC      ──→ DiagnosticContributionSet (addr = 0x04)
  App SC_1         ──→ DiagnosticContributionSet (addr = 0x01)
  App SC_2         ──→ DiagnosticContributionSet (addr = 0x02)

Intermediate scenarios between these extremes are also valid.
A distributed DiagnosticContributionSet is merged internally by the AP
(during installation or at Diagnostic Management daemon startup).
```

### Error Handling Taxonomy

```
ARA API call outcome
├── Success → normal result
├── Error → recoverable; invalid/unexpected input
│   └── Application is responsible for handling
├── Violation → non-recoverable; failed ARA pre/post-conditions
│   └── Immediate process termination; usually caused by API misuse or Manifest inconsistency
├── Corruption → non-recoverable; system resource corruption (stack/heap, hardware fault)
│   └── Immediate process termination; usually caused by faulty hardware
└── Failed Default Allocation → cannot satisfy memory allocation request
    └── Behavior is implementation-specific (typically process termination)
```

## Requirements

| Req ID | Requirement | Rationale |
|--------|-------------|-----------|
| (implicit) | A Function Group and its associated entities shall be part of only one Software Cluster. | Function Groups spanning multiple Software Clusters are invalid; this ensures clean package boundaries. |
| (implicit) | A Software Cluster is not a runtime entity; it is a configuration/deployment grouping only. | Runtime entities are Processes and Executables; the Software Cluster model has no corresponding runtime representation. |
| (implicit) | All Processes related to Functional Clusters of the AUTOSAR AP shall be referenced only in Software Clusters of category PLATFORM_CORE or PLATFORM. | Enables APPLICATION_LAYER Software Clusters to be developed independently of the platform internals. |
| (implicit) | If a Functional Cluster needs multiple logical instances, its implementation should use a single physical (daemon) process. | Simplifies the deployment model; logical multiplicity is handled within the daemon, not by multiple OS processes. |
| (implicit) | A Machine Manifest shall document available hardware resources (RAM, processor cores). | Execution Management and resource management require knowledge of available hardware. |
| (implicit) | Errors (recoverable) shall be handled by the application. | ARA API errors represent recoverable conditions; the application is responsible for retry or degradation logic. |
| (implicit) | Violations and Corruptions (non-recoverable) shall result in immediate process termination. | These conditions indicate compromised ARA internal state or hardware corruption; continued execution is unsafe. |

## API / Interface

### Manifest Partition Focus Areas

| Manifest Kind | Focus Areas |
|--------------|-------------|
| Application Design | Data types; ServiceInterfaces; Persistency Interfaces; Crypto access definitions; PHM access; Time Base access; serialization properties; client/server capability descriptions; application grouping. |
| Execution Manifest | Startup configuration (options, access roles); Function Group State dependencies; Resource Management / resource group assignments. |
| Service Instance Manifest | Service interface deployment (technology-specific: SOME/IP etc.); Service instance deployment (credentials); E2E protection configuration; Security protection configuration; Log and Trace configuration. |
| Machine Manifest | Network connection configuration (static IP, DHCP); Service discovery configuration (SOME/IP port, multicast address); Machine states; Function Groups; Functional Cluster implementation configuration; Crypto platform module; PHM configuration; TimeSync configuration; Hardware resource documentation. |

### DiagnosticContributionSet Deployment Model

| Element | Description |
|---------|-------------|
| diagnosticAddress | Physical diagnostic address assigned to one or more Software Clusters. |
| functionalAddresses | Optional functional diagnostic addresses. |
| DiagnosticCommonElement[] | Diagnostic model elements (e.g. DIDs, DTCs) contributed by this set. |
| DiagnosticServiceTable[] | References to diagnostic service tables in scope for this set. |
| Merge strategy | Multiple DiagnosticContributionSets referencing the same address are merged by the AP internally at installation or daemon startup. |

## Behavior & Constraints

- Execution Management **merges** Startup Configuration contributions from all installed Software Packages at runtime. There is no single monolithic configuration file; each Software Cluster contributes its own partial configuration.
- A Software Cluster may depend on other Software Clusters; dependencies are expressed as version constraints. UCM enforces these constraints during installation.
- The Machine abstraction is virtualization-agnostic: a Machine may be a physical SoC, a VM, a container, or any other compute environment. Exactly one AUTOSAR AP instance runs per Machine.
- A single chip may host one or more Machines; multiple chips may also form a single Machine if the AP implementation supports it.
- Application Design artifacts are **not necessarily deployed** to the machine; they exist to aid the definition of Execution Manifests and Service Instance Manifests.
- In a distributed DiagnosticContributionSet scenario, each Software Cluster includes its own partial diagnostic configuration objects (e.g. DID configuration); the Diagnostic Management daemon merges these at startup.
- Violations and Corruptions are expected to be very rare in production. A Violation typically indicates API misuse or Manifest inconsistency that quality assurance should have caught. A Corruption typically indicates hardware failure.

## Rationale & Design Notes

The separation of the Manifest into four partitions reflects the different phases of a development project:

1. **Application Design** is created during architecture/design phase, shared between AP and CP development, and does not change for different deployment targets.
2. **Execution Manifest** is created during integration for a specific deployment scenario (it controls instantiation).
3. **Service Instance Manifest** is created when a specific communication technology (SOME/IP, DDS) is selected for deployment.
4. **Machine Manifest** is created when the target hardware (Machine) is known.

This separation maximizes reuse: the same Application Design and Executable can be deployed to multiple Machines with different Execution Manifests, without modifying application code.

The Software Cluster non-runtime-entity design is intentional: it keeps the configuration model clean (a deployment concept) separate from the runtime model (Processes and Executables). Only Processes and their parent Executables exist at runtime; Execution Management merges all installed Software Cluster configurations transparently.

The three-tier Error/Violation/Corruption taxonomy provides a clear framework for application developers: only Errors need to be handled; Violations and Corruptions are developer/hardware bugs that terminate the process. This removes ambiguity about when an application must attempt recovery vs when it cannot.

## Implementation Notes for C++

- ARA API functions return `ara::core::Result<T>` (or `ara::core::Future<T>` for async) to represent the Error path. Violations and Corruptions are represented by `ara::core::Abort` or `std::terminate` being called internally by the ARA implementation.
- Process startup options from `StartupConfig.processArgument` are passed as `argv` to the process main function by Execution Management.
- `StartupConfig.schedulingPolicy` and `schedulingPriority` are applied by Execution Management via POSIX `pthread_setschedparam` or equivalent OS calls during process creation.
- Function Group State names (e.g. "Off", "Startup", "Shutdown", "Restart" for Machine State) are referenced by ara::exec API calls for state transitions (`ara::exec::StateClient::SetState`).

## Open Points / TBDs

- The exact format of Software Cluster version constraints (dependency version ranges) is specified in the UCM and Manifest specifications, not in this document.
- The behavior of the AP when a Functional Cluster uses multiple logical instances through a single physical daemon is implementation-specific; AUTOSAR only recommends this pattern, not mandates it.
- Figure 13.3 illustrates Execution Management's configuration merge conceptually; the exact merge algorithm is implementation-specific.

## Cross-References

- **Source:** AUTOSAR_AP_EXP_SWArchitecture R25-11, §13.1-§13.12
- **Related specs:** [9] AUTOSAR Specification of Manifest (Application Design, Execution Manifest, Service Instance Manifest, Machine Manifest detailed definitions); AUTOSAR Execution Management specification; AUTOSAR UCM specification (Software Package/Cluster installation); AUTOSAR Diagnostic Manager specification (DiagnosticContributionSet); AUTOSAR PHM specification (PhmSupervision, Supervision Checkpoints)
- **Implements:** Platform Entity model; Manifest partition taxonomy; Diagnostics deployment model; Error handling taxonomy
- **ARXML:** SoftwareCluster, ModeDeclarationGroup (Function Group), ModeDeclaration (Function Group State), Process, StartupConfig, DiagnosticContributionSet
