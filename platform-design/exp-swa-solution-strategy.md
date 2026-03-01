---
title: "Solution Strategy of the AUTOSAR Adaptive Platform"
slug: "exp-swa-solution-strategy"
doc_source: "AUTOSAR_AP_EXP_SWArchitecture"
doc_version: "R25-11"
doc_type: "EXP"
page_range: "26-35"
section_ids: ["8"]
cluster: "PlatformDesign"
tags: ["SOA", "service-oriented-architecture", "C++", "UML-profile", "design-principles", "SOLID", "SRP", "ISP", "DIP", "ADP", "platform-extensions", "Callout", "Callback", "Plugin", "versioning", "SOME/IP", "aapAPI", "aapInternal"]
related: ["exp-swa-solution-strategy-pp36-43", "exp-swa-building-block-view-pp44-53", "exp-swa-architecture-constraints"]
depends_on: []
implements: []
arxml_refs: []
uml_artifacts:
  - figure: "Figure 8.1 Type model of building blocks"
    extraction_method: "pending_vision"
  - figure: "Figure 8.2 Class Structure of a Plugin"
    extraction_method: "pending_vision"
  - figure: "Figure 8.3 Excerpt of Meta-Model (Reference to Class)"
    extraction_method: "pending_vision"
  - figure: "Figure 8.4 Example of Configuration in the Manifest"
    extraction_method: "pending_vision"
  - figure: "Figure 8.5 Example of Plugin Class Structure"
    extraction_method: "pending_vision"
status: "extracted"
extraction_date: "2026-02-28"
confidence: "high"
notes: ""
---

# Solution Strategy of the AUTOSAR Adaptive Platform

## Purpose
This section summarizes the fundamental architectural decisions, technology choices, and design principles that shape the AUTOSAR Adaptive Platform. It covers the service-oriented architectural approach, the decomposition strategy, the UML profile used throughout the document, technology choices (C++, parallel processing), design principles (SOLID, ADP, platform extensions, versioning), and the deployment model.

## Scope & Boundaries
**Covers:** §8.1 Architectural Approach, §8.2 Decomposition Strategy, §8.3 UML Profile stereotypes, §8.4 Technology (C++, parallel processing), §8.5 Design Principles (leveraging standards, SOLID, ADP, API versioning), §8.5.5 Platform Extension types (Callout, Callback, Plugin) — this chunk covers through the Plugin configuration variants introduction.

**Does NOT cover:** Plugin configuration variants detail, Offer/StopOffer pattern, Deployment and Verification sections — those continue in [[exp-swa-solution-strategy-pp36-43]].

## Key Concepts
| Term | Definition |
|------|------------|
| **SOA** | Service-Oriented Architecture — the architectural style of the Adaptive Platform; services may be local or remote, and communication is transparent. |
| **Functional Cluster** | A standardization unit grouping coherent technical functionality; contains interfaces and components. |
| **Category** | A grouping of Functional Clusters by user-facing function type (Runtime, Communication, Storage, Security, Safety, Diagnostics, Configuration). |
| **UML Profile** | A set of stereotypes (prefixed `aap`) that add Adaptive Platform-specific semantics to UML diagrams. |
| **aapInternal** | UML stereotype for interfaces used only internally between Functional Clusters within the platform — NOT standardized. |
| **aapAPI** | UML stereotype for public API interfaces usable by Adaptive Applications and other Functional Clusters. |
| **aapPlatformExtension** | UML stereotype for interfaces used only within the platform but realized by third-party or OEM components. |
| **aapPortInterface** | UML stereotype for interfaces that relate to a Manifest element via the InstanceSpecifier pattern. |
| **aapAraComServiceInterface** | UML stereotype for ara::com service interfaces defined and configured in the Manifest. |
| **Platform Extension Interface** | A standardized extension point allowing OEMs to provide custom implementations for specific platform behaviors. |
| **Callout** | Static platform extension — one implementation per project, linked at compile time, no runtime variability. |
| **Callback** | Dynamic platform extension — registered/unregistered at runtime, supports multiple registrations. |
| **Plugin** | Dynamic platform extension — registered with meta-information for runtime selection; supports any number of implementations. |
| **SRP** | Single-Responsibility Principle — a component should have exactly one reason to change. |
| **ISP** | Interface Segregation Principle — clients should not be forced to depend on methods they don't use. |
| **DIP** | Dependency Inversion Principle — high-level modules should depend on abstractions, not concrete implementations. |
| **ADP** | Acyclic Dependencies Principle — dependencies between building blocks must form a directed acyclic graph. |

