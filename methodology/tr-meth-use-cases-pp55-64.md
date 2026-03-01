---
title: "Use Cases for the Adaptive Platform — Machine Design, Machine Manifest, and Software Cluster Design (Part 1)"
slug: "tr-meth-use-cases-pp55-64"
doc_source: "AUTOSAR_AP_TR_Methodology"
doc_version: "R25-11"
doc_type: "TR"
page_range: "55-64"
section_ids: ["2.7", "2.7.1", "2.8", "2.9", "2.9.1", "2.9.2"]
cluster: "Methodology"
tags: ["machine-design", "machine-manifest", "software-cluster-design", "ECU-resource-description", "execution-manifest", "platform-module-configuration", "network-connector", "service-discovery", "service-instance", "service-deployment", "black-box", "SOME-IP", "UCM", "OS", "platform-module", "OEM", "tier-1"]
related: ["tr-meth-use-cases-pp45-54", "tr-meth-use-cases-pp65-74"]
depends_on: []
implements: []
arxml_refs: []
uml_artifacts:
  - figure: "Figure 2.22"
    caption: "Machine Design — tasks and work products overview"
    extraction_method: "pending_vision"
  - figure: "Figure 2.23"
    caption: "Machine Manifest — tasks and work products overview"
    extraction_method: "pending_vision"
  - figure: "Figure 2.24"
    caption: "Software Cluster Design (Part 1) — tasks and work products overview"
    extraction_method: "pending_vision"
  - figure: "Figure 2.25"
    caption: "Service instance mapping"
    extraction_method: "pending_vision"
status: "extracted"
extraction_date: "2026-02-28"
confidence: "high"
notes: "Covers Machine Design (§2.7), Machine Manifest (§2.8), and the first part of Software Cluster Design (§2.9, §2.9.1, §2.9.2) including service instance definition and mapping."
---

# Use Cases for the Adaptive Platform — Machine Design, Machine Manifest, and Software Cluster Design (Part 1)

## Purpose

This section describes three related use cases: **Machine Design** (configuring the network communication structure for a prospective Machine), **Machine Manifest** (producing the full machine-specific configuration including hardware resources and platform module setup), and the first part of **Software Cluster Design** (defining deployable software units with their service interfaces and service instance mappings).

## Scope & Boundaries

**Section 2.7 — Machine Design** covers:
- Configuration of network connections and service discovery for a Machine
- Work split between OEM (Network Endpoint Description) and Tier 1 (Machine Design)
- Top-down (from System Topology) and bottom-up (locally defined) usage scenarios

**Section 2.8 — Machine Manifest** covers:
- Machine Description (ECU-HW resource specification)
- Platform Module Configurations (OS, COM, CRYPTO, DoIP, GTS, DLT, IAM, IDS, NM, PER, PHM, UCM)
- Execution Manifest (see also Software Cluster Integration)

**Section 2.9 — Software Cluster Design (Part 1)** covers:
- Purpose and granularity of SW Cluster Design Description
- Task `Outline SW Cluster Design` (initial container setup, Black box of contained SW)
- Task `Define provided and required service instances` + Service Deployment Description / Service Instance Description
- Task `Map provided and required service instances to contained executables`

## Key Concepts

