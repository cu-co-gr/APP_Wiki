---
title: "Use Cases for the Adaptive Platform — Software Cluster Integration (Part 2) and Software Packaging"
slug: "tr-meth-use-cases-pp75-82"
doc_source: "AUTOSAR_AP_TR_Methodology"
doc_version: "R25-11"
doc_type: "TR"
page_range: "75-82"
section_ids: ["2.10.3", "2.10.4", "2.10.5", "2.11", "2.11.1", "2.11.2"]
cluster: "Methodology"
tags: ["software-cluster-integration", "software-packaging", "service-instance-manifest", "platform-module-configuration", "diagnostic-mapping", "adaptive-software-package", "SW-package-description", "update-campaign", "UCM", "OTA", "over-the-air-update", "vehicle-package", "back-end-server", "initial-machine-setup"]
related: ["tr-meth-use-cases-pp65-74", "tr-meth-methodology-library-pp83-92"]
depends_on: []
implements: []
arxml_refs: []
uml_artifacts:
  - figure: "Figure 2.30"
    caption: "Software Cluster Integration (part 2) — tasks and work products overview"
    extraction_method: "pending_vision"
  - figure: "Figure 2.31"
    caption: "Software Packaging — tasks and work products overview"
    extraction_method: "pending_vision"
  - figure: "Figure 2.32"
    caption: "Conceptual relation of SoftwareCluster and Software Package"
    extraction_method: "pending_vision"
  - figure: "Figure 2.33"
    caption: "Conceptual view on an update campaign"
    extraction_method: "pending_vision"
status: "extracted"
extraction_date: "2026-02-28"
confidence: "high"
notes: "Covers the completion of Software Cluster Integration (§2.10.3–§2.10.5: Platform Module Configuration, Service Instance Manifest, Integrate Diagnostics) and Software Packaging (§2.11: SW Package, update campaign, initial machine setup, OTA deployment)."
---

# Use Cases for the Adaptive Platform — Software Cluster Integration (Part 2) and Software Packaging

## Purpose

This section completes the **Software Cluster Integration** use case (Platform Module Configuration, Service Instance Manifest creation, and Diagnostic Integration) and describes the **Software Packaging** use case, which covers wrapping completed Software Clusters into Adaptive Software Packages for OTA distribution, managing update campaigns, and the initial machine setup required to receive and install software packages.

## Scope & Boundaries

**Section 2.10.3–2.10.5 — Software Cluster Integration (cont.)** covers:
- `Create Platform Module Configuration`: configuring platform modules for a Software Cluster
- `Create or Finalize Service Instance Manifest`: finalizing service instance IDs and port mappings
- `Integrate Diagnostics`: finalizing diagnostic port-to-process mappings

**Section 2.11 — Software Packaging** covers:
- The conceptual relationship between SoftwareCluster and Adaptive Software Package
- `Define SW Package` (TR_AMETH_00006, TR_AMETH_00206, TR_AMETH_00218, TR_AMETH_00219, TR_AMETH_00222, TR_AMETH_00223)
- `Specify update campaign` (TR_AMETH_00220, TR_AMETH_00221)
- Update campaign execution (TR_AMETH_00031, TR_AMETH_00223, TR_AMETH_00224, TR_AMETH_00225)
- Initial machine setup (TR_AMETH_00031)

## Key Concepts

| Term | Definition |
|------|------------|
| Platform Module Configuration | Machine-specific runtime configuration for a platform module (OS, COM, CRYPTO, DoIP, GTS, DLT, IAM, IDS, NM, OS, PER, PHM, UCM). Added to the Machine Manifest as part of Software Cluster Integration. |
| Service Instance Manifest | Integration-time deliverable specifying finalized service instance IDs, discovery properties (SOME/IP offer/find criteria), and Service Instance to Port Prototype mappings. Part of Software Cluster Description. |
| Diagnostic Mappings for Adaptive SW | Completely filled-in artifact mapping diagnostic resources (events, data, conditions, indicators, memory destinations, operation cycles, security levels, SW services) to specific port instances in specific Process contexts. |
| Adaptive Software Package | The deployment-ready artifact wrapping a Software Cluster for OTA upload. Contains SW Package Description, Adaptive Software Binaries, and Diagnostic Manager Binary, with Software Package Manifest and Signature. |
| SW Package Description | Container artifact describing how software artifacts (one or more Software Clusters) are structured for deployment via UCM. |
| Update Campaign | A coordinated set of changes (add, update, remove) to Adaptive Software Packages for a whole vehicle. Consists of VehicleRolloutSteps, each with UcmSteps, each with SoftwarePackageSteps. |
| Update Campaign Description | Formal model of an update campaign, specifying which packages are installed/removed on which UCM instances, and in what order. |
| Back-end Server | OEM-managed server holding the repository of Adaptive Software Packages for distribution to vehicles in the field. |
| SoftwareCluster | The integration-time set of installed software entities (manifests, data, processes running executables) that form a logical group addressable by a shared diagnostic address. From UCM perspective: the bundle uploaded together. |
| Initial Machine Setup | Activity to prepare a Machine to receive and install Adaptive Software Packages; requires at minimum UCM and its dependencies (diagnostic communication module) to be pre-installed. |

