---
title: "Deployment View: Vehicle Software Deployment and Software Package Structure (pp 237-239)"
slug: "exp-swa-deployment-view"
doc_source: "AUTOSAR_AP_EXP_SWArchitecture"
doc_version: "R25-11"
doc_type: "EXP"
page_range: "237-239"
section_ids: ["12", "12.1", "12.2"]
cluster: "PlatformDesign"
tags:
  - "DeploymentView"
  - "SoftwarePackage"
  - "SoftwareCluster"
  - "PlatformCorePackage"
  - "PlatformPackage"
  - "ApplicationPackage"
  - "VUCM"
  - "UCM"
  - "OTA"
  - "Manifest"
  - "APPLICATION_LAYER"
  - "PLATFORM"
  - "PLATFORM_CORE"
related:
  - "exp-swa-runtime-view-pp234-236"
  - "exp-swa-cross-cutting-concepts"
depends_on: []
implements: []
arxml_refs:
  - "SoftwareCluster"
  - "SoftwareCluster.category"
uml_artifacts:
  - figure: "12.1"
    caption: "Exemplary vehicle software update scenario"
    extraction_method: "pending_vision"
  - figure: "12.2"
    caption: "Exemplary deployment of Software Packages on a Machine"
    extraction_method: "pending_vision"
status: "extracted"
extraction_date: "2026-02-28"
confidence: "high"
notes: "Chapter 12 Deployment View: vehicle-level OTA scenario (Backend → VUCM → UCM → Machine/ECU), Machine-level software package structure (Platform Core Package, Platform Package, Application Package; SoftwareCluster.category values APPLICATION_LAYER, PLATFORM, PLATFORM_CORE)."
---

# Deployment View: Vehicle Software Deployment and Software Package Structure (pp 237-239)

## Purpose

Chapter 12 provides an overview of exemplary deployment scenarios for the AUTOSAR Adaptive Platform. It describes constraints on supported deployments and key deployment patterns for vehicle-wide OTA updates and machine-level software package organisation.

## Scope & Boundaries

Covers §12.1 (vehicle software deployment: OTA scenario with Backend, VUCM, UCM, Machine, ECU) and §12.2 (deployment of Software Packages on a Machine: Platform Core Package, Platform Package, Application Package, and the rules governing their use based on SoftwareCluster.category).

## Key Concepts

| Term | Definition |
|------|------------|
| Vehicle Software Deployment | Scenario where an OTA Client (backend application) transfers Vehicle Packages over-the-air to VUCM, which then distributes Software Packages to individual Machines and ECUs within the vehicle. |
| Machine | A compute node running the AUTOSAR Adaptive Runtime, hosting one or more Functional Clusters and Adaptive Applications. |
| Software Package | The installable unit managed by UCM; contains software artifacts and configuration Manifests. |
| Software Cluster | A Manifest-level concept grouping software and configuration for a given purpose; each Software Cluster has a category attribute. |
| SoftwareCluster.category | Enumeration with values APPLICATION_LAYER, PLATFORM, and PLATFORM_CORE that determines packaging rules. |
| Platform Core Package | Exactly one per Machine; contains all required core components (OS, device drivers, Execution Management, State Management, UCM at minimum). Cannot be removed. |
| Platform Package | Optional packages containing additional Functional Clusters (e.g., Diagnostic Management, Cryptography). May be installed and removed as needed. |
| Application Package | Packages containing application components (SOFTWARE_CLUSTER.category = APPLICATION_LAYER). May be installed and removed as needed. |
| OTA Client | Application on the gateway Machine that receives Vehicle Packages from the backend and transfers them to VUCM. |
| Gateway Machine | A Machine running VUCM and often the OTA Client, acting as the in-vehicle update orchestrator. |
| Flashing Adapter | Component that installs software on non-Adaptive Platform targets (Classic Platform ECUs or 3rd-party systems). |

## Architecture

### Vehicle-Level Deployment (§12.1)

```
:Backend System          :Diagnostic Client
         |                       |
         |        Vehicle        |
         |    «device»           |
         |  gateway: Machine     |
         |    OTA Client ──────────────────────────────────────┐
         |    VUCM (daemon)                                     │
         |    UCM (daemon)                                      │
         |         │                                            │
         │         ├──────────────────────────┐                │
         │         ▼                          ▼                │
         │   machine1: Machine          ecu1: ECU              │
         │   :Adaptive Runtime         :Classic Platform        │
         │   UCM (daemon)              (Flashing Adapter)       │
         │   [manifest]                [manifest]               │
         └────────────────────────────────────────────────────┘
```

Vehicle Packages are transferred from the backend to VUCM via the OTA Client. VUCM controls the update process and distributes individual Software Packages to:
- Adaptive Platform Machines (via UCM on each Machine).
- Classic Platform ECUs (via Flashing Adapter using diagnostic routines).
- 3rd-party systems (via Flashing Adapter).

### Machine-Level Deployment (§12.2)