| Term | Definition |
|------|------------|
| Machine Design | Design-time proxy for a Machine. Defines and configures the network communication (network connections + service discovery) for a prospective Machine. |
| Machine Manifest | The complete machine-specific configuration deliverable. Includes Machine Description, Machine Design, Platform Module Configurations, and Execution Manifest references. |
| Machine Description | Describes the deployment content for Machine configuration independent of any service instances or applications; derived from ECU Resource Description. |
| ECU Resource Description | Description of hardware elements available on an ECU-HW (processing units, memories, sensors, actuators, pins). Provided by the ECU-HW manufacturer. |
| Platform Module Configuration | Machine-specific configuration for a platform module (e.g., OS resource groups, timer granularity; NM, DoIP, Log & Trace, CRYPTO, PHM settings). |
| SW Cluster Design Description | A formalized design artifact for a deployable software entity (software cluster), covering service instances, software component references, and diagnostic address. NOT uploaded to target; converted to Software Cluster Description at integration time. |
| Black box of contained SW | An artifact within SW Cluster Design Description specifying the communication endpoints (delegation ports) of the software cluster's enclosed software at early design stage, before Application Design is available. |
| Service Deployment Description | Deployment configuration for a service interface with respect to a transport layer. For SOME/IP: defines service interface ID, method IDs, event IDs, event groups — unambiguous in system context. |
| Service Instance Description | Configuration of provided or required service instances per transport layer. For SOME/IP: defines service instance ID (unambiguous in SOME/IP service interface ID context). |
| Service Instance Mapping | Artifact binding service instances to specific port instances in Process (design) context. |
| Network Connector Description | Part of Machine Design; describes the network addresses and communication connector configuration for a Machine. |
| Service Discovery Description | Part of Machine Design; configures service discovery message exchange (multicast IP addresses, UDP ports). |

## Architecture

**Machine Design** (Figure 2.22):
```
Network Endpoint Description (from System Design) ──► Define Machine Design
System Design ──────────────────────────────────────────────────────────────►
                                                        │
                                              Machine Design (deliverable)
                                                        │
                                    ┌───────────────────┘
                                    │
                         Map provided/required service instances
                         to contained executables
                                    │
                         ECU Resource Description ──► Define Machine Manifest
```

**Machine Manifest** (Figure 2.23):
```
ECU Resource Description ─────────┐
Machine Design ────────────────────┼──► Define Machine Manifest ──► Machine Manifest
                                   │         │
                              Configure Platform Modules ──► Platform Module Configuration
                              Define Execution Manifest ──► Execution Manifest
```

Machine Manifest includes:
- Machine Description
- Machine Design
- Platform Module Configurations for all applicable platform modules
- Execution Manifest (process configuration)

**Software Cluster Design — Part 1** (Figure 2.24):
```
Service Interface Description ──┐
SW Interaction Description ─────┤
Application Design Description ─┼──► Map provided/required service instances ──► Service Instance Mapping
Process Design Description ─────┤    to contained executables
System Topology Description ────┘

Service Interface Description ──┐
Service Topology Description ───┼──► Define provided/required service instances ──► Service Instance Description
System Topology Description ────┘                                                        │
                                                                           Service Deployment Description

Outline SW Cluster Design ──► SW Cluster Design Description + Black box of contained SW
```

**Service Instance Mapping** (Figure 2.25): Each service instance is mapped to a port in an Executable's SW Composition. The Black box of contained SW provides delegation ports as proxies for the actual SWC ports before Application Design is available. When Application Design is complete, the delegation port mapping is replaced by the actual port-in-process-context mapping.

## Requirements

