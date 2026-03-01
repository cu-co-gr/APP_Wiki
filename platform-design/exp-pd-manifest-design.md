---
title: "Manifest Design"
slug: "exp-pd-manifest-design"
doc_source: "AUTOSAR_AP_EXP_PlatformDesign"
doc_version: "R25-11"
doc_type: "EXP"
page_range: "29-33"
section_ids: ["4.4", "4.5", "4.6", "4.7", "4.8"]
cluster: "PlatformDesign"
tags: ["Manifest", "Application-Design", "Execution-Manifest", "Service-Instance-Manifest", "Machine-Manifest", "ARXML", "deployment", "SOME/IP", "E2E", "ResourceGroup", "FunctionGroup"]
related: ["exp-pd-architecture-overview", "exp-pd-execution-management", "exp-pd-communication-management"]
depends_on: ["exp-pd-architecture-overview"]
implements: []
arxml_refs: ["ApplicationDesign", "ExecutionManifest", "ServiceInstanceManifest", "MachineManifest"]
uml_artifacts: [{"figure": "Figure 4.6", "description": "AP development workflow", "extraction_method": "pending_vision"}]
status: "extracted"
extraction_date: "2026-02-28"
confidence: "high"
notes: ""
---

# Manifest Design

## Purpose
A Manifest is a piece of AUTOSAR model description (ARXML) that is uploaded to an AUTOSAR AP product to configure it, potentially alongside binary artifacts such as executable code. The Manifest concept partitions configuration into distinct lifecycle phases, allowing different stakeholders (application designers, integrators, machine configurators) to work independently without coupling to a single monolithic configuration artifact.

## Scope & Boundaries
Covers the four Manifest kinds: Application Design (§4.5), Execution Manifest (§4.6), Service Instance Manifest (§4.7), and Machine Manifest (§4.8). Does not cover the internal model details of each kind — those are specified in AUTOSAR_AP_TPS_ManifestSpecification. Does not cover ARXML produced for CP-only aspects of a mixed vehicle project.

## Key Concepts
| Term | Definition |
|------|------------|
| **Manifest** | AUTOSAR model description (ARXML) uploaded to an AP product for configuration purposes |
| **Application Design** | Design-phase description of data types, service interfaces, persistency, crypto, PHM, and time base interfaces — deployment-independent |
| **Execution Manifest** | Deployment-phase manifest bundled with an executable; specifies startup configuration, resource group assignments, and dependencies |
| **Service Instance Manifest** | Bundled with executable code; specifies how service-oriented communication is configured for a specific transport (e.g., SOME/IP), including E2E and security protection |
| **Machine Manifest** | Describes deployment configuration of the AP instance itself (network, service discovery, machine states, function groups, PHM, Crypto, TS, hardware resources) |
| **Application Design** | Design artefacts independent of specific deployment; enable reuse across deployments |
| **ResourceGroup** | OS-level resource quota (CPU time, memory) assigned to application processes via the Execution Manifest |
| **FunctionGroup** | A group of applications whose lifecycle is managed together; state transitions are driven by State Management |
| **System Design** | AUTOSAR methodology concept covering both CP and AP software components in a single model, with signal-to-service mapping |

## Architecture
Figure 4.6 (pending vision extraction) illustrates the AP development workflow. The four Manifest kinds map to distinct phases:

1. **Application Design** — created during application development; deployment-independent; consumed by generator tools to produce Execution and Service Instance Manifests.
2. **Execution Manifest** — bundled with the executable binary; consumed by [[exp-pd-execution-management|Execution Management]] at startup to instantiate and configure processes.
3. **Service Instance Manifest** — bundled with the executable binary; consumed by [[exp-pd-communication-management|Communication Management]] to configure service-oriented communication on the network layer.
4. **Machine Manifest** — bundled with the AP stack software; consumed by the platform during machine initialisation.

The AUTOSAR Methodology additionally supports a **System Design** model that covers both AP and CP software components in one model, enabling service-oriented communication between platforms and signal-to-service mapping (bridging signal-based CP communication with SOA-based AP communication).

