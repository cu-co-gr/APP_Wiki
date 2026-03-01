---
title: "Adaptive Methodology Library — Software Packaging, Mentioned Class Tables, and Change History"
slug: "tr-meth-methodology-library-pp133-139"
doc_source: "AUTOSAR_AP_TR_Methodology"
doc_version: "R25-11"
doc_type: "TR"
page_range: "133-139"
section_ids: ["3.11", "3.11.1", "3.11.2", "A", "B"]
cluster: "Methodology"
tags: ["methodology-library", "software-packaging", "task-definition", "work-product", "build-sw-target", "define-sw-package", "update-campaign", "adaptive-software-package", "SW-package-description", "update-campaign-description", "metaclass", "Executable", "Machine", "Process", "SoftwareCluster", "PortInterface", "ARXML", "SPEM", "change-history"]
related: ["tr-meth-methodology-library-pp123-132", "tr-meth-use-cases-pp75-82"]
depends_on: []
implements: []
arxml_refs: []
uml_artifacts: []
status: "extracted"
extraction_date: "2026-02-28"
confidence: "high"
notes: "Covers the Software Packaging library definitions (§3.11), the Mentioned Class Tables appendix (§A: Executable, Machine, Process, SoftwareCluster, PortInterface metaclasses), and the Change History appendix (§B, releases R17-03 through R25-11). No new specification items were added or changed in R25-11."
---

# Adaptive Methodology Library — Software Packaging, Mentioned Class Tables, and Change History

## Purpose

This final chunk covers three topics: the formal Methodology Library definitions for the **Software Packaging** method content package (§3.11); the **Mentioned Class Tables** appendix (§A) providing ARXML metaclass definitions for the core AP classes (Executable, Machine, Process, SoftwareCluster, PortInterface); and the **Change History** appendix (§B) tracing the evolution of specification items from R17-03 through R25-11.

## Scope & Boundaries

**§3.11 — Software Packaging** covers 3 tasks and 3 work products:
- Tasks: Build SW for target runtime environment, Define SW Package, Specify Update Campaign
- Work Products: Adaptive Software Package, SW Package Description, Update Campaign Description

**Appendix A — Mentioned Class Tables** covers 5 metaclasses:
- Executable (Table A.1)
- Machine (Table A.2)
- PortInterface (abstract) (Table A.3)
- Process (Table A.4)
- SoftwareCluster (Table A.5)

**Appendix B — Change History** covers releases R17-03 through R25-11 (no changes in R25-11).

## Key Concepts

| Term | Definition |
|------|------------|
| Adaptive Software Package | Deliverable — deployment container. Extended by Adaptive Software Binary, Diagnostic Manager Binary, and SW Package Description. |
| SW Package Description | Artifact (extends Adaptive Software Package) — container to deploy software artifacts to a Machine, consisting of one or more Software Clusters (including Software Cluster Manifests) and the Software Package Manifest. |
| Update Campaign Description | Deliverable — a coordinated set of changes (add, update, remove) to Adaptive Software Packages for a whole vehicle. References TPS Manifest Specification (Vehicle Package chapter). |
| Executable (metaclass) | AUTOSAR AP metamodel class representing an executable program. Only used by AUTOSAR Adaptive Platform. Base classes include ARElement, ARObject, AtpClassifier, UploadableDesignElement, UploadablePackageElement. Key attributes: implementationProps, minimumTimerGranularity, reportingBehavior, rootSwComponentPrototype, suspendToRamAwareness, version. |
| Machine (metaclass) | AUTOSAR AP metamodel class representing an Adaptive AUTOSAR Software Stack. Only used by AUTOSAR Adaptive Platform. Key attributes: defaultApplicationTimeout, environmentVariable, machineDesign (ref to Machine Design), moduleInstantiation, processor, secureCommunicationDeployment, trustedPlatformExecutableLaunchBehavior. |
| PortInterface (abstract metaclass) | Abstract base class for interfaces provided or required by ports of software components. Subclasses include ServiceInterface, ClientServerInterface, DiagnosticPortInterface, ModeSwitchInterface, TriggerInterface, and many others. Key attribute: namespace (SymbolProps, AP-only) for code artifact namespace generation. |
| Process (metaclass) | AUTOSAR AP metamodel class providing information required to execute the referenced Executable. Key attributes: design (ref to ProcessDesign), executable (ref list), functionClusterAffiliation, numberOfRestartAttempts, preMapping, processStateMachinePrototype, stateDependent StartupConfig. |
| SoftwareCluster (metaclass) | AUTOSAR AP metamodel class representing an uploadable software package. Attributes: artifactChecksum, artifactLocator, claimedFunctionGroup, containedARElement, containedPackageElement, containedProcess, design (ref to SoftwareClusterDesign), diagnosticDeploymentProps, license, moduleInstantiation, releaseNotes, typeApproval, vendorId, vendorSignature (CryptoService Certificate), version. |