## Architecture
The Adaptive Platform follows a **service-oriented architecture (SOA)**. A system consists of services that other services and applications use. The key properties:

- Services may be local (same ECU) or remote (different ECU running another AP instance) — application code is identical in both cases; the communication infrastructure handles the difference transparently.
- This is equivalent to distributed computing with message passing, benefiting from high-bandwidth Ethernet.

**Decomposition hierarchy (Figure 8.1):**
```
Category (1..*)
  └── Functional Cluster (1..*)
        ├── Interface (1..*)
        └── Component (1..*)
```

Top-level categories provide an overview from a user perspective. Functional Clusters group specific coherent technical functionality. The building block view documents Functional Cluster interdependencies, though these are recommendations rather than strict specifications.

## Requirements
Not specified in source.

## API / Interface

### UML Profile Stereotypes (Table 8.1)

| Stereotype | UML Meta-Class | Semantics |
|-----------|---------------|-----------|
| `aapInternal` | Interface | Internal to the platform; realized by stack components (other FC, middleware, drivers, OS). NOT for use by applications. |
| `aapPlatformExtension` | Interface | Internal to platform; realized by third-party/application-level or stack components. |
| `aapAPI` | Interface | Public API — usable by Adaptive Applications and other Functional Clusters. |
| `aapNativeInterface` | Interface | Defined in the native programming language (C++) of the stack. |
| `aapPortInterface` | Interface | Relates to a Manifest element via InstanceSpecifier; may be generated by tooling. |
| `aapAraComServiceInterface` | Interface | ara::com service interface defined in Manifest; tooling generates stub/skeleton in C++. |
| `aapFunctionalCluster` | Component | A Functional Cluster of the Adaptive Platform. |
| `aapServiceMethod` | Operation | Method in an ara::com service interface. |
| `aapServiceField` | Property | Field in an ara::com service interface. |
| `aapServiceEvent` | Property | Event in an ara::com service interface. |
| `aapCallbackMethod` | Operation | A method acting as a callback. |
| `aapProvidedPort` | Usage/Realization | Relationship configured in Manifest using a provided port (PPortPrototype). |
| `aapRequiredPort` | Usage/Realization | Relationship configured in Manifest using a required port (RPortPrototype). |
| `aapInformative` | Message | Informative message only — concrete implementation may use different design. |

## Behavior & Constraints

### 8.4 Technology

**C++ (§8.4.1)**
C++ is the programming language of choice for both the Adaptive Platform and Adaptive Applications. Rationale: safer programming model than C, availability of certified compilers producing highly optimized machine code — both critical for safety- and performance-critical real-time applications.

**Parallel Processing (§8.4.2)**
The SOA design inherently leverages parallel processing. The platform is designed to scale with heterogeneous many-core processors and includes APIs for hardware acceleration. OS and hypervisor advancements, as well as development tools (e.g., automatic parallelization), are expected to be provided by AP providers and the broader software ecosystem.

### 8.5.1 Leveraging Existing Standards
AUTOSAR AP builds on existing open standards (e.g., C++ standard) to accelerate development and benefit from established ecosystems. New replacement functionality should not be casually introduced when existing standards already cover the need — even if the existing interface is superficially harder to use.

