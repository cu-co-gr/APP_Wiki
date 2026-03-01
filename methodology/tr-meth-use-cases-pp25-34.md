---
title: "Use Cases for the Adaptive Platform — System Design"
slug: "tr-meth-use-cases-pp25-34"
doc_source: "AUTOSAR_AP_TR_Methodology"
doc_version: "R25-11"
doc_type: "TR"
page_range: "25-34"
section_ids: ["2.2", "2.2.1", "2.2.2", "2.2.3", "2.2.4"]
cluster: "Methodology"
tags: ["system-design", "system-topology", "software-cluster", "global-time", "network-management", "signal-to-service-translation", "SOME/IP", "function-group", "network-endpoint", "service-topology", "top-down", "bottom-up", "machine", "ECU-instance"]
related: ["tr-meth-use-cases-pp15-24", "tr-meth-use-cases-pp35-44"]
depends_on: []
implements: []
arxml_refs: []
uml_artifacts:
  - figure: "Figure 2.7"
    caption: "Specify the overall Vehicle Hardware Architecture"
    extraction_method: "pending_vision"
  - figure: "Figure 2.8"
    caption: "System Design — tasks and work products overview"
    extraction_method: "pending_vision"
  - figure: "Figure 2.9"
    caption: "Synchronize functional clusters across CP-ECU-Instances and AP-Machines"
    extraction_method: "pending_vision"
  - figure: "Figure 2.10"
    caption: "How to elaborate System Design (top-down approach)"
    extraction_method: "pending_vision"
  - figure: "Figure 2.11"
    caption: "How to elaborate System Design (bottom-up approach)"
    extraction_method: "pending_vision"
  - figure: "Figure 2.12"
    caption: "Signal to Service Translation"
    extraction_method: "pending_vision"
status: "extracted"
extraction_date: "2026-02-28"
confidence: "high"
notes: "Covers the Vehicle Hardware Architecture topology figure and all of Section 2.2 System Design including its five contributions, top-down/bottom-up usage scenarios, and Signal to Service Translation."
---

# Use Cases for the Adaptive Platform — System Design

## Purpose

This section describes the **System Design** use case, which refines the High Level Architecture into a preferably platform-specific sub-system description. System Design establishes the network topology, software cluster structure, time synchronization, network management wake/sleep behavior, and signal-to-service translation between CP and AP.

## Scope & Boundaries

Section 2.2 covers the System Design use case including:
- Its five constituent contributions (System Topology Description, SW Cluster Design Description, Global Time Description, Network Management Description, Signal to Service Translation Description)
- Top-down usage scenario (vehicle-wide system description)
- Bottom-up usage scenario (Machine-specific contribution)
- Signal to Service Translation design for CP↔AP communication

The main inputs to System Design are `Vehicle Software Architecture` and `Vehicle Hardware Architecture` from High Level Architecture. System Design represents a — preferably platform-specific — sub-system derived from High Level Architecture.

## Key Concepts

| Term | Definition |
|------|------------|
| System Design | A preferably platform-specific sub-system derived from High Level Architecture, consisting of System Topology Description, SW Cluster Design Descriptions, Global Time Description, Network Management Description, and Signal to Service Translation Description. |
| System Topology Description | Defines sub-systems with required functionalities and communication needs, including Function Group Descriptions, Network Endpoint Descriptions, and Service Topology Description. |
| Function Group Description | Defines a set of cohesive executable instances (application processes) likely having run-time interdependencies; contributes to System Topology Description. |
| Network Endpoint Description | Defines network addresses (IPv4, IPv6, MAC multicast) for communication connectors of CP ECU-Instances and AP Machines taking part in a communication cluster. |
| Service Topology Description | Extends System Topology with the specification of technology-specific service interfaces, service instance providers/consumers, and their allocation to Machines and ECU-Instances. |
| SW Cluster Design Description | An early-phase design artifact identifying the major building blocks (software clusters) in the sub-system software architecture. |
| Global Time Description | Defines how Machines participate in vehicle-wide time synchronization of ECUs, enabling synchronization of global time functional clusters to the same time bases. |
| Network Management Description | Defines how Machines participate in vehicle-wide network wake-up and sleep behavior. |
| Signal to Service Translation Description | Documents the mapping of CP signal-based communication (Sender/Receiver, Client/Server, Trigger) to AP service-oriented communication (SOME/IP) at the port interface and data instance level. |
| System Topology Contribution | A Machine-scoped contribution to a System Topology Description, produced in the bottom-up approach. |
| Physical Channel | The transmission medium between communicating ECUs (physical connection for CAN/FlexRay/LIN, logical VLAN connection for Ethernet). |

## Architecture

**System Design structure** (Figure 2.8): The `Define System Topology` task takes `High Level Architecture` and `Service Interface Description` as inputs and produces/updates the `System Topology Description`. Contributing tasks are:
- `Define Global Time` → `Global Time Description`
- `Define Network Management` → `Network Management Description`
- `Define Signal to Service Translation` → `Signal to Service Translation Description`
- `Identify Software Cluster` → initial `SW Cluster Design Description`

The `System Design` deliverable is then extended by `Define Machine Design`.

**Vehicle Hardware Architecture topology** (Figure 2.7): Consists of Machines and ECU-Instances on ECU-HW nodes, connected via:
- CAN: for signal-based CP communication
- Ethernet VLAN: for service-oriented SOME/IP communication
- Ethernet VLAN with signal/service translation: for CP↔AP bridging
- Over-the-air link: for OTA update scenarios

**Global Time synchronization** (Figure 2.9): Functional clusters across Machines and ECU-Instances exchange synchronization messages via Ethernet VLAN. CP may synchronize via CAN or Ethernet; AP always uses Ethernet. Machines not participating in a synchronization domain are explicitly noted.