## Architecture

**Software Cluster Integration (Part 2)** (Figure 2.30):
```
SW Cluster Design Description ─┐
Diagnostic Design ─────────────┼──► Configure Platform Modules ──► Platform Module Configuration
Adaptive Software Implementation┘
                                      │
                                      │──► Integrate Diagnostics ──► Diagnostic Mappings for Adaptive SW
                                      │                                         │
                                      │──► Build SW for test environment         │
                                      │         │                                │
                                      │   Adaptive Software Binary          Diagnostic Manager Binary
                                      │
                                      └──► (all contribute to) Software Cluster Description ──► Machine Manifest
```

**Software Packaging** (Figure 2.31 / 2.32):
```
Software Cluster ─────────────────────────────────────────────────────────────────────────
   Software Cluster Manifest (Execution Manifest + Service Instance Manifest + ...)
   Software Cluster Signature
          │
          ▼
Adaptive Software Package
   Software Package Manifest
   Software Package Signature
   SW Package Description
   Adaptive Software Binary + Diagnostic Manager Binary
```

**Update Campaign structure** (Figure 2.33):
```
Vehicle Package
  VehicleRolloutStep 1 ──► [UCM3 + UCM1 + UCM2 + UCM4] with restart/reboot
  VehicleRolloutStep 2 ──► [UCM1] with reboot
  VehicleRolloutStep 3 ──► [UCM2] with reboot
Each UcmStep contains SoftwarePackageSteps (parallel or sequential: SWP1 || SWP2, etc.)
```

## Requirements

