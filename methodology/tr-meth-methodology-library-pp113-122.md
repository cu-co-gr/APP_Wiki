---
title: "Adaptive Methodology Library — Service Interface Design and Software Cluster Design"
slug: "tr-meth-methodology-library-pp113-122"
doc_source: "AUTOSAR_AP_TR_Methodology"
doc_version: "R25-11"
doc_type: "TR"
page_range: "113-122"
section_ids: ["3.8", "3.8.1", "3.8.2", "3.9", "3.9.1", "3.9.2"]
cluster: "Methodology"
tags: ["methodology-library", "service-interface-design", "software-cluster-design", "task-definition", "work-product", "service-interface", "service-interface-mapping", "datatypes", "service-deployment", "service-instance", "service-instance-mapping", "black-box", "associated-uploadable-elements", "SOME-IP", "ARXML", "SPEM"]
related: ["tr-meth-methodology-library-pp103-112", "tr-meth-methodology-library-pp123-132"]
depends_on: []
implements: []
arxml_refs: []
uml_artifacts: []
status: "extracted"
extraction_date: "2026-02-28"
confidence: "high"
notes: "Covers the formal task and work product definitions for Service Interface Design (§3.8) and Software Cluster Design (§3.9) in the Methodology Library, including all five tasks and six work products for SW Cluster Design."
---

# Adaptive Methodology Library — Service Interface Design and Software Cluster Design

## Purpose

This section provides the formal Methodology Library definitions for **Service Interface Design** (§3.8) and **Software Cluster Design** (§3.9). It covers the normative task-to-work-product relationships for defining service interfaces and data types, and for designing, instantiating, and populating the content of deployable software clusters.

## Scope & Boundaries

**§3.8 — Service Interface Design** covers 3 tasks and 3 work products:
- Tasks: Aggregate Service Interfaces for reducing the bus load, Define Datatypes for the Adaptive Platform, Define Service Interface
- Work Products: Datatypes for the Adaptive Platform, Service Interface Description, Service Interface Mapping

**§3.9 — Software Cluster Design** covers 5 tasks and 6 work products:
- Tasks: Define provided and required service instances, Map provided and required service instances to contained executables, Outline SW Cluster Design, Associate content elements, Associate Diagnostic Address and Contribution
- Work Products: SW Cluster Design Description, Associated uploadable elements, Black box of contained SW, Service Deployment Description, Service Instance Description, Service Instance Mapping

## Key Concepts

| Term | Definition |
|------|------------|
| Datatypes for the Adaptive Platform | Deliverable (ARXML) — AP-specific data types required for the AP instance, including application data types, C++ implementation data types, and necessary data type mapping sets. Some may be defined as platform data types by AUTOSAR. |
| Service Interface Description | Deliverable (ARXML) — definition of adaptive service interfaces with events, methods, and fields. Basis for header file generation. Namespace for header file generation can be defined. Extended by Service Interface Mapping. |
| Service Interface Mapping | Artifact (ARXML, extends Service Interface Description) — maps fine-grained service interfaces to coarse-grained service interfaces. In case of element mapping, maps individual interface elements. |
| SW Cluster Design Description | Deliverable (ARXML) — the software cluster was identified during System Design as a building block. Covers design aspects of a deployable software entity. Supports arbitrary complexity (single or multiple driving functions). Extended by Associated uploadable elements, Black box of contained SW, Service instance mapping. |
| Associated uploadable elements | Artifact (ARXML, extends SW Cluster Design Description) — registers all required uploadable elements (Machine Design, Process Design Descriptions, etc.) associated with the software cluster. |
| Black box of contained SW | Artifact (ARXML, extends SW Cluster Design Description) — outlines communication endpoints as delegation ports of the software cluster's enclosed software at early design stage, before Application Design Description is available. |
| Service Deployment Description | Artifact (ARXML, extends Service Instance Description) — deployment configuration for a service interface with respect to a transport layer (e.g., SOME/IP: service interface ID, message IDs, event groups). |
| Service Instance Description | Deliverable (ARXML) — definition and configuration of required and provided service instances per transport layer. Extended by Service Deployment Description. |
| Service Instance Mapping | Artifact (ARXML, extends SW Cluster Design Description) — binding of service instances to ports in Executable instance context. Ensures unambiguous relationship between local service instances and network-level service instances. |