### 8.5.2 SOLID Principles
All five SOLID principles apply; at the abstraction level of this document, three are most relevant:

- **SRP:** Minimizes change surface on interfaces; each cluster has a single responsibility.
- **ISP:** Interfaces are split to reflect different client roles; reduces change impact.
- **DIP:** High-level clusters depend on abstractions (interfaces), not concrete implementations — critical for enabling independent testing and distributed development (§5.2).

### 8.5.3 Acyclic Dependencies Principle
Cluster-to-cluster dependencies form a directed acyclic graph. Benefits:
- Enables reasoning about error propagation and freedom from interference.
- Reduces the scope of components affected by a given test, build, or deployment activity.

### 8.5.4 Versioning of the Service Interface API
The Communication API is split into abstraction layers, each with its own versioning schema. Key rule: Service Interface API version must not be mixed with transport layer version (e.g., SOME/IP). When the major version of a Service Interface is incremented, the transport layer version must also be updated.

### 8.5.5 Platform Extensions
Platform Extension Interfaces are standardized extension points for OEMs. Used only when implementing behavior is easier than configuring it generically via the Manifest. The platform differentiates three types:

**Callout (§8.5.5.1)**
- Static registration at link time
- Exactly one implementation per project; no runtime variability
- Implementation becomes part of the stack binary
- Missing implementation = compile/link error
- Example: Freshness Value Manager in Communication Management

**Callback (§8.5.5.2)**
- Dynamic registration at runtime
- Applicable when: behavior extension fits in a single function; multiple registrations or runtime changes needed
- Two class structure variants:
  1. `std::function` registered via setter or constructor parameter
  2. Abstract base class (skeleton) with pure virtual function — application provides derived class
- Results/notifications occurring before registration or after unregistration are lost
- Example: DownloadService in Diagnostic Management

**Plugin (§8.5.5.3)**
- Dynamic registration with meta-information for runtime selection
- Applicable when: any number of extensions; concrete behavior chosen at runtime
- Class structure: abstract base class with `GetID()` / `Matches()` for selection; implementations registered by identity
- Three configuration variants covered in detail in [[exp-swa-solution-strategy-pp36-43]]

## Rationale & Design Notes
The SOA choice is the most significant architectural decision. It enables:
- Transparent local vs. remote communication (same application code regardless of service location)
- Independent scaling and deployment of services
- Natural fit for Ethernet-based vehicle networks with high bandwidth

The three-tier Platform Extension model (Callout/Callback/Plugin) reflects a careful analysis of OEM extension needs:
- Callout maximizes safety/determinism — the implementation is known at compile time, no overhead
- Callback supports event-driven patterns with controlled lifecycle (via Offer/StopOffer)
- Plugin maximizes flexibility at the cost of safety analysis complexity

The explicit prohibition on "casually introducing replacement functionality" for existing standards is a maintainability discipline — it prevents the standard from fragmenting into incompatible parallel APIs for the same concern.

The UML profile with `aap*` stereotypes is a precision tool. It makes the distinction between standardized (aapAPI) and non-standardized (aapInternal) interfaces visually explicit in every architecture diagram — directly supporting the architectural constraint from §5.1.

## Implementation Notes for C++
- Callbacks using `std::function`: register via setter method (optional) or constructor (mandatory)
- Callbacks using skeleton/abstract base class: application derives from base class; InstanceSpecifier used to address instances
- Plugin registration should be done via Manifest where possible to ensure correct init/deinit lifecycle and enable safety analysis

## Open Points / TBDs
Not specified in source for this page range.

## Cross-References
- **Source:** AUTOSAR_AP_EXP_SWArchitecture R25-11, §8.1–§8.5.5.3 (pp. 26–35)
- **Related specs:** AUTOSAR_AP_TPS_ManifestSpecification, AUTOSAR_AP_SWS_CommunicationManagement, AUTOSAR_FO_EXP_SWArchitecturalDecisions
- **Implements:**
- **ARXML:**