```
«device» Machine
├── «software package» Platform Core Package  [Multiplicity = 1, category = PLATFORM_CORE]
│   ├── Bootloader / Hypervisor
│   ├── Operating System
│   ├── Watchdog
│   ├── Execution Management (daemon)
│   ├── State Management (daemon)
│   └── Update and Configuration Management (daemon)
│   [note: self-contained; no dependencies on other SoftwareClusters]
│
├── «software package» Platform Package  [Multiplicity = *, category = PLATFORM]
│   ├── Diagnostic Management (daemon)
│   ├── Cryptography (daemon)
│   ├── Platform Health Management (daemon)
│   └── [other optional Functional Clusters]
│   [may depend on PLATFORM_CORE; may be installed/removed]
│
└── «software package» Application Package  [Multiplicity = *, category = APPLICATION_LAYER]
    ├── Adaptive Application 1
    ├── Adaptive Application 2
    └── [other application components]
    [may depend on any category; may be installed/removed]
```

Update and Configuration Management manages software on the Machine; it is also included in the Platform Core Package (bootstrapping circularity is resolved by the Platform Core Package being pre-installed and non-removable).

## Requirements

| Req ID | Requirement | Rationale |
|--------|-------------|-----------|
| (implicit) | There shall exist exactly one SoftwareCluster with category PLATFORM_CORE per Machine. | Ensures a unique, non-ambiguous core layer on each Machine. |
| (implicit) | The Platform Core Package shall include at minimum Execution Management, State Management, and UCM. | These are required to install any additional Software Packages; they must be present before any other software can be installed. |
| (implicit) | The SoftwareCluster with category PLATFORM_CORE shall be self-contained (no dependencies on other SoftwareClusters). | The core cannot depend on optional packages that may not be present; it must be installable from scratch. |
| (implicit) | A Platform Core Package shall not be removable. | Removing the core would leave the Machine in an unbootable state. |
| (implicit) | Software Clusters with category PLATFORM may depend on the PLATFORM_CORE Software Cluster. | Optional Functional Clusters require the core to be present. |
| (implicit) | Software Clusters with category APPLICATION_LAYER may depend on Software Clusters with any category. | Applications may rely on platform services of any kind. |
| (implicit) | The Platform Core Package and Platform Packages shall include all required Functional Cluster daemons and their configuration. | Frees Application Packages from needing to configure platform services. |

## API / Interface

Not applicable (deployment view describes structure, not APIs). Key Manifest meta-classes referenced:

| Element | Kind | Description |
|---------|------|-------------|
| SoftwareCluster | ARXML meta-class | Groups software artifacts and configuration for a given purpose; has category attribute (APPLICATION_LAYER, PLATFORM, PLATFORM_CORE). |
| SoftwareCluster.category | Attribute | Enumeration controlling packaging rules and dependency constraints. |
| Manifest | Configuration artifact | Packaged with each Software Package; describes startup configuration, process definitions, and inter-cluster interfaces. |

## Behavior & Constraints

- **Platform Core Package** constraints:
  - Multiplicity = 1 per Machine (exactly one).
  - Self-contained: no dependency on other Software Clusters.
  - Cannot be removed (UCM enforces this constraint).
  - Must include at least: Execution Management, State Management, UCM.

- **Platform Package** constraints:
  - Multiplicity = * (zero or more per Machine).
  - May depend on PLATFORM_CORE.
  - May be installed and removed as needed.
  - Must include all required daemon configuration (startup config, etc.) so Application Packages do not need to configure platform services.

- **Application Package** constraints:
  - Multiplicity = * (zero or more per Machine).
  - May depend on any category (APPLICATION_LAYER, PLATFORM, PLATFORM_CORE).
  - May be installed and removed as needed.

- The exact contents of the Platform Core Package are vendor- and project-specific; AUTOSAR only mandates the minimum set.

## Rationale & Design Notes

The three-layer package model (Core / Platform / Application) mirrors the separation of concerns in the platform architecture: the core layer provides the irreducible minimum for bootstrapping; the platform layer provides configurable services; the application layer provides business logic. This enables independent update cycles for each layer, which is critical for OTA update management.

The requirement that Platform Core be self-contained prevents circular dependency chains during installation: when a Machine is being provisioned for the first time, only the Platform Core Package can be assumed to be available, so it must include everything needed to bootstrap the update infrastructure (UCM).

Freeing Application Packages from platform configuration responsibilities (by requiring Platform/Core packages to include all daemon configuration) simplifies the application development process and reduces the risk of misconfiguration.

## Implementation Notes for C++

Not specified in source.

## Open Points / TBDs

- The concrete extend of the Platform Core Package is vendor and/or project specific; AUTOSAR specifies the minimum set only.
- VUCM's role on the gateway Machine implies a specific machine topology in most deployments, but alternative topologies (multiple VUCM instances, VUCM on non-gateway machines) are not excluded.

## Cross-References

- **Source:** AUTOSAR_AP_EXP_SWArchitecture R25-11, §12.1, §12.2
- **Related specs:** AUTOSAR UCM specification; AUTOSAR VUCM specification; Manifest specification [9]
- **Implements:** Deployment model and Software Package packaging rules
- **ARXML:** SoftwareCluster, SoftwareCluster.category (see Appendix A Table A.13)