## Requirements
| Req ID | Requirement | Rationale |
|--------|-------------|-----------|
| — | Manifests must be partitioned into at least Application Design, Execution, Service Instance, and Machine kinds | Different manifest elements are relevant in entirely different development phases; a single Manifest is not appropriate |
| — | The Execution Manifest must be bundled with the executable code | Integration of executables onto the machine requires co-located deployment information |
| — | The Service Instance Manifest must be bundled with the executable code | Service communication configuration must be consistent on both provider and requester sides |
| — | Machine Manifest must be bundled with AP stack software | Machine configuration is independent of any specific application |

## API / Interface
| Element | Kind | Description |
|---------|------|-------------|
| Application Design | ARXML model | Data types, service interfaces, persistency/crypto/PHM/TS interface definitions; deployment-independent |
| Execution Manifest | ARXML model | Startup configuration, startup options, access roles, machine/function-group state dependencies, resource group assignments |
| Service Instance Manifest | ARXML model | Service interface deployment, service instance deployment credentials, E2E protection config, security protection config, Log and Trace config |
| Machine Manifest | ARXML model | Network connection, service discovery, machine states, function groups, FC configurations (OS users, Crypto, PHM, TS), hardware resource documentation |

## Behavior & Constraints

### Application Design covers:
- Data types for software design and implementation
- Service interfaces as the pivotal element for SOA
- Persistency, crypto, PHM, and Time Base interface definitions
- Serialisation properties for network data
- Client and server capability descriptions
- Application groupings for deployment ease

Artefacts from Application Design are **deployment-independent** and can be reused across different deployment scenarios.

### Execution Manifest covers:
- **Startup configuration**: startup options, access roles, dependencies on machine states and/or function group states
- **Resource Management**: resource group assignments (CPU time and memory quotas)

Allows the same application software to be:
- Instantiated multiple times on the same machine, or
- Deployed to several machines and instantiated per machine

### Service Instance Manifest covers:
- Service interface deployment (how a service is represented on a specific communication technology, e.g., SOME/IP)
- Service instance deployment (credentials for the communication technology)
- E2E protection configuration
- Security protection configuration
- Log and Trace configuration

Communication infrastructure must behave consistently on both provider and requester sides — the Service Instance Manifest ensures this.

### Machine Manifest covers:
- Network connection configuration (static IP address, DHCP)
- Service discovery configuration (SOME/IP IP port and multicast address)
- Machine state definitions
- Function group definitions
- FC implementation configurations (e.g., OS user rights list)
- Crypto platform module configuration
- Platform Health Management configuration
- Time Synchronization configuration
- Available hardware resource documentation (RAM, processor cores)

## Rationale & Design Notes
The primary motivation for splitting the Manifest into multiple kinds is the **temporal separation** of development phases. A single Manifest would couple artefacts from application design (early phase) with machine configuration (late integration phase), making independent development workflows impractical. By separating them, application designers, system integrators, and machine configurators can work on their respective artefacts without interfering with each other.

The Application Design is kept deployment-independent so that the same application implementation can be reused in different deployment scenarios (e.g., same executable deployed on different machines with different SOME/IP endpoints).

In a typical mixed vehicle project, AUTOSAR AP and CP coexist. The System Design model bridges both by allowing CP signal-based communication to be mapped to AP service-based communication within a single coherent model.

## Implementation Notes for C++
Not specified in source.

## Open Points / TBDs
Not specified in source.

## Cross-References
- **Source:** AUTOSAR_AP_EXP_PlatformDesign R25-11, §4.4–4.8
- **Related specs:**
  - AUTOSAR_AP_TPS_ManifestSpecification [5] — normative model details for all Manifest kinds
  - AUTOSAR_AP_SWS_ExecutionManagement [6] — normative use of Execution Manifest
  - AUTOSAR_AP_SWS_CommunicationManagement [15] — normative use of Service Instance Manifest
- **Implements:** N/A
- **ARXML:** ApplicationDesign, ExecutionManifest, ServiceInstanceManifest, MachineManifest