| Req ID | Requirement | Rationale |
|--------|-------------|-----------|
| TR_AMETH_00003 | Configuration of the Machine is subdivided into two steps: (1) configuration of the communication structure of a prospective Machine (OEM as part of System Design or Tier 1 based on Network Endpoint Description shared by OEM), resulting in Machine Design; (2) configuration for deployment on real ECU-HW (Tier 1 integrator), resulting in Machine Manifest content. | Separates OEM-level network planning from Tier 1-level platform configuration, matching the typical supply chain work split. |
| TR_AMETH_00021 | Define and configure the network communication for a Machine resulting in a Machine Design with: (a) configuration of network connections with network endpoint IP (v4/v6) addresses; (b) configuration of service discovery message exchange with multicast IP addresses and UDP ports. | Provides the Machine-level network configuration needed for service discovery and communication before physical deployment. |
| TR_AMETH_00019 | As a first preparatory step, available hardware elements for a particular Adaptive Platform instance need to be specified via the ECU Resource Description (processing units, memories, sensors, actuators, pins). Should come from the ECU-HW provider. | Establishes the hardware baseline against which Machine configuration is tailored. |
| TR_AMETH_00034 | An OS must be selected and provided for a particular Adaptive Platform. It may be necessary to tailor the OS for specific ECU-HW and Machine. The OS for AP is a platform module not having an Execution Manifest. | Acknowledges that OS selection and tailoring is a machine-specific platform configuration concern distinct from application software configuration. |
| TR_AMETH_00217 | Configuration of a Machine may include specification of resources as Machine Description, based on the ECU Resource Description of the target ECU-HW. | Allows Machine-specific resource constraints (memory, processors, peripherals) to be formally modeled within the Machine Manifest. |
| TR_AMETH_00023 | OS Platform Module Configuration specifies a specific instantiation of the OS with resource groups, supported timer granularity, etc. | Defines the OS-level configuration that determines how application and platform processes are scheduled and resource-constrained. |
| TR_AMETH_00214 | Configuration of Platform Services: machine-specific Platform Module Configurations of Adaptive Platform Services (e.g., Network Management, DoIP). | Ensures each Machine has the correct service-layer configuration for its network role. |
| TR_AMETH_00215 | Configuration of Platform Foundation Modules: machine-specific Platform Module Configurations of Adaptive Platform Foundation Modules (e.g., Log & Trace). | Ensures each Machine has the correct foundational module configuration for observability and lifecycle management. |
| TR_AMETH_00027 | The software cluster responsible specifies in Service Deployment Description how service interfaces shall be deployed. For SOME/IP: defines service interface ID (unambiguous in system context), method IDs, event IDs, and event groups (unambiguous within the SOME/IP service interface ID scope). | Service IDs must be system-wide unique to avoid service discovery conflicts; this formal specification enables toolchain validation. |
| TR_AMETH_00005 | The software cluster responsible specifies in Service Instance Description how a service interface shall be instantiated as provided or required services. Extends Service Deployment Description. For SOME/IP: service instance ID must be unambiguous in SOME/IP service interface ID context. | Instance-level IDs enable unambiguous service discovery and are required for correct SOME/IP service offer/find semantics. |

## API / Interface

| Element | Kind | Description |
|---------|------|-------------|
| Machine Design | Deliverable (ARXML) | Design-time proxy for a Machine; contains Network Connector Description and Service Discovery Description. |
| Machine Manifest | Deliverable (ARXML) | Complete machine configuration; includes Machine Design, Machine Description, Platform Module Configurations, and Execution Manifest references. |
| ECU Resource Description | Deliverable (ARXML) | HW resource description from ECU-HW provider. Input to Machine Manifest definition. |
| SW Cluster Design Description | Deliverable (ARXML) | Design-phase artifact for a deployable software cluster. NOT directly uploaded to target. |
| Service Deployment Description | Artifact (ARXML) | Transport layer binding configuration for a service interface (e.g., SOME/IP IDs). |
| Service Instance Description | Deliverable (ARXML) | Transport layer configuration for provided or required service instances (e.g., SOME/IP instance IDs and discovery criteria). |

## Behavior & Constraints

**Machine Design constraints:**
- Machine Design usage scenarios:
  - **Top-down**: `Define Machine Design as per System Topology` — starts from Network Endpoint Descriptions defined in System Topology Description.
  - **Bottom-up**: `Define Machine Design Locally` — may include an optional System Topology Contribution.
- Machine Design is a precondition for Machine Manifest definition.
- The provisioning of Network Endpoint Description (OEM responsibility) is a precondition for Machine Design.

**Machine Manifest constraints:**
- Platform modules that do NOT have an Execution Manifest: the OS itself (its development workflow differs from platform-level software).
- Platform modules requiring machine-specific Platform Module Configuration include: COM, CRYPTO, DoIP, GTS (Global Time Sync), DLT (Log & Trace), IAM (Identity Access Manager), IDS (Intrusion Detection System), NM (Network Management), OS, PER (Persistency), PHM (Platform Health Management), UCM (Update and Configuration Management).

