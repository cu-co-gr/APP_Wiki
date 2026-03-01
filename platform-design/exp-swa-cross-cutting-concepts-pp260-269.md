---
title: "Cross-Cutting Concepts: Service-Oriented Communication and Appendix A Meta-Class Tables (pp 260-269)"
slug: "exp-swa-cross-cutting-concepts-pp260-269"
doc_source: "AUTOSAR_AP_EXP_SWArchitecture"
doc_version: "R25-11"
doc_type: "EXP"
page_range: "260-269"
section_ids: ["13.15", "A"]
cluster: "PlatformDesign"
tags:
  - "CrossCuttingConcepts"
  - "ServiceInterface"
  - "ServiceVersioning"
  - "PPortPrototype"
  - "RPortPrototype"
  - "PortPrototype"
  - "AdaptiveApplicationSwComponentType"
  - "SoftwareCluster"
  - "StartupConfig"
  - "StateDependentStartupConfig"
  - "ModeDeclaration"
  - "ModeDeclarationGroup"
  - "FirewallRule"
  - "DiagnosticContributionSet"
  - "PersistencyDeploymentToCryptoKeySlotMapping"
  - "PersistencyRedundancyHandling"
  - "ARXML"
related:
  - "exp-swa-cross-cutting-concepts-pp250-259"
  - "exp-swa-cross-cutting-concepts"
depends_on: []
implements: []
arxml_refs:
  - "ServiceInterface"
  - "ServiceInterface.majorVersion"
  - "ServiceInterface.minorVersion"
  - "ServiceInterface.event"
  - "ServiceInterface.field"
  - "ServiceInterface.method"
  - "ServiceInterface.trigger"
  - "PPortPrototype"
  - "RPortPrototype"
  - "PortPrototype"
  - "AdaptiveApplicationSwComponentType"
  - "DiagnosticContributionSet"
  - "FirewallRule"
  - "ModeDeclaration"
  - "ModeDeclarationGroup"
  - "PersistencyDeploymentElementToCryptoKeySlotMapping"
  - "PersistencyDeploymentToCryptoKeySlotMapping"
  - "PersistencyRedundancyHandling"
  - "SoftwareCluster"
  - "StartupConfig"
  - "StateDependentStartupConfig"
uml_artifacts: []
status: "extracted"
extraction_date: "2026-03-01"
confidence: "high"
notes: "Covers §13.15 Service-Oriented Communication (ServiceInterface contract, PPort/RPort, major/minor versioning) and Appendix A meta-class tables A.1-A.15 (AdaptiveApplicationSwComponentType, DiagnosticContributionSet, FirewallRule, ModeDeclaration, ModeDeclarationGroup, PPortPrototype, PersistencyDeploymentElementToCryptoKeySlotMapping, PersistencyDeploymentToCryptoKeySlotMapping, PersistencyRedundancyHandling, PortPrototype, RPortPrototype, ServiceInterface, SoftwareCluster, StartupConfig, StateDependentStartupConfig)."
---

# Cross-Cutting Concepts: Service-Oriented Communication and Appendix A Meta-Class Tables (pp 260-269)

## Purpose

This section documents the Service-Oriented Communication architectural pattern (§13.15), explaining how ServiceInterface contracts are established between service providers (PPortPrototype) and service consumers (RPortPrototype), including the versioning scheme for backward-compatible and breaking service changes. Appendix A provides normative reference meta-class tables for the 15 ARXML meta-classes mentioned throughout the document.

## Scope & Boundaries

Covers §13.15 Service-Oriented Communication (ServiceInterface concept, PPort/RPort port model, major/minor version semantics) and Appendix A (Tables A.1-A.15: AdaptiveApplicationSwComponentType, DiagnosticContributionSet, FirewallRule, ModeDeclaration, ModeDeclarationGroup, PPortPrototype, PersistencyDeploymentElementToCryptoKeySlotMapping, PersistencyDeploymentToCryptoKeySlotMapping, PersistencyRedundancyHandling, PortPrototype, RPortPrototype, ServiceInterface, SoftwareCluster, StartupConfig, StateDependentStartupConfig).

## Key Concepts