## Architecture

**Software Packaging — Task-to-work-product relationships:**

| Task (Table #) | Consumes | Produces |
|---|---|---|
| Build SW for target runtime environment (3.88) | Adaptive Software Implementation (1) | Adaptive Software Binary (1), Diagnostic Manager Binary (1) |
| Define SW Package (3.89) | — | SW Package Description (1) |
| Specify Update Campaign (3.90) | — | Update Campaign Description (1) |

**Software Packaging — Work product inheritance:**
```
Adaptive Software Package (Deliverable, no kind specified)
  ├── Adaptive Software Binary (Artifact, extends Adaptive Software Package)
  ├── Diagnostic Manager Binary (Artifact, extends Adaptive Software Package)
  └── SW Package Description (Artifact, extends Adaptive Software Package)

Update Campaign Description (Deliverable, no kind specified)
```

**SoftwareCluster metaclass structure:**
```
SoftwareCluster
  ├── artifactChecksum [*] (ArtifactChecksum) — checksums for contained artifacts
  ├── artifactLocator [*] (ArtifactLocator) — artifact location references
  ├── claimedFunctionGroup [*] ref (ModeDeclarationGroupPrototype) — reserved function groups
  ├── containedARElement [*] ref (ARElement) — model elements not from UploadablePackageElement
  ├── containedPackageElement [*] ref (UploadablePackageElement) — manifest content elements
  ├── containedProcess [*] ref (Process) — processes contained in this cluster
  ├── design [*] ref (SoftwareClusterDesign) — associated SW Cluster Designs (atpUriDef)
  ├── diagnosticDeploymentProps [0..1] ref (SoftwareClusterDiagnosticDeploymentProps)
  ├── license [*] ref (Documentation) — full text of open-source licenses
  ├── moduleInstantiation [*] ref (AdaptiveModuleInstantiation) — required module instances
  ├── releaseNotes [0..1] ref (Documentation) — change descriptions since previous version
  ├── typeApproval [0..1] attr (String) — homologation information (country-specific)
  ├── vendorId [0..1] attr (PositiveInteger) — AUTOSAR vendor list ID
  ├── vendorSignature [0..1] ref (CryptoService Certificate) — vendor's signature certificate
  └── version [0..1] attr (StrongRevisionLabelString) — version information
```

## Requirements

| Req ID | Requirement | Rationale |
|--------|-------------|-----------|
| (Table 3.88) | Build SW for target runtime environment: software components are linked together with serialization code and necessary middleware libraries. Together with the main function, the executable is built. Consumes: Adaptive Software Implementation (1). Produces: Adaptive Software Binary (1), Diagnostic Manager Binary (1). | Formal library entry for the production build task, distinguishing it from the test-environment build. |
| (Table 3.89) | Define SW Package: software is deployed by means of a Software Package. See TR_AMETH_00006, TR_AMETH_00206, TR_AMETH_00218, TR_AMETH_00219. Produces: SW Package Description (1). | Formal library entry linking the packaging task to its detailed specification items from §2.11. |
| (Table 3.90) | Specify Update Campaign: see TR_AMETH_00220 and TR_AMETH_00221. Produces: Update Campaign Description (1). | Formal library entry for the update campaign specification task. |
| (Table 3.91) | Adaptive Software Package: extended by Adaptive Software Binary, Diagnostic Manager Binary, SW Package Description. No kind or description specified in the library entry. | Container work product for all packaging outputs. |
| (Table 3.92) | SW Package Description: container to deploy software artifacts to a machine, consisting of one or more Software Clusters (including Software Cluster Manifests) and the Software Package Manifest. See chapter Software Packaging in the adaptive methodology document. Extends: Adaptive Software Package. Produced by: Define SW Package (1:1). | Formal definition of the SW Package Description as the deployment manifest. |
| (Table 3.93) | Update Campaign Description: an update campaign is a coordinated set of changes (add, update, remove) to Adaptive Software Packages for a whole vehicle. See chapter Vehicle Package in TPS Manifest Specification. No kind specified. Produced by: Specify Update Campaign (1:1). | Formal definition establishing the vehicle-scope update campaign as a distinct work product. |

## API / Interface

**Executable metaclass key attributes:**

| Attribute | Type | Multiplicity | Description |
|---|---|---|---|
| implementationProps | ImplementationProps | * | Implementation-specific properties for building the Executable |
| minimumTimerGranularity | TimeValue | 0..1 | Minimum timer resolution (one tick) required by this Executable |
| reportingBehavior | ExecutionStateReportingBehaviorEnum | 0..1 | Controls execution state reporting behavior |
| rootSwComponentPrototype | RootSwComponentPrototype | 0..1 | Root SW composition of the Executable (supports instance reference definition) |
| suspendToRamAwareness | SuspendToRamAwarenessEnum | 0..1 | Awareness type for suspend-to-RAM (candidate status) |
| version | StrongRevisionLabelString | 0..1 | Executable version |

**Machine metaclass key attributes:**

| Attribute | Type | Multiplicity | Description |
|---|---|---|---|
| defaultApplicationTimeout | EnterExitTimeout | 0..1 | Default timeout for launching/terminating applications |
| environmentVariable | TagWithOptionalValue | * | Environment variables added to the machine-level environment (atpSplitable) |
| machineDesign | MachineDesign | 0..1 ref | Reference to the Machine Design this Machine implements |
| moduleInstantiation | AdaptiveModuleInstantiation | * | Configuration of Adaptive AUTOSAR module instances running on the Machine (atpSplitable) |
| processor | Processor | * | Collection of processors owned by the enclosing Machine |
| secureCommunicationDeployment | SecureCommunicationDeployment | * | Secure communication protocol configuration (atpSplitable) |
| trustedPlatformExecutableLaunchBehavior | TrustedPlatformExecutableLaunchBehaviorEnum | 0..1 | Controls authentication behavior for Executable launch |

**Process metaclass key attributes:**

| Attribute | Type | Multiplicity | Description |
|---|---|---|---|
| design | ProcessDesign | 0..1 ref | Identification of design-time representation (ProcessDesign) for this Process |
| executable | Executable | * ref | References to Executables executed in this Process (atpUriDef) |
| functionClusterAffiliation | String | 0..1 | Specifies which functional cluster this Process is affiliated with |
| numberOfRestartAttempts | PositiveInteger | 0..1 | Number of restart attempts if start fails (0 or absent = start once; 1 = start a second time) |
| preMapping | Boolean | 0..1 | Whether the Executable is preloaded into memory |
| processStateMachinePrototype | ModeDeclarationGroupPrototype | 0..1 | Set of Process States for the Process; supports modeling of execution dependencies via process state condition |
| stateDependentStartupConfig | StateDependentStartupConfig | * | Applicable startup configurations |

**PortInterface abstract metaclass:**
- Base classes: ARElement, ARObject, AtpBlueprint, AtpBlueprintable, AtpClassifier, AtpType, CollectableElement, Identifiable, MultilanguageReferrable, PackageableElement, Referrable
- Subclasses (partial): AbstractRawDataStreamInterface, ClientServerInterface, CryptoInterface, DataInterface, DiagnosticPortInterface, FirewallStateSwitchInterface, IdsmAbstractPortInterface, LogAndTraceInterface, ModeSwitchInterface, NetworkManagementPortInterface, PersistencyInterface, PlatformHealthManagementInterface, **ServiceInterface**, StateManagementPortInterface, TriggerInterface
- Key attribute: `namespace` (SymbolProps, ordered, atpSplitable) — AP-only; defines hierarchical namespace for code artifact generation from ServiceInterface definitions.

## Behavior & Constraints

**Software Packaging library constraints:**
- `Adaptive Software Package` has no explicit kind or description in its library table (Table 3.91) — it is a pure container.
- `Update Campaign Description` also has no kind specified.
- `Build SW for target runtime environment` is in package `SWPackaging` (not `SWClusterIntegration`), clearly separating the integration-time test build from the packaging-time production build.

**Executable metaclass constraints:**
- `Executable` is only used by the AUTOSAR Adaptive Platform (not CP).
- Recommended package: `Executables`.
- Base classes include `UploadableDesignElement` and `UploadablePackageElement`, making it a directly uploadable model element.

**Machine metaclass constraints:**
- `Machine` is only used by the AUTOSAR Adaptive Platform (not CP).
- Recommended package: `Machines`.
- The `machineDesign` attribute (ref to MachineDesign) establishes the design-to-deployment link at the metaclass level.

**Process metaclass constraints:**
- `Process` is only used by the AUTOSAR Adaptive Platform (not CP).
- Recommended package: `Processes`.
- `numberOfRestartAttempts` semantics: 0 (or absent) = start once; 1 = start a second time (i.e., one additional attempt beyond the first).
- Process state machine prototype states must not be modeled arbitrarily — supported states are standardized in SWS Execution Management [12].

**SoftwareCluster metaclass constraints:**
- `SoftwareCluster` is only used by the AUTOSAR Adaptive Platform (not CP).
- Recommended package: `SoftwareClusters`.
- `claimedFunctionGroup`: allows a Software Cluster to reserve a Function Group so no other Software Cluster can use it.
- `typeApproval`: carries country-specific homologation information — important for automotive regulatory compliance.
- `vendorSignature`: reference to a CryptoService Certificate representing the vendor's signature for package authenticity verification.

## Rationale & Design Notes

**What does the Change History reveal about the methodology's evolution?**

The change history (Appendix B, releases R17-03 through R25-11) reveals several important evolution patterns:

1. **R17-03 (initial release)**: Established the foundational specification items (TR_AMETH_00001 through TR_AMETH_00035) covering the basic development workflow from service interfaces through machine configuration and software deployment.

2. **R17-10**: Added the five-domain development structure (TR_AMETH_00200), Function Architecture (TR_AMETH_00201), Vehicle Software Architecture (TR_AMETH_00202), sub-system derivation (TR_AMETH_00203), CP↔AP communication (TR_AMETH_00207, TR_AMETH_00208), and signal-to-service mapping (TR_AMETH_00210).

3. **R18-03**: Introduced diagnostics methodology (TR_AMETH_00212, TR_AMETH_00213), Platform Services and Foundation Module configuration (TR_AMETH_00214, TR_AMETH_00215), Process-to-Machine mapping (TR_AMETH_00216), and Software Packaging activities (TR_AMETH_00218–TR_AMETH_00225). Also added work product documentation requirement (TR_AMETH_00226).

4. **R18-10**: Renamed/refocused several items: "Application Manifest" became "Execution Manifest"; Function Groups replaced Machine States; Executable Groups were deprecated.

5. **R19-11**: Major editorial update — disentangled service interface handling, replaced "executable group" with "adaptive executable" throughout, removed Machine States (replaced by Function Group states), updated diagnostic mapping items to cover all current diagnostic mapping types.

6. **R20-11**: Removed TR_AMETH_00209 (signal-based Service Interface definition).

7. **R21-11**: Added variant handling (TR_AMETH_00251). Major renaming pass: renamed "Abstract Port Interfaces" (TR_AMETH_00001), "Develop Adaptive Software" (TR_AMETH_00002), and many others to align with current AP metamodel terminology. Renamed "Create Adaptive Software Package" (TR_AMETH_00206), "Vehicle Software Architecture" (TR_AMETH_00202).

8. **R22-11, R23-11 (only Execution Manifest update), R24-11, R25-11**: No new or changed specification items — the methodology reached a stable state.

**Why does the PortInterface metaclass have an AP-only namespace attribute?**
The `namespace` attribute on PortInterface (which applies specifically to ServiceInterface subclasses) directly controls C++ code generation. The CP uses C-style function interfaces without namespaces; the AP's C++ model requires proper namespace management for generated proxy/skeleton classes. Adding this as an AP-only attribute to the abstract PortInterface base class (rather than only to ServiceInterface) allows future AP-specific interface types to also benefit from namespace control if needed.

**Why does SoftwareCluster include typeApproval and license attributes?**
These reflect real-world automotive industry requirements:
- `typeApproval`: Automotive software often requires country-specific type approval (homologation) — for example, certain features may be legally required or prohibited in specific markets. Embedding this in the SoftwareCluster model ensures it can be tracked and enforced at the software distribution level.
- `license`: Open-source software (increasingly common in AP implementations) legally requires the distribution of license texts. The `license` attribute allows this legal obligation to be formally modeled and ensured in the Software Package.

## Implementation Notes for C++

**Executable class key considerations:**
- `minimumTimerGranularity`: if an executable requires high-resolution timers, this attribute ensures the OS is configured with adequate timer resolution.
- `suspendToRamAwareness`: relevant for energy management use cases; the executable must be designed to handle suspend/resume gracefully.
- `version`: used by UCM for update management; must follow the StrongRevisionLabelString format.

**Process class key considerations:**
- `preMapping = true`: hints to the OS to pre-load the executable into memory, reducing startup latency. Important for safety-critical applications with deterministic startup time requirements.
- `numberOfRestartAttempts`: setting this to >0 provides fault tolerance for process startup failures, important for platform health management (PHM integration).

**SoftwareCluster class key considerations:**
- `claimedFunctionGroup`: prevents two Software Clusters from managing the same Function Group simultaneously, avoiding lifecycle management conflicts.
- `design` (atpUriDef): the URI definition makes the SoftwareClusterDesign reference visible only in design-level models; at target level, only the InstanceSpecifier is visible.

## Open Points / TBDs

- `Adaptive Software Package` and `Update Campaign Description` work products have no kind specified in the library — future releases may clarify the physical encoding format for these artifacts.
- The `suspendToRamAwareness` attribute on Executable is tagged `atp.Status=candidate`, indicating it may be modified or removed in a future release.
- The `processStateMachinePrototype` note explicitly states that process states "may not be modeled arbitrarily at any stage of the AUTOSAR workflow because the supported states are standardized in the context of SWS Execution Management [12]" — toolchains must enforce this constraint.

## Cross-References

- **Source:** AUTOSAR_AP_TR_Methodology R25-11, §3.11, Appendix A, Appendix B (pp. 123–139)
- **Related specs:**
  - Tables 3.88–3.93, A.1–A.5 in the source document
  - [12] SWS Execution Management (Process state standardization)
  - [13] Specification of UCM (TPS Manifest — Vehicle Package chapter)
  - [5] AUTOSAR Manifest Specification
- **Implements:** All TR_AMETH items from §3.11; metaclass definitions for Executable, Machine, Process, SoftwareCluster, PortInterface
- **ARXML:** SW Package Description (extends Adaptive Software Package); SoftwareCluster, Machine, Executable, Process metaclasses are all AUTOSAR Adaptive Platform exclusive metamodel elements