**Software Cluster Design constraints:**
- SW Cluster Design Description is **not** intended to be uploaded to the target platform — it is an early design form that is later converted (by tooling, at integrator discretion) to a Software Cluster Description.
- Since SW Cluster Design Description does not include a version tag, inter-cluster dependencies describe software clusters in general (not specific versions).
- Map provided/required service instances to contained executables can only be finalized once Application Design Description and Process Design Descriptions are available.
- Service deployment and instance IDs must be defined system-wide unambiguously; configuration may be prepared during Software Cluster Design and finalized during Software Cluster Integration.

## Rationale & Design Notes

**Why is Machine Design separated from Machine Manifest?**
Machine Design is a network-communication design concern (typically OEM domain), while Machine Manifest is a deployment configuration concern (typically Tier 1 integrator domain). Separating them allows the OEM to hand over a stable network design to the Tier 1 without exposing platform implementation details, and allows the Tier 1 to configure platform modules independently of the OEM's network topology decisions.

**Why is the SW Cluster Design Description not directly uploaded to the target?**
The SW Cluster Design Description is a design artifact — it may cover multiple deployment scenarios, reference multiple diagnostic designs, and have a nested structure for distributed development. The actual Software Cluster Description (produced at integration time) is the streamlined, target-ready version with all design-time proxies resolved to concrete integration-time configurations. The conversion is intentionally left tool-discretionary to allow project-specific workflows.

**Why must Service Deployment IDs be system-wide unique?**
In SOME/IP, services are discovered by ID on the vehicle network. If two services share the same SOME/IP service interface ID, service discovery will produce ambiguous results and communication will fail. This is a vehicle-wide infrastructure concern that must be managed at the System Design level, not left to individual software cluster developers.

**Why does the Black box of contained SW use delegation ports?**
The Black box allows the software cluster black box boundary to be defined before any actual Application Design exists. Delegation ports represent the exposed communication surface of the software cluster's contents. This lets OEMs specify communication contracts with their suppliers at the cluster level, before suppliers have designed any software components, enabling early design reviews and contracting.

## Implementation Notes for C++

Service Deployment Description for SOME/IP must specify all IDs (service interface ID, method IDs, event IDs, event groups) that will be embedded in generated C++ proxy and skeleton code. The method/event/field naming in the Service Interface Description maps directly to C++ class member names in the generated headers. Namespace definitions in the Service Interface Description control the C++ namespace hierarchy of the generated files.

## Open Points / TBDs

- The exact format of the conversion from SW Cluster Design Description to Software Cluster Description is not formalized by AUTOSAR; it is tool- and project-specific.
- The cross-organizational process for agreeing on SOME/IP service IDs (to ensure system-wide uniqueness) is an OEM/supplier process concern outside the formal methodology scope.

## Cross-References

- **Source:** AUTOSAR_AP_TR_Methodology R25-11, §2.7–§2.9.2 (pp. 55–64)
- **Related specs:**
  - [5] AUTOSAR Manifest Specification (TPS_MANI_03166, TPS_MANI_03226)
  - [9] System Template (Software Cluster, Time Synchronization Deployment, Network Management)
  - [12] SWS Execution Management
  - [13] Specification of Update and Configuration Management (UCM)
- **Implements:** TR_AMETH_00003, TR_AMETH_00021, TR_AMETH_00019, TR_AMETH_00034, TR_AMETH_00217, TR_AMETH_00023, TR_AMETH_00214, TR_AMETH_00215, TR_AMETH_00027, TR_AMETH_00005
- **ARXML:** Machine Design (ARXML), Machine Manifest (ARXML), ECU Resource Description (ARXML), SW Cluster Design Description (ARXML), Service Deployment Description (ARXML), Service Instance Description (ARXML)