| Term | Definition |
|------|------------|
| ServiceInterface | Meta-class defining the contract between service provider and consumer; specifies methods, events, fields, and triggers; typed by majorVersion and minorVersion. |
| PPortPrototype (PPort) | Provided Port: a port of a Software Component that provides a Service Instance typed by a ServiceInterface. |
| RPortPrototype (RPort) | Required Port: a port of a Software Component that requires (consumes) a Service Instance typed by a ServiceInterface; uses Service Discovery or static configuration to find a matching PPort. |
| PortPrototype | Abstract base class for all AUTOSAR Software Component ports; aggregated by SwComponentType. |
| Service Instance | A concrete deployment of a ServiceInterface; a PPort defines a provided Service Instance; an RPort searches for a provided Service Instance. |
| AdaptiveApplicationSwComponentType | Meta-class representing an Adaptive Application software component; typed by a ServiceInterface via Ports; contains an internalBehavior (AdaptiveSwcInternalBehavior). |
| Major Version | ServiceInterface.majorVersion: an increase indicates a non-backward-compatible change; existing consumers may need adaptation. |
| Minor Version | ServiceInterface.minorVersion: an increase indicates a backward-compatible change (e.g. new functionality added); existing consumers continue to work without changes. |
| DiagnosticContributionSet | Root node of a diagnostic extract; bundles diagnostic model elements; may reference a physical diagnostic address (and functional addresses). |
| FirewallRule | Meta-class defining control information for individual packets; configures rules per layer (DataLink, Network, Transport), protocol (DDS, DoIP, SOME/IP, SOME/IP-SD), payload pattern, and rate limiting (leaky-bucket). |
| ModeDeclaration | Declaration of one Mode within a ModeDeclarationGroup (a Function Group State); has an optional numeric value for RTE code generation. |
| ModeDeclarationGroup | Collection of ModeDeclarations (Function Group) with an identified initial mode. |
| PersistencyDeploymentElementToCryptoKeySlotMapping | Mapping from a PersistencyDeploymentElement to a CryptoKeySlot; configures cryptographic algorithm, key slot, key usage role (encryption/verification), and verification hash. |
| PersistencyDeploymentToCryptoKeySlotMapping | Mapping from a PersistencyDeployment (storage-level) to a CryptoKeySlot; same attributes as element-level mapping. |
| PersistencyRedundancyHandling | Abstract base class for redundancy configuration (checksum or M-out-of-N); has a scope attribute controlling where redundancy applies. Subclasses: PersistencyRedundancyChecksum, PersistencyRedundancyMOutOfN. |
| SoftwareCluster | Uploadable software package defining all software and configuration for a given purpose; includes artifact locators, checksums, process references, function group reservations, version, vendorId, license, and type approval. |
| StartupConfig | Reusable startup configuration for processes; defines environment variables, process arguments, scheduling policy, scheduling priority, termination behavior, and launch/termination timeouts. |
| StateDependentStartupConfig | Startup configuration conditioned on a set of machine states (FunctionGroupStates); includes execution dependencies, resource consumption boundaries, and resource group reference. |

## Architecture

### Service-Oriented Communication Model

```
Application Design (ARXML)
│
├── AdaptiveApplicationSwComponentType (Software Component)
│   ├── PPortPrototype (typed by ServiceInterface) → provides Service Instance
│   └── RPortPrototype (typed by ServiceInterface) → requires Service Instance
│
└── ServiceInterface
    ├── majorVersion   ← breaking change indicator
    ├── minorVersion   ← backward-compatible change indicator
    ├── event[]        ← VariableDataPrototype collection
    ├── field[]        ← Field collection
    ├── method[]       ← ClientServerOperation collection
    └── trigger[]      ← Trigger collection

Runtime (ara::com)
├── PPort → service provider → offers Service Instance (via SOME/IP or DDS)
└── RPort → service consumer → discovers Service Instance (via SOME/IP-SD or static config)
```

### Service Versioning Semantics

```
ServiceInterface version change:
├── minorVersion incremented → backward-compatible
│   ├── New methods/events/fields/triggers ADDED
│   ├── Existing consumers: no changes required
│   └── New consumers: may use new capabilities
│
└── majorVersion incremented → breaking change
    ├── Methods/events/fields/triggers REMOVED or incompatibly CHANGED
    ├── Existing consumers: must be adapted
    └── Both PPorts and RPorts must agree on compatible version
```

### Key Meta-Class Attribute Summary (Appendix A)