| Req ID | Requirement | Rationale |
|--------|-------------|-----------|
| TR_AMETH_00028 | Based on System Topology Description (preferably shared by OEM at system design time), an integrator defines instances of deployed service interfaces and decides whether each is provided or consumed. Service Instance Manifest includes service discovery properties for search or offer criteria. For SOME/IP: provided instance IDs must be unique in the vehicle (or beyond for OTA). | Unique instance IDs are required for correct SOME/IP service discovery across the entire vehicle fleet. |
| TR_AMETH_00029 | Provided and required Service Instances are allocated to a Machine hosting the Executables implementing them. The Service Instance to Machine mapping considers the applicable communication connector of the Machine, including technology-specific properties of communication endpoints (e.g., SOME/IP TCP/IP configuration). | Binds the service topology design to the actual physical network configuration of the target Machine. |
| TR_AMETH_00033 | Service instances must be mapped to their representation in adaptive software via Service Instance to Port Prototype mapping, which also specifies the OS Process of the Executable exposing the Port. This decouples service implementation from configuration and allows run-time tailoring. | Enables run-time reconfiguration of service topology without recompiling application code. |
| TR_AMETH_00213 | Different instances of a particular application software (different Processes using the same Executable) may require different diagnostic mappings. A relation between a particular diagnostic mapping and a particular Process must be established. At design time, ProcessDesign acts as a proxy. The final step (Associate Diagnostic Mapping with Process Design) at Integrate Diagnostics produces a completely filled Diagnostic Mappings for Adaptive SW. | Resolves the Process-level ambiguity in diagnostic mappings that cannot be resolved at design time because actual Processes do not exist until integration. |
| TR_AMETH_00006 | Software is deployed to a Machine by means of Adaptive Software Packages. This means: (1) associated software artifacts are compiled, built, and added as SW package payload; (2) Adaptive Software Packages are provided by an OEM-specific Back-end server accessible by Machines in the field. | Establishes the OTA deployment mechanism as the primary software delivery channel for AP Machines. |
| TR_AMETH_00206 | Creating an Adaptive Software Package requires: creating a SW Package Description; collecting and structuring all software artifacts; modeling dependencies between Software Cluster Descriptions; developing installation instructions; creating the Adaptive Software Package; managing the database of Adaptive Software Packages. | Defines the complete set of activities needed to produce a deployable Adaptive Software Package from integration artifacts. |
| TR_AMETH_00218 | Create an initial SW Package Description: main input is the OEM's SW Cluster Design Description. This task creates a new SW Package Description and transfers the structure and entries of the SW Cluster Design Description into it. | Establishes the SW Package Description from the design-phase artifact, providing traceability from design to deployment. |
| TR_AMETH_00219 | Collect all software artifacts belonging to a SoftwareCluster: identify necessary artifacts (with versions), check for deviations between required and actual Sub Software Clusters, collect belonging artifacts into separate baskets, execute receiving inspection (optional), store incoming artifacts in a repository. | Ensures all required artifacts are present and at correct versions before creating the final package. |
| TR_AMETH_00222 | Create the Adaptive Software Package: format and update strategy (complete or delta) are implementation-specific and not standardized by AUTOSAR. Handles compilation of Software Cluster Description and SW Package Description into the Adaptive Software Package. OEM/supplier-specific breakdown. | Acknowledges that the physical package format is not standardized, allowing different OEMs to use their own packaging infrastructure. |
| TR_AMETH_00220 | Model dependencies between SoftwareClusters of any category: check if dependencies given by SW Cluster Design Description are still valid, determine changes between actual and required dependencies, re-model SW Package Description if needed. | Dependencies between software clusters (e.g., platform modules needed before applications) must be correctly modeled to ensure safe sequential installation. |
| TR_AMETH_00221 | Develop installation instructions: control UCM behavior during update. Instructions can be 'add/update' or 'remove'. Defined per Software Cluster Description. May include developing update campaigns (optional). | UCM needs explicit instructions per software cluster to know whether to install new software, update existing software, or remove a package. |
| TR_AMETH_00224 | Management of Adaptive Software Packages: once SW Package Descriptions and payload are created, they are ready for deployment via Adaptive Software Package to Machines in the field. May be stored in a back-end server repository. Management of this repository is OEM-specific and not further detailed. | Repository management is a logistical concern specific to each OEM's fleet management infrastructure. |
| TR_AMETH_00031 | Setting up an initial machine: obtain a Machine capable of uploading and installing Adaptive Software Packages. Requires at minimum: (1) install selected OS; (2) install necessary Platform modules (at least UCM and diagnostic communication module) to enable subsequent OTA updates. Inputs include selected OS, Machine Manifest, Machine Design, Platform/Application Executables, Execution Manifests, Service Instance Manifests, and possibly DEXT. | Defines the bootstrapping process that makes a new Machine OTA-capable, which is a prerequisite for all subsequent field updates. |
| TR_AMETH_00225 | Provision of Adaptive Software Packages: a Back-end server may provide sophisticated business logic (specific package versions, change sets between versions). Upload procedure handling follows diagnostic standards to some extent. Package format and update strategy are not standardized. | Acknowledges that the OTA delivery infrastructure is OEM-specific and outside AUTOSAR's standardization scope. |

## API / Interface

| Element | Kind | Description |
|---------|------|-------------|
| Service Instance Manifest | Deliverable | Contains finalized service instance IDs, service discovery offer/find criteria, and Service Instance to Port Prototype mappings. Part of Software Cluster Description. Uploaded to Machine. |
| Adaptive Software Package | Deliverable | Deployment container: includes SW Package Description (with Software Package Manifest + Signature) and Software Cluster payload (binaries, manifests, Cluster Signature). |
| SW Package Description | Artifact | Describes the deployment structure (one or more Software Clusters) and installation instructions. |
| Update Campaign Description | Deliverable | Formal model of a coordinated multi-Machine, multi-package update campaign with ordering and restart semantics. |
| Diagnostic Mappings for Adaptive SW | Deliverable | Fully completed port-to-process diagnostic resource mapping; finalized at Integrate Diagnostics. Part of Software Cluster Description. |

## Behavior & Constraints

**Service Instance Manifest creation constraints:**
- Finalization of Service Instance IDs in Service Instance Descriptions requires the Service Topology Description from System Topology Description.
- Service Instance Mappings must be enhanced with the OS Process (from Process Configuration) matching the Process Design Description used at design time.
- For SOME/IP: provided service instance IDs must be unique in the vehicle; for OTA-capable services, uniqueness must extend beyond the vehicle boundary.