**Signal to Service Translation** (Figure 2.12): Only required when the CP side does not directly comply with SOME/IP. The translation maps:
- AP methods ↔ CP Client/Server operations (or Trigger for fire-and-forget)
- AP events ↔ CP Sender/Receiver data prototypes
- AP fields ↔ CP Client/Server getter/setter operations + Sender/Receiver notifier
- AP SOME/IP messages ↔ CP ISignal triggerings (considering service instance ID context)

## Requirements

| Req ID | Requirement | Rationale |
|--------|-------------|-----------|
| TR_AMETH_00207 | Design communication between CP ECU-Instances and AP Machines. If CP implements SOME/IP directly, service-oriented communication is achieved (possibly via a Gateway for incompatible SOME/IP messages). If CP uses signal-based communication, a Signal to Service Translation Description is needed, documenting the PDU/Ethernet-socket on CP side and Service Instance on AP side. | Vehicles contain both CP and AP nodes; their interoperability is essential for vehicle function implementation. |
| TR_AMETH_00208 | Design Signal to Service Translation between CP and AP: map the elements of one or more CP PortInterfaces to a single AP Service Interface in scope of an individual Service Instance. Covers methods, events, fields, and SOME/IP message mapping. The resulting Signal to Service Translation Description may be used to generate translation code. | Enables automated code generation for the CP↔AP translation layer, reducing manual integration effort. |
| TR_AMETH_00210 | For a Signal to Service Translation Description, all Service Interface elements of a Service Instance Description are mapped to corresponding items of a signal-based protocol. Covers methods (TPS_MANI_03125), events (TPS_MANI_03124), fields (TPS_MANI_03126), and the concrete instance context (TPS_MANI_03000). | Specifies the complete formal mapping needed for toolchain-driven code generation. |

## API / Interface

Not specified in source.

## Behavior & Constraints

**Top-down System Design scenario** (Figure 2.10):
Tasks may be started in arbitrary order:
1. `Define (complete) System Topology` (decompose into sub-systems, define Function Groups, Network Endpoints, Service Topology)
2. `Define system-wide Global Time`
3. `Define system-wide Network Management`
4. `Identify Software Clusters for function groups`

Work products: System Topology Description, Global Time Description, Network Management Description, SW Cluster Design Descriptions.

**Bottom-up System Design scenario** (Figure 2.11):
Starting from a Machine perspective:
1. `Define the System Topology Contribution for a Machine` (define sub-system for a Machine, contribute Network Endpoints, Function Groups, Service Topology)
2. `Outline the Sub-System in scope of a specific Machine` (identify software clusters)

Work products: Software Cluster Descriptions, System Topology Contribution.

**Signal to Service Translation constraints:**
- If CP communicates directly via Ethernet and fulfills the SOME/IP message format, no translation is needed.
- If a Gateway performs the CAN→SOME/IP translation, no translation artifact is needed on the AP side.
- Translation is only needed when neither of the above applies.

**Network topology constraints:**
- For Ethernet (and SOME/IP), Network Endpoint Descriptions define IPv4/IPv6 addresses and MAC multicast addresses.
- Services require technology-specific IDs (e.g., SOME/IP service IDs) that must be unambiguous system-wide.
- Physical channels are either physical connections (CAN, FlexRay, LIN) or logical VLAN connections (Ethernet).

## Rationale & Design Notes

**Why is Signal to Service Translation a System Design concern?**
The decision to model signal-to-service translation at the System Design level (rather than at the application level) reflects that this mapping is a vehicle-wide integration concern. The same AP service may need to be translated for multiple CP ECU-Instances across different parts of the vehicle network, making it a system-topology-level decision.

**Why is Global Time synchronization addressed at System Design?**
Time synchronization is a cross-ECU infrastructure concern — a trivial example is the synchronized activation of turn indicators. Because the synchronization domain spans both CP ECU-Instances and AP Machines, it must be specified at the system level, not within a single Machine's design.

**Why are SW Cluster Design Descriptions initiated during System Design?**
System Design is the first point where function groups and sub-system topology are defined. Initiating the SW Cluster Design Description early (even before Application Design is available) allows OEMs to communicate software structure requirements to Tier 1 suppliers upfront, enabling parallel development tracks.

**Bottom-up vs. top-down approach:**
In a top-down approach, the OEM defines the complete vehicle topology first, then hands over Machine-specific designs to suppliers. In a bottom-up approach, suppliers develop Machine-specific contributions independently and the OEM aggregates them. Both approaches converge on the same System Design deliverable structure; only the sequence and ownership differ.

## Implementation Notes for C++

Not specified in source.

## Open Points / TBDs

- The exact format and degree of standardization of the Signal to Service Translation Description output (especially the generated translation code) is implementation-specific.
- The coordination between OEM-provided Network Endpoint Descriptions and Tier 1-provided Machine Designs is a process concern not fully detailed in this document.

## Cross-References

- **Source:** AUTOSAR_AP_TR_Methodology R25-11, §2.2–§2.2.4 (pp. 25–34)
- **Related specs:**
  - [5] AUTOSAR Manifest Specification (TPS_MANI_03000, TPS_MANI_03124, TPS_MANI_03125, TPS_MANI_03126, TPS_MANI_03166, TPS_MANI_03226)
  - [9] System Template (chapters: Software Cluster, Global Time Synchronization, Network Management)
- **Implements:** TR_AMETH_00207, TR_AMETH_00208, TR_AMETH_00210
- **ARXML:** System Design (ARXML), Global Time Description (ARXML), Network Management Description (ARXML), System Topology Description (ARXML), Signal to Service Translation Description (ARXML)