| Meta-Class | Key Attributes | Notes |
|------------|---------------|-------|
| AdaptiveApplicationSwComponentType | internalBehavior (0..1 AdaptiveSwcInternalBehavior) | Adaptive-platform-only; base: SwComponentType |
| DiagnosticContributionSet | commonProperties (0..1), element[] (ref), serviceTable[] (ref) | Root node for diagnostic configuration |
| FirewallRule | bucketSize, refillAmount (leaky-bucket), dataLinkLayerRule, networkLayerRule, transportLayerRule, ddsRule, doIpRule, someipRule, someipSdRule, payloadBytePatternRule[] | Status=candidate |
| ModeDeclaration | value (PositiveInteger, 0..1) | One mode within a group |
| ModeDeclarationGroup | initialMode (ref), modeDeclaration[] (aggr) | Function Group |
| PPortPrototype | providedInterface (0..1 tref PortInterface) | Provided port |
| PersistencyDeploymentElementToCryptoKeySlotMapping | cryptoAlgorithmString, cryptoKeySlot, keySlotUsage, persistencyDeploymentElement, verificationHash | Element-level Crypto mapping |
| PersistencyDeploymentToCryptoKeySlotMapping | cryptoAlgorithmString, cryptoKeySlot, keySlotUsage, persistencyDeployment, verificationHash | Storage-level Crypto mapping |
| PersistencyRedundancyHandling (abstract) | scope (PersistencyRedundancyHandlingScopeEnum) | Base for Checksum and MOutOfN |
| PortPrototype (abstract) | clientServerAnnotation[], senderReceiverAnnotation[], modePortAnnotation[], portPrototypeProps | Base for all ports |
| RPortPrototype | requiredInterface (0..1 tref PortInterface) | Required port |
| ServiceInterface | majorVersion, minorVersion, event[], field[], method[], trigger[] | Adaptive-platform-only |
| SoftwareCluster | artifactChecksum[], artifactLocator[], claimedFunctionGroup[], containedARElement[], containedPackageElement[], containedProcess[], design[], diagnosticDeploymentProps, license, moduleInstantiation[], releaseNotes, typeApproval, vendorId, vendorSignature, version | Uploadable package |
| StartupConfig | environmentVariable[], permissionToCreateChildProcess, processArgument[], processExecutionError, schedulingPolicy, schedulingPriority, terminationBehavior, timeout | Reusable process startup config |
| StateDependentStartupConfig | executionDependency[], functionGroupState (iref), resourceConsumption, resourceGroup, startupConfig (ref) | State-conditional startup |

## Requirements

| Req ID | Requirement | Rationale |
|--------|-------------|-----------|
| (implicit) | A service consumer (RPort) shall be able to use an updated ServiceInterface without code changes when only the minor version was incremented. | Minor version = backward-compatible contract guarantee. |
| (implicit) | A service consumer (RPort) shall be adapted when the major version of the ServiceInterface it depends on is incremented. | Major version = breaking change; compatibility cannot be assumed. |
| (implicit) | A Software Component Framework in C++ is not standardized by AUTOSAR; implementation is freely chosen by the implementer. | Only the ARXML modeling of Software Components is standardized; the C++ binding is implementation-specific. |
| (implicit) | A StartupConfig shall define scheduling policy and priority to allow Execution Management to configure process scheduling. | Execution Management uses StartupConfig to set OS-level scheduling parameters at process launch. |
| (implicit) | A StateDependentStartupConfig shall reference the applicable FunctionGroupState via an instance reference. | Execution Management applies the correct startup configuration depending on the currently active Function Group State. |

## API / Interface

### ServiceInterface ARXML Attributes

| Attribute | Type | Multiplicity | Description |
|-----------|------|-------------|-------------|
| majorVersion | PositiveInteger | 0..1 | Breaking version counter; increase = consumers must adapt. |
| minorVersion | PositiveInteger | 0..1 | Compatible version counter; increase = new features, backward compatible. |
| event | VariableDataPrototype | * | Events offered by the service (publish-subscribe). |
| field | Field | * | Fields offered by the service (getter/setter/notifier). |
| method | ClientServerOperation | * | Methods offered by the service (request-response). |
| trigger | Trigger | * | Triggers offered by the service. |

### Port Model

| Element | Role | Typed By |
|---------|------|----------|
| PPortPrototype | Provider | ServiceInterface (via providedInterface tref) |
| RPortPrototype | Consumer | ServiceInterface (via requiredInterface tref) |
| PortPrototype | Abstract base | PortInterface |

### StartupConfig Key Attributes

| Attribute | Type | Description |
|-----------|------|-------------|
| environmentVariable | TagWithOptionalValue[] | Environment variables set before process launch. |
| processArgument | ProcessArgument[] | Command-line arguments for the process (ordered). |
| schedulingPolicy | String | OS scheduling policy for the initial thread. |
| schedulingPriority | Integer | Requested scheduling priority. |
| terminationBehavior | TerminationBehaviorEnum | How the process terminates. |
| timeout | EnterExitTimeout | Launch and termination timeout. |
| permissionToCreateChildProcess | Boolean | Whether the process may fork child processes. |