**Integrate Diagnostics constraints:**
- Diagnostic mapping finalization (Associate Diagnostic Mapping with Process Design) is the final step that resolves the Process Design proxy to a concrete Process.
- The 10 types of diagnostic mappings (Clear Condition, Enable Condition, Event, Generic Service, Indicator, Memory Destination, Operation Cycle, Security Level, Service Data Identifier, SW Service) must all be addressed.

**Software Packaging constraints:**
- A SoftwareCluster focuses on the structure of the software itself; an Adaptive Software Package focuses on the logistics of software installation.
- A Software Cluster may be structured into sub-blocks (sub-SoftwareClusters) to enable piece-wise updates (analogous to CP's block-based update workflow).
- The format of the Adaptive Software Package (complete vs. delta) is implementation-specific and not standardized by AUTOSAR.
- Installation instructions control UCM behavior per Software Cluster Description.
- Initial machine setup requires at minimum: OS + UCM + diagnostic communication module.

**Update Campaign structure:**
A Vehicle Package contains ordered VehicleRolloutSteps. Each step contains UcmSteps specifying which UCM receives which Software Packages and what post-install action is required (restart or reboot). SoftwarePackageSteps within a UcmStep may be parallel (||).

## Rationale & Design Notes

**Why is the SoftwareCluster concept separate from the Adaptive Software Package?**
This separation reflects a deliberate architectural decision to separate structural concerns from logistical concerns:
- The SoftwareCluster defines "what software exists on this Machine" — its composition, manifests, diagnostics, and process structure.
- The Adaptive Software Package defines "how this software gets to the Machine" — its deployment container, installation instructions, version management, and signature.

By keeping them separate, AUTOSAR can standardize the SoftwareCluster structure while leaving the package format and OTA logistics to OEM-specific implementations.

**Why is the initial machine setup a separate methodological activity?**
Before any OTA update can be performed, a Machine must have the infrastructure to receive and install packages. This "bootstrapping" step is typically a one-time factory or end-of-line activity. It requires installing the OS and UCM via a non-OTA mechanism (e.g., direct flash), after which all subsequent updates can be performed OTA. The methodology explicitly calls this out to ensure it is not overlooked in the deployment planning.

**Why is the update campaign a vehicle-level concept?**
A vehicle may have many AP Machines that must be updated in a coordinated fashion. For example, installing a new driving function may require updating both the perception Machine and the control Machine atomically (or with specific ordering). The Vehicle Package / VehicleRolloutStep / UcmStep hierarchy provides the coordination model for cross-Machine update sequences, including ordering dependencies and restart/reboot semantics.

**Why is the Adaptive Software Package format not standardized by AUTOSAR?**
The package format is the "last mile" of the deployment pipeline and is tightly coupled to each OEM's fleet management infrastructure, back-end servers, and security architecture. Standardizing it would constrain OEM-specific innovations in OTA security, delta update strategies, and package management. AUTOSAR instead standardizes the Software Cluster content (manifests, configuration) that goes into any package, ensuring interoperability at the functional level without constraining the transport format.

## Implementation Notes for C++

Not specified in source.

## Open Points / TBDs

- Delta update format (incremental vs. full package) is explicitly left implementation-specific.
- The diagnostic communication module required for initial machine setup (UCM bootstrapping) is not further specified in this document.
- Back-end server business logic (version negotiation, change sets) is entirely OEM-specific.

## Cross-References

- **Source:** AUTOSAR_AP_TR_Methodology R25-11, §2.10.3–§2.11.2 (pp. 75–82)
- **Related specs:**
  - [5] AUTOSAR Manifest Specification (TPS_MANI)
  - [13] Specification of Update and Configuration Management (UCM)
- **Implements:** TR_AMETH_00028, TR_AMETH_00029, TR_AMETH_00033, TR_AMETH_00213, TR_AMETH_00006, TR_AMETH_00206, TR_AMETH_00218, TR_AMETH_00219, TR_AMETH_00222, TR_AMETH_00220, TR_AMETH_00221, TR_AMETH_00224, TR_AMETH_00031, TR_AMETH_00225
- **ARXML:** Service Instance Manifest, Diagnostic Mappings for Adaptive SW, Platform Module Configuration, SW Package Description, Update Campaign Description