## Architecture

**Service Interface Design — Task relationships:**

| Task (Table #) | Consumes | In/out | Produces |
|---|---|---|---|
| Aggregate Service Interfaces (3.56) | — | Service Interface Description (1) | Service Interface Mapping (1) |
| Define Datatypes for the Adaptive Platform (3.57) | — | Datatypes for the Adaptive Platform (1) | — |
| Define Service Interface (3.58) | Datatypes for the Adaptive Platform (1) | Service Interface Description (1) | — |

**Service Interface Design — Work product relationships:**

| Work Product (Table #) | Kind | Extended By | Consumed By |
|---|---|---|---|
| Datatypes for the Adaptive Platform (3.59) | ARXML | — | Define Service Interface (1) |
| Service Interface Description (3.60) | ARXML | Service Interface Mapping | Define SW Component Design, Define Signal to Service Translation, Define provided and required service instances |
| Service Interface Mapping (3.61) | ARXML | Extends Service Interface Description | (Produced by Aggregate Service Interfaces) |

**Software Cluster Design — Task relationships:**

| Task (Table #) | Consumes | Produces |
|---|---|---|
| Define provided and required service instances (3.62) | Service Interface Description (1), Service Topology Description (1), System Topology Description (1) | Service Deployment Description (1), Service Instance Description (1) |
| Map provided and required service instances to contained executables (3.63) | Application Design Description (1), Black box of contained SW (1), Machine Design (1), Service Instance Description (1) | Service instance mapping (1) |
| Outline SW Cluster Design (3.64) | — | Black box of contained SW (1), SW Cluster Design Description (1) |
| Associate content elements (3.65) | Application Design Description (1), Machine Design (1), Process Design Description (1) | Associated uploadable elements (1) |
| Associate Diagnostic Address and Contribution (3.66) | Diagnostic Design (1) | SW Cluster Design Description (1) |

**Software Cluster Design — Work product relationships:**

| Work Product (Table #) | Kind | Extended By | Produced By | Consumed By |
|---|---|---|---|---|
| SW Cluster Design Description (3.67) | ARXML | Associated uploadable elements, Black box of contained SW, Service instance mapping | Associate Diagnostic Address and Contribution, Identify Software Cluster, Outline SW Cluster Design | — (used by integration tasks) |
| Associated uploadable elements (3.68) | ARXML, extends SW Cluster Design | — | Associate content elements | — |
| Black box of contained SW (3.69) | ARXML, extends SW Cluster Design | — | Outline SW Cluster Design | Map provided and required service instances to contained executables |
| Service Deployment Description (3.70) | ARXML, extends Service Instance Description | — | Define provided and required service instances | — |
| Service Instance Description (3.71) | ARXML | Service Deployment Description | Define provided and required service instances | Create or Finalize Service Instance Manifest, Map provided and required service instances to contained executables |
| Service instance mapping (3.72) | ARXML, extends SW Cluster Design | — | Map provided and required service instances to contained executables | Create or Finalize Service Instance Manifest |

## Requirements

| Req ID | Requirement | Rationale |
|--------|-------------|-----------|
| (Table 3.56) | Aggregate Service Interfaces: optional task. Defines coarse-grained service interfaces using a service interface mapping. If name clashes occur due to equal element names, elements can be mapped individually using a service interface element mapping. In/out: Service Interface Description (1:1). Produces: Service Interface Mapping (1:1). | Provides formal library definition for the optional bus load optimization task. |
| (Table 3.57) | Define Datatypes for the Adaptive Platform: selects or defines a set of data types required for the AP instance not already defined by AUTOSAR. Standardized data types can be used as input to copy and refine. Existing data types can be reused. Focus on application data types, C++ implementation data types, and necessary data type mapping sets. In/out: Datatypes for the Adaptive Platform (1:1). | Formal library entry establishing the data type management task. |
| (Table 3.58) | Define Service Interface: defines service interfaces by defining events, methods, and fields. Additionally, a namespace for header file generation can be defined. Consumes: Datatypes for the Adaptive Platform (1:1). In/out: Service Interface Description (1:1). | Establishes the formal dependency between data type definition and service interface creation. |
| (Table 3.62) | Define provided and required service instances: a service interface can be instantiated several times for different purposes. Defines provided (server) and required (client) service instances. Configuration includes: transport layer (e.g., SOME/IP) binding, technology-specific service identification, and service discovery criteria (search criteria for required, offer criteria for provided). Service deployment and instance IDs must be system-wide unambiguous. Consumes: Service Interface Description (1), Service Topology Description (1), System Topology Description (1). Produces: Service Deployment Description (1), Service Instance Description (1). | Formal library entry capturing all three required inputs (interface, topology, system context) for correct instance definition. |
| (Table 3.63) | Map provided and required service instances to contained executables: ensures unambiguous relationship between local service instances (SW component ports) and network service instances (SOME/IP). For SW Cluster Design: prepares mapping to delegation port of Black box of contained SW. Final mapping to application port in process context requires Application Design availability. Consumes: Application Design Description (1), Black box of contained SW (1), Machine Design (1), Service Instance Description (1). Produces: Service instance mapping (1). | Formal library entry capturing the four inputs needed to finalize the service instance mapping. |
| (Table 3.64) | Outline SW Cluster Design: covers basic set-up of a SW Cluster Design Description: specify the container itself; specify Black box of contained SW; define dependencies between SW Cluster Design Descriptions; optionally Associate Diagnostic Address and Contribution; optionally Associate content elements. Produces: Black box of contained SW (1), SW Cluster Design Description (1). | Formal library entry for the cluster design initialization task. |
| (Table 3.65) | Associate content elements: the most prominent content of a SW Cluster Design Description is the reference to executable software via Process Design Descriptions. Also manages what diagnostic extract shall be applied. Ensures all required uploadable elements are registered. Consumes: Application Design Description (1), Machine Design (1), Process Design Description (1). Produces: Associated uploadable elements (1). | Formal library entry establishing the three inputs required to fully populate the cluster's uploadable element registry. |
| (Table 3.66) | Associate Diagnostic Address and Contribution: specifies what diagnostic extract and diagnostic address shall be applied. Consumes: Diagnostic Design (1). Produces: SW Cluster Design Description (1). | Formal library entry linking diagnostic design to software cluster design, establishing the cluster's diagnostic identity. |

## API / Interface

**Package paths for Service Interface Design:**

| Element | Package Path |
|---|---|
| All Service Interface Design tasks and work products | AUTOSARRoot::M2::Methodology::AdaptiveMethodology::ServiceInterfaceDesign |

**Package paths for Software Cluster Design:**

| Element | Package Path |
|---|---|
| All SW Cluster Design tasks and work products | AUTOSARRoot::M2::Methodology::AdaptiveMethodology::SWClusterDesign |

**Service Interface Description consumption map:**

| Consuming Task | Package |
|---|---|
| Define SW Component Design | Application Design |
| Define Signal to Service Translation | System Design |
| Define provided and required service instances | SW Cluster Design |

**Service Instance Description consumption map:**

| Consuming Task | Package |
|---|---|
| Create or Finalize Service Instance Manifest | SW Cluster Integration |
| Map provided and required service instances to contained executables | SW Cluster Design |

## Behavior & Constraints

**Service Interface Design library constraints:**
- `Define Service Interface` has an In/out relationship with `Service Interface Description` (not a simple Produces), because the service interface may be updated in multiple passes.
- `Aggregate Service Interfaces` also has an In/out with `Service Interface Description` — the aggregation updates the existing description by adding the mapping.
- `Datatypes for the Adaptive Platform` has an In/out with `Define Datatypes for the Adaptive Platform` — data types may be refined iteratively.
- `Service Interface Description` is consumed by three tasks across three different method content packages (Application Design, System Design, SW Cluster Design), making it one of the most widely consumed artifacts in the methodology.

**Software Cluster Design library constraints:**
- `SW Cluster Design Description` has three distinct producers: `Associate Diagnostic Address and Contribution`, `Identify Software Cluster` (System Design), and `Outline SW Cluster Design` — spanning three different method content packages.
- `Black box of contained SW` is consumed only by `Map provided and required service instances to contained executables` (1:1).
- `Service Deployment Description` extends `Service Instance Description` (not the reverse), meaning Service Deployment is a more specific (transport-layer-committed) form of Service Instance.
- `Service instance mapping` extends `SW Cluster Design Description`, meaning it is always associated with a specific software cluster design.
- `Map provided and required service instances to contained executables` is the only task that consumes `Black box of contained SW` — this is the task that "resolves" the early black-box representation to concrete application port mappings.

## Rationale & Design Notes

**Why does Service Interface Description have In/out relationships (not Produces) with both Define Service Interface and Aggregate Service Interfaces?**
Service interfaces are living artifacts that evolve throughout the design process. They may be created by one engineer and extended by another (e.g., a system engineer adds a new event to an existing service interface defined by an application engineer). The In/out relationship acknowledges this collaborative, iterative authorship pattern rather than implying a one-shot creation.

**Why is Service Deployment Description an extension of Service Instance Description (not a separate top-level artifact)?**
Service Deployment Description adds transport-layer-specific configuration (SOME/IP IDs) to the transport-layer-neutral Service Instance Description. By modeling it as an extension, the metamodel enforces that every Service Deployment Description must be associated with a Service Instance Description — you cannot configure SOME/IP deployment without first having an instance description. This inheritance also means that toolchains can access deployment details through the instance description entry point.

**Why does SW Cluster Design Description have three different producing tasks?**
This reflects the three different points in the workflow where a SW Cluster Design Description can be created or enriched:
1. `Identify Software Cluster` (System Design): initial identification of the cluster based on system topology
2. `Outline SW Cluster Design`: detailed set-up of the cluster container and its Black box
3. `Associate Diagnostic Address and Contribution`: association of the cluster's diagnostic configuration

These three tasks may be performed by different teams at different times, with the SW Cluster Design Description accumulating content progressively.

## Implementation Notes for C++

The `Datatypes for the Adaptive Platform` artifact directly influences C++ code generation:
- Application data types map to C++ value types in generated headers
- C++ implementation data types (std::vector, std::string, std::map, etc.) are used directly in proxy/skeleton interfaces
- Data type mapping sets specify the translation between application and implementation type levels

The `Service Interface Description` namespace attribute controls the C++ namespace nesting in all generated proxy and skeleton headers.

## Open Points / TBDs

- The `Associate Diagnostic Address and Contribution` task producing `SW Cluster Design Description` (not a new artifact but updating the existing one) implies that toolchains must support in-place updates to the SW Cluster Design Description model element.
- The exact format of the service interface element mapping (for name-clash resolution in aggregation) is not specified in detail; it is implementation-dependent.

## Cross-References

- **Source:** AUTOSAR_AP_TR_Methodology R25-11, §3.8–§3.9 (pp. 113–122)
- **Related specs:**
  - Tables 3.56–3.72 in the source document
  - TR_AMETH_00027 (Service Deployment Description), TR_AMETH_00005 (Service Instance Description)
- **Implements:** All TR_AMETH items from §3.8 and §3.9 (cross-references to §2.3 and §2.9)
- **ARXML:** All artifacts kind ARXML