## Behavior & Constraints

- A ServiceInterface may be provided by multiple PPorts on the same or different Software Components, each defining a separate Service Instance. Many RPort consumers can connect to the same Service Instance.
- The C++ Software Component Framework is **not standardized** by AUTOSAR; only the ARXML model is standardized. Implementers choose how to realize the modeled component in C++.
- FirewallRule is marked `atp.Status=candidate` for all its attributes, indicating the specification was still under evaluation at R25-11.
- PersistencyRedundancyHandling is an abstract class; concrete subclasses (PersistencyRedundancyChecksum, PersistencyRedundancyMOutOfN) provide the actual redundancy mechanism.
- SoftwareCluster.claimedFunctionGroup allows a Software Cluster to reserve exclusive ownership of a Function Group; no other Software Cluster may use it.
- StateDependentStartupConfig.executionDependency enables ordering of process starts: referenced processes must reach a specified ProcessState before the dependent process starts.
- StartupConfig.permissionToCreateChildProcess set to true transfers process lifecycle management responsibility to the parent process (it must terminate its children).

## Rationale & Design Notes

The major/minor versioning scheme for ServiceInterface reflects a standard semantic versioning pattern applied to automotive service contracts. By formalizing this in the ARXML meta-model (majorVersion and minorVersion attributes on ServiceInterface), AUTOSAR enables toolchains to detect incompatible service version mismatches at integration time rather than at runtime, supporting safer OTA update management where provider and consumer software may be updated independently.

The separation between PPortPrototype (provider) and RPortPrototype (consumer) at the modeling level corresponds directly to the ara::com runtime distinction between service skeleton (server) and proxy (client). This design allows service bindings to be generated from ARXML without application code changes.

The Appendix A meta-class tables serve as a normative quick reference for all ARXML elements referenced throughout the document. The attribute multiplicity and kind (aggr = aggregation, ref = reference, tref = typed reference, attr = attribute) are critical for ARXML authoring tools.

## Implementation Notes for C++

- `ara::com` generates a **skeleton** class from a PPort's ServiceInterface (server-side) and a **proxy** class from an RPort's ServiceInterface (client-side). The generated classes expose the events, methods, and fields defined in the ServiceInterface.
- The `majorVersion` and `minorVersion` values are available at runtime via the proxy's service handle, enabling applications to perform runtime version compatibility checks if needed.
- `StartupConfig.schedulingPolicy` and `schedulingPriority` correspond to POSIX scheduling policy (`SCHED_FIFO`, `SCHED_RR`, etc.) and priority values; Execution Management sets these via the OS process creation APIs.
- `StateDependentStartupConfig.executionDependency` maps to Execution Management's process dependency resolution: it waits until the dependency's process reaches the required `ProcessState` (e.g., `kRunning`) before launching the dependent process.

## Open Points / TBDs

- The C++ Software Component Framework is not standardized; vendor and project-specific implementations are expected. Portability of application code between different AP implementations depends on the ara:: API surface only.
- FirewallRule attributes are all marked `atp.Status=candidate`; their final form may differ in subsequent AUTOSAR releases.
- The exact behavior of `PersistencyRedundancyHandling.scope` is not detailed in this document; refer to the AUTOSAR Persistency specification.

## Cross-References

- **Source:** AUTOSAR_AP_EXP_SWArchitecture R25-11, §13.15, Appendix A (Tables A.1-A.15)
- **Related specs:** [9] AUTOSAR Specification of Manifest (detailed meta-class definitions); [8] COM Management (ara::com skeleton/proxy generation); AUTOSAR Persistency specification (PersistencyRedundancyHandling); AUTOSAR Firewall specification (FirewallRule)
- **Implements:** Service-Oriented Communication contract model; ARXML meta-class reference catalogue
- **ARXML:** ServiceInterface, PPortPrototype, RPortPrototype, PortPrototype, AdaptiveApplicationSwComponentType, DiagnosticContributionSet, FirewallRule, ModeDeclaration, ModeDeclarationGroup, PersistencyDeploymentElementToCryptoKeySlotMapping, PersistencyDeploymentToCryptoKeySlotMapping, PersistencyRedundancyHandling, SoftwareCluster, StartupConfig, StateDependentStartupConfig
