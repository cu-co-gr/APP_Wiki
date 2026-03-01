# Master Glossary

*Auto-generated 2026-03-01 from 71 articles. 691 unique terms.*

| Term | Definition | Source |
|------|------------|--------|
| **`ara::core::Deinitialize()`** | Destroys runtime resources; must be called inside `main()` before static destruction | [[exp-pd-core-types]] |
| **`ara::core::ErrorCode`** | Represents a specific error condition; contains an enumeration value (type-erased to integral) + error domain reference + optional user message + vendor-defined supplementary value | [[exp-pd-core-types]] |
| **`ara::core::ErrorDomain`** | Context for a set of error codes; each FC defines one or more error domains | [[exp-pd-core-types]] |
| **`ara::core::Future<T>`** | Asynchronous return type for async function calls; extends `std::future<T>` with `ara::core::Result` interoperability | [[exp-pd-core-types]] |
| **`ara::core::Initialize()`** | Initialises the AUTOSAR Runtime for Adaptive Applications; must be called inside `main()` after static init | [[exp-pd-core-types]] |
| **`ara::core::Promise<T>`** | Used by the server/provider side to set the result of an asynchronous call | [[exp-pd-core-types]] |
| **`ara::core::Result<T>`** | A wrapper type that contains either a value of type T or an `ara::core::ErrorCode`; analogous to `std::expected` | [[exp-pd-core-types]] |
| **`ara::log::Logger::Log`** | Single-call API for sending modelled log messages; enables near-zero cost when log level not reached | [[exp-pd-log-and-trace]] |
| **`GetResult()`** | `Future` method that returns a `Result<T>` (exception-less path) | [[exp-pd-core-types]] |
| **`ValueOrThrow()`** | `Result` method that throws the error as a C++ exception if the Result contains an error; for non-ASIL contexts | [[exp-pd-core-types]] |
| **A/B partition** | Update scenario where the inactive partition (B) is updated while the active partition (A) runs; rollback re-activates A | [[exp-pd-update-config-management]] |
| **aapAPI** | UML stereotype for public API interfaces usable by Adaptive Applications and other Functional Clusters. | [[exp-swa-solution-strategy]] |
| **aapAraComServiceInterface** | UML stereotype for ara::com service interfaces defined and configured in the Manifest. | [[exp-swa-solution-strategy]] |
| **aapInformative** | Stereotype denoting an implementation-specific interaction message; may differ between platform implementations. | [[exp-swa-runtime-view]] |
| **aapInternal** | UML stereotype for interfaces used only internally between Functional Clusters within the platform — NOT standardized. | [[exp-swa-solution-strategy]] |
| **aapPlatformExtension** | UML stereotype for interfaces used only within the platform but realized by third-party or OEM components. | [[exp-swa-solution-strategy]] |
| **aapPortInterface** | UML stereotype for interfaces that relate to a Manifest element via the InstanceSpecifier pattern. | [[exp-swa-solution-strategy]] |
| **Abstract Platform Specification** | A platform-independent component model for vehicle functions and their interaction. Identifies abstract SWCs, abstract PortInterfaces, and connections, disregarding future AP/CP/non-AUTOSAR assignment. | [[tr-meth-use-cases-pp15-24]] |
| **Abstract Port Interface** | A platform-independent interface specifying commands, indications, and attributes that are later concretized as AP methods/events/fields or CP client-server/sender-receiver elements. | [[tr-meth-use-cases-pp15-24]] |
| **Access control** | Security mechanism implemented by the Gateway for external access; includes transport security and access control policies | [[exp-pd-automotive-api-gateway]] |
| **Access Control Decision** | The outcome of PDP evaluation: allow or deny | [[exp-pd-identity-access-management]] |
| **Access Data** | Automotive API Gateway use case for reading, writing, or subscribing to in-vehicle data from Onboard or Offboard clients. | [[exp-swa-use-case-view-pp188-197]] |
| **Accessor** | Native interface managing read/write access to memory allocated in a Buffer; operations: Create, Get, Set, operator[]. | [[exp-swa-building-block-view-pp134-143]] |
| **Activate Campaign** | Abstract base use case for triggering modification of software (install/update/remove) on individual machines within a vehicle. | [[exp-swa-use-case-view-pp208-213]] |
| **Activate Non-Safety Relevant Campaign** | Specialisation of Activate Campaign without safety-state constraints; optionally involves driver interaction. | [[exp-swa-use-case-view-pp208-213]] |
| **Activate Safety Relevant Campaign** | Specialisation of Activate Campaign where OEM-specific safe state must be ensured before activation; requires Vehicle State Manager check. | [[exp-swa-use-case-view-pp208-213]] |
| **Activate SW Package** | UCM use case for activating a processed Software Package, shutting down old processes and removing previous versions. | [[exp-swa-use-case-view-pp198-207]] |
| **Adaptive Application** | Software built on top of the AUTOSAR Adaptive Platform, directly consuming interfaces provided by Functional Clusters. | [[exp-swa-system-scope-and-context]] |
| **Adaptive Application (AA)** | Application software running on top of ARA; restricted to PSE51 for OS interaction | [[exp-pd-architecture-overview]] |
| **Adaptive Platform (AP)** | AUTOSAR's second software platform targeting high-performance computing ECUs with flexible, service-oriented software | [[exp-pd-technical-scope-approach]] |
| **Adaptive Platform Foundation** | FCs providing fundamental platform capabilities (e.g., Execution Management, OS interface) — typically library-based | [[exp-pd-architecture-overview]] |
| **Adaptive Platform Services** | FCs providing standard platform services accessible remotely — service-based | [[exp-pd-architecture-overview]] |
| **Adaptive Software** | An application-level or platform-level software entity tailored for the AUTOSAR Adaptive Platform. May consist of multiple Executables running in multiple OS Processes. | [[tr-meth-introduction]] |
| **Adaptive Software Binary** | Artifact — the final linked executable containing one or more software components. Produced by both Build SW for test environment and Build SW for target runtime environment. | [[tr-meth-methodology-library-pp123-132]], [[tr-meth-use-cases-pp45-54]], [[tr-meth-use-cases-pp65-74]] |
| **Adaptive Software Build Configuration** | Artifact (kind: build scripts) — compiler/linker settings defining the build chain. Platform-implementation-specific. | [[tr-meth-methodology-library-pp93-102]], [[tr-meth-use-cases-pp45-54]] |
| **Adaptive Software Generated Item** | Artifact (kind: GeneratedCode) — generated header files and implementations for adaptive interfaces (proxy/skeleton headers + SOME/IP serialization source code). | [[tr-meth-methodology-library-pp93-102]], [[tr-meth-use-cases-pp45-54]] |
| **Adaptive Software Glue Code** | Artifact — integration-time generated code (serialization, proxy/skeleton implementations, etc.). In/out relationship with Build SW for test environment. | [[tr-meth-methodology-library-pp123-132]], [[tr-meth-use-cases-pp65-74]] |
| **Adaptive Software Implementation** | Deliverable — container for all implementation artifacts. Extended by Source Code, Object Code, Generated Item, and Build Configuration. | [[tr-meth-methodology-library-pp93-102]], [[tr-meth-use-cases-pp45-54]] |
| **Adaptive Software Object Code** | Artifact (kind: ObjectCode) — compiled result; delivered when integrator is not responsible for compilation. | [[tr-meth-methodology-library-pp93-102]], [[tr-meth-use-cases-pp45-54]] |
| **Adaptive Software Package** | Deliverable — deployment container. Extended by Adaptive Software Binary, Diagnostic Manager Binary, and SW Package Description. | [[tr-meth-methodology-library-pp133-139]], [[tr-meth-use-cases-pp75-82]] |
| **Adaptive Software Source Code** | Artifact (kind: SourceCode) — SW component source code + main function per Executable. | [[tr-meth-methodology-library-pp93-102]], [[tr-meth-use-cases-pp45-54]] |
| **AdaptiveApplicationSwComponentType** | Meta-class representing an Adaptive Application software component; typed by a ServiceInterface via Ports; contains an internalBehavior (AdaptiveSwcInternalBehavior). | [[exp-swa-cross-cutting-concepts-pp260-269]] |
| **Add Redundancy** | Supporting use case for storing data together with CRCs/hash values and additional copies; extends store use cases when redundancy is configured. | [[exp-swa-use-case-view-pp188-197]] |
| **ADP** | Acyclic Dependencies Principle — dependencies between building blocks must form a directed acyclic graph. | [[exp-swa-solution-strategy]] |
| **Alive supervision** | PHM check that a supervised entity reports within a configured time window (not too fast, not too slow) | [[exp-pd-safety]] |
| **Alive Supervision** | Checks that a supervised entity is not running too frequently and not too rarely. | [[exp-swa-building-block-view-pp124-133]] |
| **AliveNotification()** | PHM call to the Watchdog Interface, cyclically called to prevent watchdog timeout. | [[exp-swa-runtime-view-pp234-236]], [[exp-swa-runtime-view]] |
| **AliveSupervision** | Supervision mode where PHM monitors periodic checkpoint reports from a process. | [[exp-swa-runtime-view]] |
| **AP Demonstrator** | A dedicated implementation of the Adaptive Platform standard used to validate requirements and verify the abstract software design. | [[exp-swa-solution-strategy-pp36-43]] |
| **AP SWC** | An AUTOSAR software component of the Adaptive Platform, communicating via service-oriented interfaces. | [[tr-meth-use-cases-pp15-24]] |
| **Application Design** | Design-phase description of data types, service interfaces, persistency, crypto, PHM, and time base interfaces — deployment-independent | [[exp-pd-manifest-design]], [[exp-pd-manifest-design]], [[exp-swa-cross-cutting-concepts-pp240-249]] |
| **Application Design Description** | Container Deliverable (ARXML) for all Application Design elements. Extended by Executable Description, Process Design Description, SW Component Design, SW Interaction Description, SW Composition Description, DEXT, Diagnostic Contribution Description, Function Group Configuration, Platform Module Configuration. | [[tr-meth-methodology-library-pp93-102]], [[tr-meth-use-cases-pp35-44]] |
| **Application Package** | Packages containing application components (SOFTWARE_CLUSTER.category = APPLICATION_LAYER). May be installed and removed as needed. | [[exp-swa-deployment-view]] |
| **applyRule()** | OS-level (aapInformative) operation for applying a firewall rule to the TCP/IP stack. | [[exp-swa-runtime-view-pp224-233]] |
| **ARA** | AUTOSAR Runtime for Adaptive Applications — the full set of C++ APIs exposed to Adaptive Applications by Functional Clusters | [[exp-pd-architecture-overview]], [[exp-pd-operating-system]], [[exp-pd-technical-scope-approach]] |
| **ara::aag** | Automotive API Gateway API; provides access for external endpoints to request services from Adaptive Applications; mapping required at the vehicle network border between external protocols and ara::com. | [[exp-swa-cross-cutting-concepts-pp250-259]] |
| **ara::adi::sensoritf** | Sensor interface API; data communication between sensors and data fusion units for automated driving functions; ISO 23150 standard. | [[exp-swa-cross-cutting-concepts-pp250-259]] |
| **ara::com** | The AUTOSAR Adaptive Platform communication API namespace; provides Skeleton (server-side) and Proxy (client-side) generated classes. | [[exp-swa-building-block-view-pp64-73]], [[exp-swa-cross-cutting-concepts-pp250-259]], [[exp-swa-system-scope-and-context]] |
| **ara::core::Future** | Asynchronous return type for service method calls; extends `std::future` with `ara::core::Result` | [[exp-pd-communication-management]] |
| **ara::log** | The AUTOSAR Adaptive Platform logging namespace/framework (short name: `log`). | [[exp-swa-building-block-view-pp54-63]] |
| **ara::phm** | C++ namespace for Platform Health Management API | [[exp-pd-safety]] |
| **ara::rds** | C++ namespace for all Raw Data Stream APIs | [[exp-pd-raw-data-stream]], [[exp-swa-cross-cutting-concepts-pp250-259]] |
| **ara::shwa** | C++ namespace for Safe Hardware Acceleration API | [[exp-pd-safety]] |
| **Architecture Description** | A description conformant to ISO/IEC 42010, addressing stakeholder concerns via defined viewpoints and architecture models. | [[exp-swa-introduction]] |
| **Architecture Rationale** | Explanation and justification of key architectural decisions; high-level rationale is in this document, in-depth decisions are in EXP_SWArchitecturalDecisions. | [[exp-swa-introduction]] |
| **Artifact** | A work product produced within a workflow step; may extend a Deliverable. | [[tr-meth-methodology-library-pp83-92]] |
| **ASIL** | Automotive Safety Integrity Level (A–D); characterises the safety risk reduction required | [[exp-pd-safety]] |
| **Associated uploadable elements** | Artifact (ARXML, extends SW Cluster Design Description) — registers all required uploadable elements (Machine Design, Process Design Descriptions, etc.) associated with the software cluster. | [[tr-meth-methodology-library-pp113-122]], [[tr-meth-use-cases-pp65-74]] |
| **ATAM** | Architecture Tradeoff Analysis Method — a systematic approach to architecture evaluation using quality attribute trees and scenarios. | [[exp-swa-quality-requirements]] |
| **AuthCipherCtx** | Generalized authenticated cipher context (e.g., AES-GCM). | [[exp-swa-building-block-view-pp94-103]] |
| **Authenticated Startup** | EM feature that validates authenticity and integrity of each Application before launching it | [[exp-pd-execution-management]] |
| **Authentication** | Port interface for UDS Authentication (0x29) service; certificate-based bidirectional and unidirectional verification. | [[exp-swa-building-block-view-pp154-163]] |
| **Automotive API** | Standardised vehicle data interface; allows off-board and on-board clients to access vehicle data independently of vehicle type, manufacturer, or internal representation | [[exp-pd-automotive-api-gateway]] |
| **Automotive API Gateway** | FC in the Vehicle Services group that implements the Automotive API; acts as a VISS server | [[exp-pd-automotive-api-gateway]], [[exp-swa-building-block-view-pp74-83]] |
| **AUTOSAR Adaptive Platform** | A second AUTOSAR software platform targeting high-performance computing, flexible configuration, and OTA updates — complementary to Classic Platform. | [[exp-swa-introduction]], [[exp-swa-overview-and-goals]] |
| **AUTOSAR Classic Platform** | Existing AUTOSAR platform targeting deeply embedded, resource-constrained ECUs with fixed control software; does not address HPC, OTA, or complex external connectivity needs. | [[exp-swa-overview-and-goals]] |
| **Back-end Server** | OEM-managed server holding the repository of Adaptive Software Packages for distribution to vehicles in the field. | [[tr-meth-use-cases-pp75-82]] |
| **Backend Package** | Vendor-independent package format for OEM backend interoperability; contains Software Package + ARXML Manifest | [[exp-pd-update-config-management]] |
| **Black box of contained SW** | Artifact (ARXML, extends SW Cluster Design Description) — outlines communication endpoints as delegation ports of the software cluster's enclosed software at early design stage, before Application Design Description is available. | [[tr-meth-methodology-library-pp113-122]], [[tr-meth-use-cases-pp55-64]] |
| **BlockService** | Extension meta-information service for block cipher contexts — provides IV/nonce size information. | [[exp-swa-building-block-view-pp94-103]] |
| **Bottom-up approach** | Design flow from concrete/fine-grained to abstract/coarse-grained: SWC → Binary → Software Cluster → System. | [[tr-meth-introduction]] |
| **Buffer** | Native interface managing memory allocation for host or hardware-accelerator operations; operation: Create. | [[exp-swa-building-block-view-pp134-143]] |
| **Builder pattern** | Design pattern used for non-modelled message construction in `ara::log` | [[exp-pd-log-and-trace]] |
| **Building Block** | A Functional Cluster, described by its interfaces, responsibilities, daemon status, and interdependencies. | [[exp-swa-building-block-view-pp44-53]] |
| **Bus-sleep mode** | Low-power state entered by a node when no NM messages are received for a configured timeout | [[exp-pd-network-management]] |
| **Callback** | Dynamic platform extension — registered/unregistered at runtime, supports multiple registrations. | [[exp-swa-solution-strategy]] |
| **Callout** | Static platform extension — one implementation per project, linked at compile time, no runtime variability. | [[exp-swa-solution-strategy]] |
| **Campaign** | A coordinated vehicle-wide software update operation managed by VUCM. | [[exp-swa-building-block-view-pp144-153]] |
| **CampaignState** | V-UCM state machine field tracking the overall update campaign status | [[exp-pd-update-config-management-2]] |
| **CAN-XL** | Physical layer option for AP; supports tunneling of Ethernet frames through CAN XL network | [[exp-pd-communication-management]] |
| **Cancel Campaign** | Use case for cancelling an ongoing campaign and reverting all instances to their pre-campaign state. | [[exp-swa-use-case-view-pp208-213]] |
| **CancellationHandler** | Native interface holding shared state for cancellation of diagnostic service execution. | [[exp-swa-building-block-view-pp144-153]] |
| **Category** | A grouping of Functional Clusters by user-facing function type (Runtime, Communication, Storage, Security, Safety, Diagnostics, Configuration). | [[exp-swa-solution-strategy]] |
| **Certificate** | X.509 Certificate interface providing access to certificate fields and verification. | [[exp-swa-building-block-view-pp114-123]] |
| **CertSignRequest** | Certificate Signing Request (CSR) object interface. | [[exp-swa-building-block-view-pp114-123]] |
| **Chain of Trust** | A sequence of authenticated hand-offs from the Trust Anchor through bootloader, OS, EM, and finally each AA | [[exp-pd-execution-management]], [[exp-swa-cross-cutting-concepts]] |
| **Change Function Group State** | Use case describing the transition of a Function Group to a new state, causing processes to start or stop. | [[exp-swa-use-case-view]] |
| **Change System State** | Use case describing a state change of the running system (process set) triggered by an SMControlApplication. | [[exp-swa-use-case-view]] |
| **checkAccess()** | Internal (aapInformative) PHM operation verifying whether the caller is allowed to report the checkpoint. | [[exp-swa-runtime-view-pp234-236]] |
| **Checkpoint** | A named point in the control flow reported by a supervised entity to PHM via `ReportCheckpoint()`. | [[exp-swa-building-block-view-pp124-133]] |
| **checkSupervisions()** | Internal PHM operation that regularly checks all registered supervisions (Alive, Deadline, Logical). | [[exp-swa-runtime-view-pp234-236]] |
| **CKI** | Crypto Key Interface — the key management interface within the Crypto Stack | [[exp-pd-cryptography]] |
| **Classic Platform (CP)** | AUTOSAR's original platform for deeply-embedded, signal-based ECUs | [[exp-pd-technical-scope-approach]] |
| **CMP** | Certificate Management Provider — `ara::crypto::x509` component managing X.509 certificates, CRLs, and OCSP | [[exp-pd-cryptography]] |
| **Communication Management** | The AP Functional Cluster responsible for all service-oriented communication — intra-process, inter-process, and inter-machine. | [[exp-swa-building-block-view-pp64-73]] |
| **Communication Management (CM)** | FC providing all inter-application communication on AP, based on SOA | [[exp-pd-communication-management]] |
| **CommunicationControl** | Diagnostic Management uses this interface to realise UDS Service 0x28 (CommunicationControl). | [[exp-swa-building-block-view-pp174-177]] |
| **Condition** | Port interface for diagnostic condition management (DiagnosticConditionInterface); controls FaultDetectionCounter conditions. | [[exp-swa-building-block-view-pp154-163]] |
| **Consumedby** | Relationship indicating which tasks consume a given work product. | [[tr-meth-methodology-library-pp83-92]] |
| **Consumes** | Relationship indicating a task requires a work product as input. | [[tr-meth-methodology-library-pp83-92]] |
| **ContextDataProvider** | Callback interface for applications to modify context data of security events. | [[exp-swa-building-block-view-pp114-123]] |
| **Conversation** | Native interface providing functionality to handle diagnostic conversations (sessions, security levels). | [[exp-swa-building-block-view-pp144-153]] |
| **Core** | The Functional Cluster providing platform initialization/de-initialization, process termination, and memory management APIs. | [[exp-swa-building-block-view-pp54-63]] |
| **Core Types** | Foundational C++ types and functions shared across all ARA Functional Cluster public interfaces | [[exp-pd-core-types]] |
| **Corruption** | Consequence of corrupted system resources (stack/heap overflow, hardware memory flaw); non-recoverable; leads to immediate process termination. | [[exp-swa-cross-cutting-concepts-pp240-249]] |
| **CP SWC** | An AUTOSAR software component of the Classic Platform, communicating via signal-based interfaces. | [[tr-meth-use-cases-pp15-24]] |
| **CRC** | Cyclic Redundancy Check — used as part of redundant information for data integrity | [[exp-pd-persistency]] |
| **CRL** | Certificate Revocation List — list of revoked certificates; managed by CMP | [[exp-pd-cryptography]] |
| **Crypto Driver** | Lower-level component implementing crypto operations; may be an HSM, TEE, or software library | [[exp-pd-cryptography]] |
| **Crypto FC** | Functional Cluster providing cryptographic operations and key management to applications and other FCs | [[exp-pd-cryptography]] |
| **Crypto Provider** | External component providing cryptographic routine implementations and hash functions to the platform. | [[exp-swa-system-scope-and-context]] |
| **Crypto Service Manager** | Optional central unit coordinating platform-level tasks (access control, certificate storage) across applications; handles offloading to Crypto Driver | [[exp-pd-cryptography]] |
| **Crypto Stack** | The layered software stack: application → CryptoAPI → Crypto Service Manager → Crypto Driver | [[exp-pd-cryptography]] |
| **CryptoAPI** | The standardised interface exposed by FC Crypto to applications and other FCs | [[exp-pd-cryptography]] |
| **CryptoContext** | Common interface for a mutable cryptographic context (not bound to a single object). | [[exp-swa-building-block-view-pp84-93]] |
| **CryptoObject** | Common interface for all cryptographic objects recognizable by the CryptoProvider. | [[exp-swa-building-block-view-pp104-113]] |
| **CryptoPrimitiveId** | Common interface for identification of all CryptoPrimitives and their keys/parameters. | [[exp-swa-building-block-view-pp104-113]] |
| **CryptoProvider** | Factory interface for all supported cryptographic primitives and their keys; the trusted environment for internal crypto communications. | [[exp-swa-building-block-view-pp84-93]] |
| **CryptoService** | Extension meta-information service for cryptographic contexts — provides block size and max input/output sizes. | [[exp-swa-building-block-view-pp94-103]] |
| **CryptoStack** | The internal interface through which other Functional Clusters access Cryptography services. | [[exp-swa-building-block-view-pp84-93]] |
| **D-PDU API** | Diagnostic Protocol Data Unit API (ISO 22900) — used by Flashing Adapter to communicate with Classic ECUs | [[exp-pd-update-config-management-2]], [[exp-swa-building-block-view-pp134-143]] |
| **Daemon-based** | A Functional Cluster intended to run as a dedicated background process. Non-daemon clusters are libraries linked into the application process. | [[exp-swa-building-block-view-pp44-53]] |
| **DataElement** | Generated port interface for read requests for Data Elements (per DiagnosticDataElementInterface). | [[exp-swa-building-block-view-pp154-163]] |
| **DataElement individual** | Highest-abstraction DiagnosticPortInterface; each request/response parameter has its own interface | [[exp-pd-diagnostics]] |
| **DataIdentifier** | Generated port interface for ReadDataByIdentifier/WriteDataByIdentifier (per DiagnosticDataIdentifierInterface). | [[exp-swa-building-block-view-pp154-163]] |
| **Datatypes for the Adaptive Platform** | Deliverable (ARXML) — AP-specific data types required for the AP instance, including application data types, C++ implementation data types, and necessary data type mapping sets. Some may be defined as platform data types by AUTOSAR. | [[tr-meth-methodology-library-pp113-122]], [[tr-meth-use-cases-pp35-44]] |
| **DDS** | Data Distribution Service (OMG) — alternative publish-subscribe communication protocol | [[exp-pd-communication-management]], [[exp-swa-cross-cutting-concepts-pp250-259]] |
| **Deadline supervision** | PHM check that execution steps complete within configured minimum and maximum time limits | [[exp-pd-safety]] |
| **Deadline Supervision** | Checks that steps in a supervised entity are executed within configured minimum and maximum time. | [[exp-swa-building-block-view-pp124-133]] |
| **DeadlineSupervision** | Supervision mode checking time between two checkpoints. | [[exp-swa-runtime-view]] |
| **Decrypt Persistent Data** | Supporting use case for decrypting persistent data using Cryptography; extends read use cases when encryption is configured. | [[exp-swa-use-case-view-pp188-197]] |
| **Deep packet inspection (DPI)** | Filtering at the application layer protocol level; inspects payload content | [[exp-pd-firewall]] |
| **Default action** | The action taken when no firewall rule matches a packet | [[exp-pd-firewall]] |
| **Deliverable** | A work product that is a primary output — a formal artifact handed between organizations. | [[tr-meth-methodology-library-pp83-92]] |
| **delta package** | Software Package containing only the changes from a previous version (incremental update) | [[exp-pd-update-config-management]] |
| **Deployment information** | Integrator-provided configuration containing network endpoint (IP, port) or stream ID / destination MAC address | [[exp-pd-raw-data-stream]] |
| **Detect and Correct Data Errors** | Supporting use case for detecting and correcting data errors using CRC/hash and redundant copies; extends read use cases when redundancy is configured. | [[exp-swa-use-case-view-pp188-197]] |
| **Detect and Correct Data Errors (ref)** | Redundancy sub-scenario invoked when redundancy is enabled in the Manifest. | [[exp-swa-runtime-view-pp224-233]] |
| **Device** | SHWA interface for querying device capabilities (CPU, GPU, accelerator). | [[exp-swa-building-block-view-pp124-133]] |
| **DeviceSelector** | SHWA interface/functor for selecting an appropriate device. | [[exp-swa-building-block-view-pp124-133]] |
| **DEXT** | Diagnostic Extract Template — AUTOSAR CP format used to configure DM | [[exp-pd-diagnostics]], [[tr-meth-methodology-library-pp103-112]], [[tr-meth-use-cases-pp45-54]] |
| **DHCPv4** | Dynamic Host Configuration Protocol v4 (external standard); enables IPv4 endpoint to obtain network configuration dynamically from a serving instance. | [[exp-swa-cross-cutting-concepts-pp250-259]] |
| **DHCPv6** | DHCP for IPv6 (supported); enables IPv6 endpoint to obtain network configuration dynamically; Dhcpv6Props configurable in Manifest. | [[exp-swa-cross-cutting-concepts-pp250-259]] |
| **Diagnostic Application** | An application triggering update operations as part of a diagnostic routine on behalf of an external diagnostic client. | [[exp-swa-use-case-view-pp208-213]] |
| **Diagnostic Contribution Description** | Artifact (ARXML) — collection of references to DEXT elements in scope of the Diagnostic Manager for a specific Software Cluster. Extends both Application Design Description and Diagnostic Design. | [[tr-meth-methodology-library-pp103-112]], [[tr-meth-use-cases-pp45-54]] |
| **Diagnostic Conversation** | A distinct session between one Diagnostic Client and one Diagnostic Server; dynamically allocated at runtime | [[exp-pd-diagnostics]] |
| **Diagnostic Design** | Deliverable (ARXML) — collection of all artifacts in scope of a specific Diagnostic Design: Diagnostic Interface Descriptions, DEXT, and Diagnostic Contribution Description. | [[tr-meth-methodology-library-pp103-112]] |
| **Diagnostic Interface Description** | Artifact (ARXML) — specification of all nine kinds of diagnostic interfaces used in diagnostic ports of adaptive software. Extends Diagnostic Design. | [[tr-meth-methodology-library-pp103-112]], [[tr-meth-use-cases-pp45-54]] |
| **Diagnostic Management** | Daemon-based Functional Cluster handling diagnostic events, storing them persistently, and providing access to external diagnostic clients via UDS/DoIP. Short name: diag. | [[exp-swa-building-block-view-pp144-153]] |
| **Diagnostic Management (DM)** | AP Foundation FC implementing UDS on IP (DoIP) and SOVD diagnostics | [[exp-pd-diagnostics]] |
| **Diagnostic Manager** | Placeholder for the complete functionality of diagnostic communication and event handling. | [[tr-meth-introduction]], [[tr-meth-use-cases-pp45-54]] |
| **Diagnostic Manager Binary** | Artifact — the compiled Diagnostic Manager binary. Produced alongside Adaptive Software Binaries. Extends Adaptive Software Package. | [[tr-meth-methodology-library-pp123-132]], [[tr-meth-use-cases-pp65-74]] |
| **Diagnostic Mappings for Adaptive SW** | Deliverable — maps parts of the diagnostic protocol to one or more service port instances of a particular Executable instance. Defined per TR_AMETH_00212. Extended by SW to Diagnostics Interaction Description. Extends Software Cluster Description. Produced by Integrate Diagnostics. | [[tr-meth-methodology-library-pp123-132]], [[tr-meth-use-cases-pp45-54]], [[tr-meth-use-cases-pp75-82]] |
| **Diagnostic Monitor** | Application-side logic that reports test results to DM for DTC status derivation | [[exp-pd-diagnostics]] |
| **DiagnosticAddress** | A target address used by a UDS diagnostic client to identify a diagnostic server | [[exp-pd-diagnostics]] |
| **DiagnosticContributionSet** | ARXML model element grouping diagnostic contributions (DIDs, DTCs) for a SoftwareCluster | [[exp-pd-diagnostics]], [[exp-swa-cross-cutting-concepts-pp240-249]], [[exp-swa-cross-cutting-concepts-pp260-269]] |
| **DiagnosticEvent** | DM entity that receives test results from a Diagnostic Monitor; UDS DTC status is derived from one or more DiagnosticEvents | [[exp-pd-diagnostics]] |
| **DiagnosticPortInterface** | The interface an AA provides to receive dispatched diagnostic requests from DM | [[exp-pd-diagnostics]] |
| **DiagnosticSovdAbstractContentData** | Native interface providing a rich structured data model (array, record, primitive types) for SOVD content. | [[exp-swa-building-block-view-pp164-173]] |
| **DiagnosticSovdRecordContentElementDataConstIterator** | Const iterator for a SOVD Record content element data collection. | [[exp-swa-building-block-view-pp174-177]] |
| **DiagnosticSovdRecordContentElementDataConstView** | Read-only view onto a DiagnosticSovdAbstractContentData with Record type; supports Find, HasContentElement, and operator[]. | [[exp-swa-building-block-view-pp174-177]] |
| **DiagnosticSovdRecordContentElementDataIterator** | Mutable iterator for a SOVD Record content element data collection. | [[exp-swa-building-block-view-pp174-177]] |
| **DiagnosticSovdRecordContentElementDataView** | Read-write view onto a DiagnosticSovdAbstractContentData with Record type; additionally supports Add, Clear, Erase, Remove, Reserve, SetError. | [[exp-swa-building-block-view-pp174-177]] |
| **DigestService** | Extension meta-information service for digest-producing contexts — provides digest size and state flags. | [[exp-swa-building-block-view-pp94-103]] |
| **DIP** | Dependency Inversion Principle — high-level modules should depend on abstractions, not concrete implementations. | [[exp-swa-solution-strategy]] |
| **Distributed Standardization** | The worldwide, multi-organization model where individual Functional Clusters are specified by separate working groups in separate documents. | [[exp-swa-architecture-constraints]] |
| **DLT** | Diagnostic Log and Trace — the backend protocol used by Log and Trace for remote logging over a network. | [[exp-swa-building-block-view-pp54-63]], [[exp-swa-cross-cutting-concepts-pp250-259]] |
| **DNS** | Domain Name Service (supported); resolves hostnames to IP addresses; dnsServerAddress configurable in Manifest. | [[exp-swa-cross-cutting-concepts-pp250-259]] |
| **DoIP** | Diagnostics over IP (ISO 13400-2) — transport layer for UDS over Ethernet | [[exp-pd-diagnostics]], [[exp-swa-building-block-view-pp164-173]], [[exp-swa-cross-cutting-concepts-pp250-259]], +1 more |
| **DoIPActivationLine** | Platform-extension port interface controlling DoIP activation line state. | [[exp-swa-building-block-view-pp164-173]] |
| **DoIPEntityIdentification** | Platform-extension port interface providing EID (Entity Identification) for DoIP. | [[exp-swa-building-block-view-pp164-173]] |
| **DoIPGroupIdentification** | Platform-extension port interface providing GID (Group Identification) state for DoIP. | [[exp-swa-building-block-view-pp164-173]] |
| **DoIPPowerMode** | Platform-extension port interface controlling power mode via DoIP. | [[exp-swa-building-block-view-pp164-173]] |
| **DoIPTriggerVehicleAnnouncement** | Platform-extension port interface for triggering DoIP vehicle announcements. | [[exp-swa-building-block-view-pp164-173]] |
| **DownloadService** | Port interface for UDS RequestDownload / TransferData / RequestTransferExit service sequence. | [[exp-swa-building-block-view-pp154-163]] |
| **DTC** | Diagnostic Trouble Code — stored when a DiagnosticEvent detects a fault | [[exp-pd-diagnostics]] |
| **DTCInformation** | Port interface providing operations on DTC information per configured Diagnostic Memory destination. | [[exp-swa-building-block-view-pp144-153]] |
| **Dynamic Library** | Plugin configuration variant where the implementation is a shared library (`.so`/`.dll`) referenced from the Manifest; loaded at runtime without code generation. | [[exp-swa-solution-strategy-pp36-43]] |
| **E2E** | End-to-End protection — detects communication faults (lost, repeated, corrupted messages) | [[exp-pd-communication-management]], [[exp-pd-safety]], [[exp-swa-building-block-view-pp64-73]], +1 more |
| **E2E profile** | A specific E2E configuration (counter width, CRC algorithm, etc.) for a particular use case | [[exp-pd-safety]] |
| **E2E state machine** | Monitors communication reliability; used by the receiver to assess channel quality | [[exp-pd-safety]] |
| **ECU ID** | Identifier added by the LT protocol to messages, enabling the logging client to sort/filter by source ECU | [[exp-pd-log-and-trace]] |
| **ECU Resource Description** | Deliverable (ARXML) — definition of hardware resources available on an ECU-HW (physical memory sections, peripherals, pins, hardware connections). Provided by ECU-HW manufacturer/provider. Consumed by Define Machine Manifest. | [[tr-meth-methodology-library-pp103-112]], [[tr-meth-use-cases-pp55-64]] |
| **EcuResetRequest** | Platform-extension port interface for UDS EcuReset (0x11) sub-function handling. | [[exp-swa-building-block-view-pp164-173]] |
| **Encrypt Persistent Data** | Supporting use case for encrypting persistent data; extends store use cases when encryption is configured. | [[exp-swa-use-case-view-pp188-197]] |
| **Encryption** | Persistency feature ensuring confidentiality of stored data | [[exp-pd-persistency]] |
| **EntryPoint** | The main entry point for using the Cryptography API: `LoadCryptoProvider()`, `LoadKeyStorageProvider()`, `LoadX509Provider()`. | [[exp-swa-building-block-view-pp84-93]] |
| **Error** | Inability of an ARA API function to fulfill its specified purpose; often caused by invalid/unexpected input; recoverable — shall be handled by the application. | [[exp-swa-cross-cutting-concepts-pp240-249]] |
| **ErrorDomain "Core"** | Error domain defined by Core Types FC for core error conditions | [[exp-pd-core-types]] |
| **ErrorDomain "Future"** | Error domain defined by Core Types FC for Future-related error conditions | [[exp-pd-core-types]] |
| **ErrorHandler** | Native interface providing asynchronous error handling for hardware-accelerated operations; operations: Create, HandleError. | [[exp-swa-building-block-view-pp134-143]] |
| **ErrorRecoveryTable** | Configuration inside a StateMachine that defines reactions to errors reported by EM or PHM | [[exp-pd-state-management]] |
| **Ethernet** | MAC layer prerequisite for service-oriented communication; configuration parameters defined for automotive Ethernet media. | [[exp-swa-cross-cutting-concepts]] |
| **Ethernet over CAN XL** | Tunnelling of Ethernet frames over CAN XL (CanXlProps in Manifest). | [[exp-swa-cross-cutting-concepts]] |
| **Event** | Port interface defining operations on diagnostic events including DTC number, debouncing status, FDC, and WIR status. | [[exp-swa-building-block-view-pp154-163]] |
| **EventReporter** | Interface used by platform components and applications to report security events to IDSM. | [[exp-swa-building-block-view-pp114-123]], [[exp-swa-building-block-view-pp174-177]] |
| **Executable** | A binary file on the filesystem; corresponds to one or more Process configurations | [[exp-pd-execution-management]], [[exp-swa-cross-cutting-concepts-pp240-249]] |
| **Executable (metaclass)** | AUTOSAR AP metamodel class representing an executable program. Only used by AUTOSAR Adaptive Platform. Base classes include ARElement, ARObject, AtpClassifier, UploadableDesignElement, UploadablePackageElement. Key attributes: implementationProps, minimumTimerGranularity, reportingBehavior, rootSwComponentPrototype, suspendToRamAwareness, version. | [[tr-meth-methodology-library-pp133-139]] |
| **Executable Description** | Artifact (ARXML) describing an Executable containing one or more SWCs. Extended by SW Composition Description. Extends Application Design Description. Input to Define Process Design. | [[tr-meth-methodology-library-pp93-102]], [[tr-meth-use-cases-pp35-44]] |
| **Execution Management (EM)** | The first AP process launched by the OS; manages platform and application lifecycle | [[exp-pd-execution-management]] |
| **Execution Manifest** | Deployment-phase manifest bundled with an executable; specifies startup configuration, resource group assignments, and dependencies | [[exp-pd-manifest-design]], [[exp-swa-cross-cutting-concepts-pp240-249]], [[exp-swa-solution-strategy-pp36-43]], +2 more |
| **ExecutionClient** | API through which any process reports its execution state to Execution Management. | [[exp-swa-building-block-view-pp44-53]] |
| **EXP** | Explanatory document — non-normative design rationale | [[exp-pd-related-documentation]] |
| **EXP document** | Explanatory document — provides rationale, examples, and guidance beyond the normative specs. | [[exp-swa-related-documentation]] |
| **ExtendedBy** | Relationship indicating which Artifacts refine or contribute to a Deliverable. | [[tr-meth-methodology-library-pp83-92]] |
| **ExtendedDataRecord** | Statistical data associated with a DTC (e.g., occurrence count) | [[exp-pd-diagnostics]] |
| **Extends** | Relationship indicating an Artifact is a specialization of a Deliverable. | [[tr-meth-methodology-library-pp83-92]] |
| **ExtensionService** | Basic meta-information service for all contexts — provides key length constraints and availability info. | [[exp-swa-building-block-view-pp94-103]] |
| **External Interface** | An interface intended to be used by Adaptive Applications or to extend the platform — these ARE standardized. | [[exp-swa-architecture-constraints]] |
| **Failed Default Allocation** | Inability of ARA's default memory allocation to satisfy an allocation request (e.g. insufficient free memory). | [[exp-swa-cross-cutting-concepts-pp240-249]] |
| **FaultDetectionCounter (FDC)** | Counter used for event debouncing; ranges -128 (passed) to 127 (failed). | [[exp-swa-building-block-view-pp154-163]] |
| **FC Firewall** | Functional Cluster managing firewall rules and configuring the underlying firewall engine | [[exp-pd-firewall]] |
| **File Storage** | Storage type allowing creation and access of named files within a storage location; analogous to a filesystem directory | [[exp-pd-persistency]] |
| **FileAccessor** | Base interface for reading/writing files; specialized into ReadAccessor, WriteAccessor, ReadWriteAccessor. | [[exp-swa-building-block-view-pp74-83]] |
| **FileStorage** | Persistency's abstraction for a named collection of files private to one Process. | [[exp-swa-building-block-view-pp74-83]] |
| **FileTransferService** | Platform-extension port interface for UDS RequestFileTransfer (0x38) service handling (ReadFile, WriteFile, ResumeFile, ReadDir, DeleteFile). | [[exp-swa-building-block-view-pp164-173]] |
| **Fire Watchdog Reaction** | Use case triggered when Platform Health Management cannot handle a supervision failure via State Management; results in Machine restart via Watchdog. | [[exp-swa-use-case-view-pp198-207]] |
| **Firewall** | AP Functional Cluster responsible for filtering network traffic based on Manifest-configured rules. | [[exp-swa-building-block-view-pp114-123]] |
| **Firewall engine** | Low-level component (typically at TCP/IP stack or below) that performs actual packet inspection and filtering | [[exp-pd-firewall]] |
| **Firewall rule** | A pattern + action pair: if the network packet matches the pattern, the action (allow/block) is applied | [[exp-pd-firewall]] |
| **Firewall state** | An OEM-defined named state (e.g., DRIVING, PARKED, DIAGNOSTIC) associated with different firewall rule sets | [[exp-pd-firewall]] |
| **FirewallRule** | Meta-class defining control information for individual packets; configures rules per layer (DataLink, Network, Transport), protocol (DDS, DoIP, SOME/IP, SOME/IP-SD), payload pattern, and rate limiting (leaky-bucket). | [[exp-swa-cross-cutting-concepts-pp260-269]] |
| **FirewallStateSwitchInterface** | Interface allowing applications to switch the firewall state (e.g., driving/parking/diagnostic mode). | [[exp-swa-building-block-view-pp114-123]] |
| **FireWatchdogReaction()** | PHM call to the Watchdog Interface to trigger a machine restart. | [[exp-swa-runtime-view-pp234-236]], [[exp-swa-runtime-view]] |
| **Flashing Adapter** | AA exposing UCM Subordinate interface to V-UCM; handles OEM-specific sequences for flashing Classic ECUs via diagnostic (D-PDU API per ISO 22900) | [[exp-pd-update-config-management-2]], [[exp-swa-deployment-view]], [[exp-swa-use-case-view-pp208-213]] |
| **FO** | Foundation document applicable to both CP and AP | [[exp-pd-related-documentation]] |
| **FO document** | Foundation document — applies to both Classic and Adaptive Platforms (prefix AUTOSAR_FO). | [[exp-swa-related-documentation]] |
| **Freedom from interference** | Property ensuring that a misbehaving process cannot disrupt other processes; achieved through memory isolation and resource control | [[exp-pd-operating-system]] |
| **Freedom from Interference** | Safety concept requiring that one component's failure cannot propagate to corrupt another; relevant to the reliability quality attribute. | [[exp-swa-quality-requirements]] |
| **Freedom of Implementation** | The explicit design choice to allow different platform implementations to be non-interchangeable at the internal level, in exchange for greater design flexibility. | [[exp-swa-architecture-constraints]] |
| **Freshness Value (FV)** | Indicator included with each time value indicating how current the time is | [[exp-pd-time-synchronization]] |
| **Function Architecture** | A vehicle-level model of vehicle functions and their interfaces, independent of implementation platform. Consists of function networks representing functionalities needed to execute particular vehicle functions. | [[tr-meth-use-cases-pp15-24]] |
| **Function Group** | A named set of Processes whose states are managed together; defined in the Manifest. | [[exp-swa-building-block-view-pp44-53]], [[exp-swa-cross-cutting-concepts-pp240-249]], [[tr-meth-introduction]] |
| **Function Group Configuration** | Artifact (extends Execution Manifest AND Application Design Description) — configuration of Function Groups defining state-machines for cohesive Process sets. | [[tr-meth-methodology-library-pp123-132]], [[tr-meth-use-cases-pp65-74]] |
| **Function Group Description** | Defines a set of cohesive executable instances (application processes) likely having run-time interdependencies; contributes to System Topology Description. | [[tr-meth-use-cases-pp25-34]] |
| **Function Group State** | A named state within a Function Group; Execution Management transitions between states on request. | [[exp-swa-building-block-view-pp44-53]], [[exp-swa-cross-cutting-concepts-pp240-249]], [[exp-swa-use-case-view]] |
| **Functional Cluster** | The primary decomposition unit of the Adaptive Platform; each cluster encapsulates a coherent technical functionality. | [[exp-swa-introduction]], [[exp-swa-solution-strategy]] |
| **Functional Cluster (FC)** | A module of the Adaptive Platform providing a defined service or foundational capability | [[exp-pd-architecture-overview]] |
| **Functional Cluster Interface Description** | Deliverable (ARXML + SWS) defining the standardized functional cluster interfaces and C++ APIs. Input to Define SW Component Design. | [[tr-meth-methodology-library-pp93-102]], [[tr-meth-use-cases-pp35-44]] |
| **FunctionGroup** | A group of applications whose lifecycle state is changed together; controlled by State Management | [[exp-pd-execution-management]], [[exp-pd-manifest-design]], [[exp-pd-state-management]] |
| **FunctionGroupState** | A named state within a FunctionGroup; EM starts/stops processes based on these states | [[exp-pd-execution-management]], [[exp-pd-state-management]] |
| **FVM** | Freshness Value Manager — a platform extension interface used by Communication Management (and Time Synchronization) to obtain freshness values for SecOC. | [[exp-swa-building-block-view-pp64-73]] |
| **Gateway Machine** | A Machine running VUCM and often the OTA Client, acting as the in-vehicle update orchestrator. | [[exp-swa-deployment-view]] |
| **Generated Plugin Definition** | Plugin configuration variant where tooling generates a header file defining a class with a unique name derived from the Manifest shortName path; OEM implements the generated class. | [[exp-swa-solution-strategy-pp36-43]] |
| **Generic interface** | DiagnosticPortInterface variant where AA handles serialisation; API uses byte vectors | [[exp-pd-diagnostics]] |
| **GenericDataIdentifier** | Port interface for generic ReadDataByIdentifier and WriteDataByIdentifier request handling. | [[exp-swa-building-block-view-pp154-163]] |
| **GenericDiagnosticSovdContent** | Port interface for SOVD data read/write. | [[exp-swa-building-block-view-pp164-173]] |
| **GenericDiagnosticSovdOperation** | Port interface for SOVD operation execution (Start Execution). | [[exp-swa-building-block-view-pp164-173]] |
| **GenericRoutine** | Port interface for generic RoutineControl request handling (Start, Stop, RequestResults). | [[exp-swa-building-block-view-pp154-163]] |
| **GenericUDSService** | Port interface for handling arbitrary UDS messages generically. | [[exp-swa-building-block-view-pp154-163]] |
| **Get Storage Size** | Monitoring use case for determining the current storage space occupied by persistent data (FileStorage or KeyValueStorage). | [[exp-swa-use-case-view-pp188-197]] |
| **Get Value Of Time Base** | Use case for a Time Synchronization Slave application reading the current time base value. | [[exp-swa-use-case-view-pp188-197]] |
| **GetCreationTime()** | Operation on SynchronizedTimeBaseStatus to retrieve the time value. | [[exp-swa-runtime-view-pp224-233]] |
| **GetTimeWithStatus()** | Time Synchronization Slave operation returning a SynchronizedTimeBaseStatus with creation time and sync status. | [[exp-swa-runtime-view-pp224-233]] |
| **GetValue(key)** | Reads a value associated with a key from KeyValueStorage. | [[exp-swa-runtime-view-pp224-233]] |
| **Global Time Description** | Defines how Machines participate in vehicle-wide time synchronization of ECUs, enabling synchronization of global time functional clusters to the same time bases. | [[tr-meth-use-cases-pp25-34]] |
| **gPTP** | Generalized Precision Time Protocol (IEEE 802.1AS); the likely underlying protocol for Time Synchronization. | [[exp-swa-building-block-view-pp74-83]] |
| **gPTP / IEEE 802.1AS** | Generalized Precision Time Protocol — the network time protocol used; AUTOSAR provides an extension/profiling | [[exp-pd-time-synchronization]] |
| **handleReportedCheckpoint()** | Internal (aapInformative) PHM operation processing the checkpoint for the applicable supervision mode. | [[exp-swa-runtime-view-pp234-236]] |
| **handleSupervisionFailure()** | Internal (aapInformative) PHM operation that initiates the failure handling sequence. | [[exp-swa-runtime-view-pp234-236]] |
| **Hardware Security Module (HSM)** | Dedicated hardware providing secure key storage and cryptographic operations; may hold the Trust Anchor. | [[exp-swa-cross-cutting-concepts]] |
| **HashFunctionCtx** | Hash function interface (e.g., SHA-256). | [[exp-swa-building-block-view-pp94-103]] |
| **Heterogeneous computing** | Use of mixed computing resources (manycore CPUs, GPGPU, FPGA, dedicated accelerators) to achieve high performance-per-watt | [[exp-pd-technical-scope-approach]] |
| **High Level Architecture** | The top-level deliverable covering vehicle functions, features, and requirements on an abstract, platform-spanning level. Consists of Function Architecture, Abstract Platform Specification, Vehicle Software Architecture, and Vehicle Hardware Architecture. | [[tr-meth-use-cases-pp15-24]] |
| **HSM** | Hardware Security Module — hardware that implements crypto operations and shields managed keys | [[exp-pd-cryptography]], [[exp-pd-execution-management]], [[exp-swa-building-block-view-pp84-93]] |
| **HTTP/HTTPS** | Hypertext Transfer Protocol (Secured) (external standard); used for SOVD-based communication; Diagnostic Manager requires socket connections (port, IP address) for HTTP/HTTPS connection establishment. | [[exp-swa-cross-cutting-concepts-pp250-259]] |
| **IAM** | Identity and Access Management — AP access control framework | [[exp-pd-identity-access-management]], [[exp-pd-state-management]] |
| **Id** | Native interface representing a generic identifier; operations: Create, Get, Set. | [[exp-swa-building-block-view-pp134-143]] |
| **IDS Protocol** | Intrusion Detection System Protocol (native); propagates qualified security events in a machine- and communication-mechanism-independent way. Reference: [18] Specification of Intrusion Detection System Protocol. | [[exp-swa-cross-cutting-concepts-pp250-259]] |
| **IdsM** | Intrusion Detection System Manager — receives and processes security events from FC Firewall; may store them or forward to a SOC | [[exp-pd-firewall]] |
| **IEEE 1722** | AVB Transport Protocol (AVTP) — a data-link layer protocol for audio/video streaming over Ethernet | [[exp-pd-raw-data-stream]], [[exp-swa-building-block-view-pp64-73]] |
| **IEEE 1722 stream** | A unidirectional datagram communication channel identified by a stream ID; statically configured | [[exp-pd-raw-data-stream]] |
| **IEEE1722RawDataStreamConsumer** | Interface used by an Adaptive Application to receive IEEE1722 (data link layer) streams. | [[exp-swa-runtime-view-pp224-233]] |
| **IFC** | Inter-Functional-Cluster interface — describes what one FC exposes to other FCs (not part of ARA; introduced in AP R18-03) | [[exp-pd-architecture-overview]] |
| **In/out** | Relationship indicating a task reads and potentially modifies a work product (bidirectional). | [[tr-meth-methodology-library-pp83-92]] |
| **Incremental Deployment** | Deployment model where resources and communication paths are managed dynamically, enabling short iteration cycles and explorative development. | [[exp-swa-solution-strategy-pp36-43]] |
| **Indicator** | Port interface for warning indicator management (DiagnosticIndicatorInterface); e.g., MIL (Malfunction Indicator Lamp). | [[exp-swa-building-block-view-pp154-163]] |
| **Initial Machine Setup** | Activity to prepare a Machine to receive and install Adaptive Software Packages; requires at minimum UCM and its dependencies (diagnostic communication module) to be pre-installed. | [[tr-meth-use-cases-pp75-82]] |
| **Initialize Cipher / ProcessBlock()** | Cryptography operations for transparent encrypt/decrypt of persistent data. | [[exp-swa-runtime-view-pp224-233]] |
| **Instance Specifier** | A shortened, stringified representation of an instance reference; only the Instance Specifier is visible in target configuration data. | [[tr-meth-introduction]], [[tr-meth-use-cases-pp45-54]] |
| **InstanceSpecifier** | Handle used to address a specific storage location in the Persistency API | [[exp-pd-persistency]] |
| **Internal Interface** | An interface between Functional Clusters within the AUTOSAR Adaptive Platform stack that is NOT standardized; implementers are free to define these as they see fit. | [[exp-swa-architecture-constraints]] |
| **Intrusion Detection System Manager (IDSM)** | AP Functional Cluster for reporting, enriching, and propagating security events. | [[exp-swa-building-block-view-pp114-123]] |
| **InvokeStatusFlagNotifier()** | Internal (aapInformative) operation by which the Slave calls the registered application callback. | [[exp-swa-runtime-view-pp224-233]] |
| **IOInterface** | Interface for saving and loading security objects (keys, certificates); controls access permissions and metadata. | [[exp-swa-building-block-view-pp84-93]] |
| **IPC** | Inter-Process Communication — the OS-level mechanism used between processes; AAs may not use IPC directly, only via ARA | [[exp-pd-architecture-overview]], [[exp-swa-cross-cutting-concepts-pp250-259]] |
| **IPSec** | Cryptographic protection for IP datagrams in IPv4/IPv6; IKEv2 implicitly used for security association setup. | [[exp-swa-cross-cutting-concepts]] |
| **IPv4** | Network protocol for IP datagrams; ARP implicitly included for IPv4 address-to-MAC resolution; ICMPv4 for status/error messages. | [[exp-swa-cross-cutting-concepts]] |
| **IPv6** | Network protocol for IP datagrams; NDP (Neighbor Discovery Protocol) replaces ARP for IPv6; ICMPv6 for status/error messages. | [[exp-swa-cross-cutting-concepts]] |
| **ISO 23150** | Data communication standard between sensors and data fusion units for automated driving | [[exp-pd-sensor-interfaces]] |
| **ISO 26262** | Road Vehicles — Functional Safety; the automotive functional safety standard | [[exp-pd-safety]] |
| **ISP** | Interface Segregation Principle — clients should not be forced to depend on methods they don't use. | [[exp-swa-solution-strategy]] |
| **kActionHandled** | Return value from State Management indicating it will handle the supervision failure. | [[exp-swa-runtime-view-pp234-236]] |
| **Key update / revocation** | Well-defined, authorised operations for modifying keys despite possible application compromise | [[exp-pd-cryptography]] |
| **Key usage policy** | Constraints on how a key can be used (e.g., decrypt-only, sign-only); enforced by the Crypto Stack | [[exp-pd-cryptography]] |
| **Key-Value Storage** | Storage type holding multiple Key-Value pairs; keys are unique within a storage location | [[exp-pd-persistency]] |
| **KeyAgreementPrivateCtx** | Key agreement (DH or similar) private key context — produces a shared symmetric key or seed. | [[exp-swa-building-block-view-pp104-113]] |
| **KeyDecapsulatorPrivateCtx** | Asymmetric key decapsulation mechanism (KEM) private key context. | [[exp-swa-building-block-view-pp94-103]] |
| **KeyDerivationFunctionCtx** | Key derivation function context (e.g., HKDF, PBKDF2). | [[exp-swa-building-block-view-pp94-103]] |
| **KeyEncapsulatorPublicCtx** | Asymmetric key encapsulation mechanism (KEM) public key context. | [[exp-swa-building-block-view-pp94-103]] |
| **KeySlot** | Interface enabling access to a physical key slot. | [[exp-swa-building-block-view-pp104-113]] |
| **KeyStorageProvider** | Interface for managing key slots — transaction-based key slot management. | [[exp-swa-building-block-view-pp104-113]] |
| **KeyValueStorage** | Persistency abstraction for data structured as key-value pairs, private to one Process. | [[exp-swa-building-block-view-pp84-93]] |
| **kFireWatchdogReaction** | Return value from State Management indicating it cannot handle the failure; PHM must fire Watchdog. | [[exp-swa-runtime-view-pp234-236]] |
| **kSMCanNotHandleRecovery** | Error code returned by State Management when it cannot handle a supervision failure. | [[exp-swa-runtime-view]], [[exp-swa-use-case-view]] |
| **Language Binding** | Upper layer of CM; maps service interface definitions to type-safe C++ (or other language) identifiers | [[exp-pd-communication-management]] |
| **Library-based FC** | FC whose interface library is linked directly into the AA process; calls IPC internally | [[exp-pd-architecture-overview]] |
| **Log and Trace FC** | Adaptive Platform Service FC managing logging for all AAs and FCs | [[exp-pd-log-and-trace]] |
| **Logger** | Log and Trace interface representing a logger context (a named logging instance within a process). | [[exp-swa-building-block-view-pp54-63]] |
| **Logging framework** | Backend implementation of Log and Trace; may use other FCs (e.g., Time Synchronization) | [[exp-pd-log-and-trace]] |
| **Logical supervision** | PHM check that the actual control flow during execution matches the designed control flow | [[exp-pd-safety]] |
| **Logical Supervision** | Checks that the control flow during execution matches the designed control flow. | [[exp-swa-building-block-view-pp124-133]] |
| **LogicalSupervision** | Supervision mode checking the sequence of reported checkpoints. | [[exp-swa-runtime-view]] |
| **LogStream** | Interface for constructing a single log message by appending data using stream operators. | [[exp-swa-building-block-view-pp54-63]] |
| **LT protocol / DLT** | AUTOSAR's standardised Log and Trace protocol; ensures a common delivery and presentation format | [[exp-pd-log-and-trace]] |
| **M-out-of-N copies** | Redundancy scheme where at least M out of N copies must be consistent for data to be considered valid | [[exp-pd-persistency]] |
| **MAC (Message Authentication Code)** | Persistency feature ensuring authenticity of stored data | [[exp-pd-persistency]] |
| **Machine** | The hardware abstraction on which a single AP instance runs; may be physical, fully virtualised, para-virtualised, or containerised | [[exp-pd-architecture-overview]], [[exp-swa-cross-cutting-concepts-pp240-249]], [[exp-swa-deployment-view]], +1 more |
| **Machine (metaclass)** | AUTOSAR AP metamodel class representing an Adaptive AUTOSAR Software Stack. Only used by AUTOSAR Adaptive Platform. Key attributes: defaultApplicationTimeout, environmentVariable, machineDesign (ref to Machine Design), moduleInstantiation, processor, secureCommunicationDeployment, trustedPlatformExecutableLaunchBehavior. | [[tr-meth-methodology-library-pp133-139]] |
| **Machine Description** | Artifact (ARXML) — description of deployment content for Machine configuration, independent of service instances or applications. Extends Machine Manifest. | [[tr-meth-methodology-library-pp103-112]], [[tr-meth-use-cases-pp55-64]] |
| **Machine Design** | Deliverable (ARXML) — design-time proxy for a Machine, defining network connections and service discovery configuration. Extends both Machine Manifest and System Topology Description. | [[tr-meth-methodology-library-pp103-112]], [[tr-meth-use-cases-pp55-64]] |
| **Machine Function Group State** | Predefined Function Group States for the machine lifecycle: Startup, Running, Shutdown, etc. | [[exp-swa-use-case-view]] |
| **Machine Manifest** | The ARXML deployment artifact from which the FC Firewall reads its rule configuration | [[exp-pd-firewall]], [[exp-pd-manifest-design]], [[exp-swa-cross-cutting-concepts-pp240-249]], +2 more |
| **Machine State** | A special Function Group representing the overall machine lifecycle (Startup, Running, Shutdown). | [[exp-swa-building-block-view-pp44-53]] |
| **MACsec** | IEEE 802.1AE cryptographic protection for MAC frames; AUTOSAR defines creation and maintenance of secure channels. | [[exp-swa-cross-cutting-concepts]] |
| **Major Version** | ServiceInterface.majorVersion: an increase indicates a non-backward-compatible change; existing consumers may need adaptation. | [[exp-swa-cross-cutting-concepts-pp260-269]] |
| **Manage Watchdog** | Use case for Platform Health Management cyclically reporting aliveness to the hardware Watchdog. | [[exp-swa-use-case-view-pp198-207]] |
| **Manifest** | AUTOSAR model description (ARXML) uploaded to an AP product for configuration purposes | [[exp-pd-manifest-design]], [[exp-swa-cross-cutting-concepts-pp240-249]], [[tr-meth-introduction]] |
| **ManifestAccessor** | Internal interface used by UCM to read its configuration from Manifests. | [[exp-swa-building-block-view-pp134-143]], [[exp-swa-building-block-view-pp144-153]] |
| **mDNS** | Multicast DNS (external standard); name resolution without a central server; relevant for SOVD gateway discovery by backend connectivity. | [[exp-swa-cross-cutting-concepts-pp250-259]] |
| **MemoryResource** | Abstract interface for memory allocators (analogous to `std::pmr::memory_resource`). | [[exp-swa-building-block-view-pp54-63]] |
| **MessageAuthnCodeCtx** | Keyed MAC/HMAC context interface. | [[exp-swa-building-block-view-pp94-103]] |
| **MetaInfo** | Native interface providing meta-information (e.g., from transport protocol layer) to an application. | [[exp-swa-building-block-view-pp144-153]] |
| **Middleware** | The conceptual role of the Adaptive Platform — it sits between the OS/hardware and Adaptive Applications. | [[exp-swa-system-scope-and-context]] |
| **MIMD (Multiple Instruction Multiple Data)** | SHA use case for executing different algorithms on multiple data sets simultaneously (e.g., sensor fusion). | [[exp-swa-use-case-view-pp198-207]] |
| **Minor Version** | ServiceInterface.minorVersion: an increase indicates a backward-compatible change (e.g. new functionality added); existing consumers continue to work without changes. | [[exp-swa-cross-cutting-concepts-pp260-269]] |
| **ModeDeclaration** | Declaration of one Mode within a ModeDeclarationGroup (a Function Group State); has an optional numeric value for RTE code generation. | [[exp-swa-cross-cutting-concepts-pp260-269]] |
| **ModeDeclarationGroup** | Collection of ModeDeclarations (Function Group) with an identified initial mode. | [[exp-swa-cross-cutting-concepts-pp260-269]] |
| **Modelled message (non-verbose)** | Log message where static parts are stored in the ARXML model, not transmitted; only dynamic parts transmitted; lower resource cost | [[exp-pd-log-and-trace]] |
| **Monitor** | Port interface for reporting qualified/unqualified test results and controlling debouncing (DiagnosticMonitorInterface). | [[exp-swa-building-block-view-pp154-163]] |
| **MsgRecoveryPublicCtx** | Public key context for RSA-like symmetric recovery of a short message and signature verification. | [[exp-swa-building-block-view-pp104-113]] |
| **MultipleCondition** | Port interface allowing a single handler to manage multiple diagnostic conditions identified by handle. | [[exp-swa-building-block-view-pp164-173]] |
| **MultipleEvent** | Port interface allowing a single handler to manage multiple diagnostic events identified by handle. | [[exp-swa-building-block-view-pp164-173]] |
| **MultipleMonitor** | Port interface allowing a single handler to manage multiple diagnostic monitors with counter-based debouncing. | [[exp-swa-building-block-view-pp164-173]] |
| **Network Binding** | Lower layer of CM; serialises service data and maps it to a specific network protocol (SOME/IP, DDS, IPC, etc.) | [[exp-pd-communication-management]] |
| **Network Connector Description** | Part of Machine Design; describes the network addresses and communication connector configuration for a Machine. | [[tr-meth-use-cases-pp55-64]] |
| **Network Endpoint Description** | Defines network addresses (IPv4, IPv6, MAC multicast) for communication connectors of CP ECU-Instances and AP Machines taking part in a communication cluster. | [[tr-meth-use-cases-pp25-34]] |
| **Network Handle** | An identifier for a specific network (VLAN, physical channel) within the NM | [[exp-pd-network-management]] |
| **Network Management (NM)** | AP Service FC coordinating normal-operation/sleep mode transitions of network nodes | [[exp-pd-network-management]] |
| **Network Management Description** | Defines how Machines participate in vehicle-wide network wake-up and sleep behavior. | [[tr-meth-use-cases-pp25-34]] |
| **NetworkHandle** | An abstraction representing a logical network (PNC/VLAN/Physical Network); Network Management provides state information for it. | [[exp-swa-building-block-view-pp74-83]] |
| **NM message** | Periodic multicast message sent by a node to signal it wants the cluster to remain awake | [[exp-pd-network-management]] |
| **NM-cluster** | The set of nodes that exchange NM messages and jointly decide on sleep/wake state | [[exp-pd-network-management]] |
| **NoC** | Network-on-Chip — high-speed intra-chip interconnect enabling fast communication among many cores | [[exp-pd-technical-scope-approach]] |
| **Non-modelled message (verbose)** | Traditional log message: all arguments are serialised and transmitted in full; higher resource cost | [[exp-pd-log-and-trace]] |
| **Non-platform service** | A service that is not part of the AP platform itself but is standardised by AUTOSAR and exposed via ara::com | [[exp-pd-sensor-interfaces]] |
| **OAuth 2.0** | Open Authorization (external standard); IETF standard for authorizing access to web resources; relevant for SOVD resource access authorization. | [[exp-swa-cross-cutting-concepts-pp250-259]] |
| **Object-level interface** | ISO 23150 interface applicable across sensor types; provides perceived objects (moving, road, static) | [[exp-pd-sensor-interfaces]] |
| **OCSP** | Online Certificate Status Protocol — real-time certificate status check; CMP prepares requests and parses responses | [[exp-pd-cryptography]] |
| **Offer()** | Call from State Management to Platform Health Management to register for RecoveryHandler notifications. | [[exp-swa-runtime-view]] |
| **Offer/StopOffer** | A design pattern that decouples object construction from the ability to receive asynchronous callbacks; guards against race conditions during initialization. | [[exp-swa-solution-strategy-pp36-43]] |
| **OpenFileReadOnly()** | Returns a ReadAccessor for reading from a file. | [[exp-swa-runtime-view-pp224-233]] |
| **OpenFileStorage()** | Persistency operation returning a FileStorage object; precondition for all file-based operations. | [[exp-swa-runtime-view-pp224-233]] |
| **OpenFileWriteOnly()** | Returns a WriteAccessor for writing to a file. | [[exp-swa-runtime-view-pp224-233]] |
| **OpenKeyValueStorage()** | Persistency operation returning a KeyValueStorage object. | [[exp-swa-runtime-view-pp224-233]] |
| **Operating System** | The underlying OS (POSIX-based) that controls processes, threads, IPC, network interfaces, and storage. | [[exp-swa-system-scope-and-context]] |
| **Operating System Interface** | The Functional Cluster wrapping the POSIX PSE51 profile for use by Adaptive Applications. | [[exp-swa-building-block-view-pp54-63]] |
| **OperationCycle** | Port interface for operation cycle management (DiagnosticOperationCycleInterface); controls DTC operation-cycle lifecycle. | [[exp-swa-building-block-view-pp154-163]] |
| **OSI** | OS Interface — the standardised API subset that AP defines for Adaptive Applications to use | [[exp-pd-operating-system]] |
| **OTA** | Over-The-Air software update — a key capability enabled by AP's flexible deployment model | [[exp-pd-technical-scope-approach]] |
| **OTA (Over-The-Air) Update** | Mechanism to update vehicle software remotely during vehicle lifetime; a key requirement driver for the Adaptive Platform. | [[exp-swa-overview-and-goals]] |
| **OTA Client** | AA that communicates with the OEM backend; triggers V-UCM campaigns | [[exp-pd-update-config-management-2]], [[exp-swa-deployment-view]], [[exp-swa-use-case-view-pp208-213]] |
| **P-Port** | Provided Port — a software component port that provides a service interface. | [[tr-meth-use-cases-pp35-44]] |
| **PackageManagement** | Access-controlled ara::com service interface provided by UCM for Software Package lifecycle management. | [[exp-swa-building-block-view-pp134-143]] |
| **packetBlocked()** | OS-level (aapInformative) notification to Firewall that a packet was blocked by a rule. | [[exp-swa-runtime-view-pp224-233]] |
| **Partial Network** | A subset of ECUs/nodes on the vehicle network that can be independently managed (activated/deactivated) | [[exp-pd-state-management]] |
| **Partial Network (PN)** | A subset of the NM cluster that can independently wake/sleep; NM messages may carry PN request bits | [[exp-pd-network-management]] |
| **Participating Actor** | An actor that takes part in but does not initiate the use case. | [[exp-swa-use-case-view]] |
| **PDP** | Policy Decision Point — the logical entity that makes access control decisions; determines if an application is allowed to perform a requested action | [[exp-pd-identity-access-management]] |
| **PEP** | Policy Enforcement Point — the logical entity that enforces access control decisions; communicates with PDP and grants or denies access to the resource | [[exp-pd-identity-access-management]] |
| **Perform E2E-Protected Service-Oriented Communication** | Extends service-oriented communication with E2E protection (serialization, CRC/counter checks). | [[exp-swa-use-case-view-pp188-197]] |
| **Perform Rollback** | UCM use case for reverting Software Package processing and cleaning up related data. | [[exp-swa-use-case-view-pp198-207]] |
| **Perform Service-Oriented Communication** | Use case for sending data (method invocation, event, or field value) over a communication channel. | [[exp-swa-use-case-view-pp188-197]] |
| **Persistency** | AP Foundation FC providing standardised non-volatile storage APIs | [[exp-pd-persistency]], [[exp-swa-building-block-view-pp74-83]] |
| **PersistencyDeploymentElementToCryptoKeySlotMapping** | Mapping from a PersistencyDeploymentElement to a CryptoKeySlot; configures cryptographic algorithm, key slot, key usage role (encryption/verification), and verification hash. | [[exp-swa-cross-cutting-concepts-pp260-269]] |
| **PersistencyDeploymentToCryptoKeySlotMapping** | Mapping from a PersistencyDeployment (storage-level) to a CryptoKeySlot; same attributes as element-level mapping. | [[exp-swa-cross-cutting-concepts-pp260-269]] |
| **PersistencyInterface** | Application design artefact describing how an application accesses persistent storage | [[exp-pd-persistency]] |
| **PersistencyRedundancyHandling** | Abstract base class for redundancy configuration (checksum or M-out-of-N); has a scope attribute controlling where redundancy applies. Subclasses: PersistencyRedundancyChecksum, PersistencyRedundancyMOutOfN. | [[exp-swa-cross-cutting-concepts-pp260-269]] |
| **PHM** | Platform Health Management — supervises SM; SM receives recovery notifications from PHM | [[exp-pd-state-management]] |
| **PhmSupervision** | PHM entity referring to Supervision Checkpoints; defines rules (logical sequence, deadlines) for process supervision. | [[exp-swa-cross-cutting-concepts-pp240-249]] |
| **Physical Channel** | The transmission medium between communicating ECUs (physical connection for CAN/FlexRay/LIN, logical VLAN connection for Ethernet). | [[tr-meth-use-cases-pp25-34]] |
| **Planned dynamics** | Deliberate restriction of dynamic behaviour at integration time to bound risk and enable safety qualification | [[exp-pd-technical-scope-approach]] |
| **Platform Core Package** | Exactly one per Machine; contains all required core components (OS, device drivers, Execution Management, State Management, UCM at minimum). Cannot be removed. | [[exp-swa-deployment-view]] |
| **Platform Extension Interface** | A standardized extension point allowing OEMs to provide custom implementations for specific platform behaviors. | [[exp-swa-solution-strategy]] |
| **Platform Health Management (PHM)** | AP Foundation FC supervising execution of software; triggers watchdog and notifies SM on failure | [[exp-pd-safety]], [[exp-swa-building-block-view-pp124-133]] |
| **Platform Module Configuration** | Artifact — machine-specific configuration settings for platform modules (OS, Log and Trace, DoIP, NM module). Extends Application Design Description, Machine Manifest, and Software Cluster Description. | [[tr-meth-methodology-library-pp123-132]], [[tr-meth-use-cases-pp55-64]], [[tr-meth-use-cases-pp75-82]] |
| **Platform Package** | Optional packages containing additional Functional Clusters (e.g., Diagnostic Management, Cryptography). May be installed and removed as needed. | [[exp-swa-deployment-view]] |
| **Plugin** | Dynamic platform extension — registered with meta-information for runtime selection; supports any number of implementations. | [[exp-swa-solution-strategy]] |
| **Plugin (Reference to Class)** | Plugin configuration variant where the Manifest specifies the fully qualified C++ class name of the implementation. | [[exp-swa-solution-strategy-pp36-43]] |
| **Pollack's Rule** | Empirical rule that processor performance scales with the square root of complexity at fixed frequency, motivating parallel multi-core designs | [[exp-pd-technical-scope-approach]] |
| **PolymorphicAllocator** | Allocator whose behavior depends on the MemoryResource it is constructed with. | [[exp-swa-building-block-view-pp54-63]] |
| **PortInterface (abstract metaclass)** | Abstract base class for interfaces provided or required by ports of software components. Subclasses include ServiceInterface, ClientServerInterface, DiagnosticPortInterface, ModeSwitchInterface, TriggerInterface, and many others. Key attribute: namespace (SymbolProps, AP-only) for code artifact namespace generation. | [[tr-meth-methodology-library-pp133-139]] |
| **PortPrototype** | Abstract base class for all AUTOSAR Software Component ports; aggregated by SwComponentType. | [[exp-swa-cross-cutting-concepts-pp260-269]] |
| **POSIX PSE51** | The POSIX profile for multi-threaded real-time embedded applications; the OS API visible to Adaptive Applications. | [[exp-swa-building-block-view-pp54-63]] |
| **PPortPrototype (PPort)** | Provided Port: a port of a Software Component that provides a Service Instance typed by a ServiceInterface. | [[exp-swa-cross-cutting-concepts-pp260-269]] |
| **PrepareRollback** | SM method called by UCM during rollback for each affected FunctionGroup/SWCL | [[exp-pd-update-config-management-2]] |
| **PrepareUpdate** | SM method called by UCM for each affected FunctionGroup before activation | [[exp-pd-update-config-management-2]] |
| **Privilege escalation** | An attack where a process gains more permissions than it is entitled to; IAM provides protection against this | [[exp-pd-identity-access-management]] |
| **Privilege separation** | Ensuring that each application runs with only the permissions it needs, limiting the impact of a compromise | [[exp-pd-identity-access-management]] |
| **Process** | An OS-level process instantiated from an Executable; the unit EM manages | [[exp-pd-execution-management]], [[exp-swa-cross-cutting-concepts-pp240-249]], [[tr-meth-introduction]] |
| **Process (metaclass)** | AUTOSAR AP metamodel class providing information required to execute the referenced Executable. Key attributes: design (ref to ProcessDesign), executable (ref list), functionClusterAffiliation, numberOfRestartAttempts, preMapping, processStateMachinePrototype, stateDependent StartupConfig. | [[tr-meth-methodology-library-pp133-139]] |
| **Process Configuration** | Artifact (extends Execution Manifest) — top-level element of the Execution Manifest; references an Executable. Unit of deployment on the AUTOSAR Adaptive Platform; refers to a POSIX process. Includes Process-to-Machine-Mapping. | [[tr-meth-methodology-library-pp123-132]], [[tr-meth-methodology-library-pp123-132]], [[tr-meth-use-cases-pp65-74]] |
| **Process Design Description** | Deliverable (ARXML) — design-time proxy for a Process; extends Application Design Description. Input to Define Execution Manifest, Define Interaction with Applications/Functional Clusters, and Associate content elements. | [[tr-meth-methodology-library-pp93-102]], [[tr-meth-use-cases-pp35-44]] |
| **Process SW Package** | UCM use case for modifying (install/update/remove) an individual Software Package. | [[exp-swa-use-case-view-pp198-207]] |
| **ProcessSwPackage** | UCM service method used to install, update, or uninstall a Software Package | [[exp-pd-update-config-management]] |
| **Produces** | Relationship indicating a task creates a work product (1:1 multiplicity). | [[tr-meth-methodology-library-pp83-92]] |
| **Profile** | A service configuration grouping (optionals, data representation); services with different versioning but the same profile are backward-compatible | [[exp-pd-sensor-interfaces]] |
| **Project Objective (PO)** | Formally tracked goal within AUTOSAR standardization that elements of the standard must be traceable to. | [[exp-swa-overview-and-goals]] |
| **PropertyList** | Native interface representing a list of named properties. | [[exp-swa-building-block-view-pp134-143]] |
| **Protocol — adapted** | AP includes features of a 3rd-party protocol (suite) and may modify or extend them; extension is part of an AUTOSAR specification. | [[exp-swa-cross-cutting-concepts]] |
| **Protocol — external standard** | Protocol mentioned in AUTOSAR non-normative documents only; not binding from AUTOSAR perspective. | [[exp-swa-cross-cutting-concepts]] |
| **Protocol — native** | Protocol specified especially for AUTOSAR usage; a protocol specification is available. | [[exp-swa-cross-cutting-concepts]] |
| **Protocol — supported** | AP includes features of a 3rd-party protocol in native form; protocol is referred to in AUTOSAR requirements and manifest. | [[exp-swa-cross-cutting-concepts]] |
| **Provide Measurement Data** | Use case for a master application providing detailed timing measurement data. | [[exp-swa-use-case-view-pp188-197]] |
| **Provide SW Package Update Information** | UCM use case for querying information about software update state (campaigns, history, cluster info, available packages). | [[exp-swa-use-case-view-pp198-207]] |
| **Provide Vehicle Update Information** | Use case for querying vehicle update information (campaign status, history, Software Cluster info, available packages). | [[exp-swa-use-case-view-pp208-213]] |
| **Provided VISSServiceInstance** | ARXML model element produced by the VSS Importer for each VSS node instance | [[exp-pd-automotive-api-gateway]] |
| **Provisioning key** | A trusted key used to introduce new keys into the system in a trusted fashion | [[exp-pd-cryptography]] |
| **Proxy** | Generated C++ class used by service consumers (requesters) to invoke service methods, subscribe to events, and access fields | [[exp-pd-communication-management]], [[exp-swa-building-block-view-pp64-73]] |
| **PRS** | Protocol Specification | [[exp-pd-related-documentation]] |
| **PRS document** | Protocol Specification — defines wire-level protocol formats. | [[exp-swa-related-documentation]] |
| **PSE51** | Single-process POSIX profile (IEEE 1003.13) — the OS API subset mandatory for AA | [[exp-pd-architecture-overview]], [[exp-pd-operating-system]], [[exp-pd-technical-scope-approach]] |
| **PublishSafetyState** | V-UCM method called by Vehicle State Manager when computed vehicle state changes | [[exp-pd-update-config-management-2]] |
| **QualifiedEventsReceiver** | Callback interface for applications to receive qualified security event notifications from IDSM. | [[exp-swa-building-block-view-pp114-123]] |
| **Quality Attribute Tree** | A hierarchical decomposition of quality concerns into specific, assessable attributes, one tree per stakeholder category. | [[exp-swa-quality-requirements]] |
| **Quality Scenario** | A concrete, measurable description of how a system reacts to a stimulus in a given situation; used to operationalize quality attributes. | [[exp-swa-quality-requirements]] |
| **Queue** | SHWA interface for parallel processing on a selected Device. | [[exp-swa-building-block-view-pp124-133]] |
| **R-Port** | Required Port — a software component port that requires a service interface. | [[tr-meth-use-cases-pp35-44]] |
| **raiseSecurityEvent()** | Internal (aapInformative) Firewall operation triggering an IDS security event. | [[exp-swa-runtime-view-pp224-233]] |
| **RandomGeneratorCtx** | Random number generator context. | [[exp-swa-building-block-view-pp94-103]] |
| **Range** | Native interface defining 1D/2D/3D size of a Buffer; operations: Create, GetDimension0/1/2. | [[exp-swa-building-block-view-pp134-143]] |
| **Raw Data Stream** | AP Functional Cluster for raw binary (non-service-oriented) data communication over IP (TCP) or IEEE 1722 (data link layer). | [[exp-swa-building-block-view-pp64-73]] |
| **Raw Data Stream (RDS)** | AP FC providing byte-stream and datagram APIs for raw binary data communication | [[exp-pd-raw-data-stream]] |
| **RawDataStreamServer** | Interface used by a server-side Adaptive Application to accept IP stream connections and transmit data. | [[exp-swa-runtime-view-pp224-233]] |
| **RDS channel** | A configured communication channel (TCP/UDP endpoint or IEEE 1722 stream) over which RDS transfers raw data | [[exp-pd-raw-data-stream]] |
| **Read Persistent Data from File** | Persistency use case for reading data from a FileStorage. | [[exp-swa-use-case-view-pp188-197]] |
| **Read Persistent Data with Unique ID** | Persistency use case for reading data associated with a key from a KeyValueStorage. | [[exp-swa-use-case-view-pp188-197]] |
| **Receive Notification** | Use case for a slave application receiving notifications on synchronization status changes, leap jumps, or user data changes. | [[exp-swa-use-case-view-pp188-197]] |
| **Receive Raw Data Stream** | Use case for receiving raw data via IEEE1722 or IP-based protocol. | [[exp-swa-use-case-view-pp188-197]] |
| **Recover from Critical Supervision Failure** | Use case for critical failures in Execution Management or State Management processes; always triggers Watchdog reset. | [[exp-swa-use-case-view-pp198-207]] |
| **Recover from Supervision Failure** | Use case describing recovery from a supervision failure detected by Platform Health Management. | [[exp-swa-use-case-view]] |
| **RecoveryAction** | Interface through which PHM triggers recovery in State Management upon supervision failure. | [[exp-swa-building-block-view-pp124-133]] |
| **RecoveryHandler / RecoveryAction** | PHM API for notifying State Management of detected supervision failures | [[exp-pd-safety]] |
| **RecoveryHandler()** | Callback from PHM into State Management; returns kActionHandled, kFireWatchdogReaction, or times out. | [[exp-swa-runtime-view-pp234-236]], [[exp-swa-runtime-view]] |
| **RegisterStatusChangeNotifier()** | Time Synchronization Slave operation to register an application notifier for status changes. | [[exp-swa-runtime-view-pp224-233]] |
| **Registry** | Internal non-standardised platform component providing ManifestAccessor to all Functional Clusters. Not intended for direct use by Adaptive Applications. | [[exp-swa-building-block-view-pp144-153]] |
| **Remote Persistency** | AP Functional Cluster that integrates KeyValueStorages with ara::com service interfaces, making persistent data remotely accessible. | [[exp-swa-building-block-view-pp84-93]] |
| **Report Checkpoint** | Use case for Adaptive Applications and Functional Clusters reporting a checkpoint to Platform Health Management for Alive/Deadline/Logical supervision. | [[exp-swa-use-case-view-pp198-207]] |
| **Report Security Event** | Use case for the Firewall reporting a blocked-packet event to Intrusion Detection System Manager. | [[exp-swa-use-case-view-pp198-207]] |
| **Report Supervision Failure** | Use case triggered by a supervision failure detected by PHM; notifies State Management via RecoveryHandler(). | [[exp-swa-use-case-view-pp198-207]] |
| **ReportCheckpoint** | PHM API called by applications and FCs to report supervision checkpoints | [[exp-pd-safety]] |
| **ReportCheckpoint()** | Application or Functional Cluster call to PHM to report a supervision checkpoint. | [[exp-swa-runtime-view-pp234-236]] |
| **ReportEvent()** | IDS Manager operation called by Firewall to report a Security Event. | [[exp-swa-runtime-view-pp224-233]], [[exp-swa-runtime-view-pp234-236]] |
| **ReportExecutionState(kRunning)** | Call from Adaptive Application / Functional Cluster daemon to Execution Management indicating process is ready. | [[exp-swa-runtime-view]] |
| **ReportingModeProvider** | Interface to configure the reporting mode for each event type at the IDSM. | [[exp-swa-building-block-view-pp114-123]] |
| **Resource** | The entity being accessed (Service Interface, FC, modelled resource) | [[exp-pd-identity-access-management]] |
| **ResourceGroup** | Named OS resource quota (CPU time, memory) to which processes are assigned | [[exp-pd-execution-management]], [[exp-pd-manifest-design]], [[exp-pd-operating-system]] |
| **RestrictedUseObject** | Interface for objects supporting usage restriction (key usage flags). | [[exp-swa-building-block-view-pp104-113]] |
| **Result** | The standard AP error-handling type — wraps either a value or an error (similar to `std::expected`). | [[exp-swa-building-block-view-pp54-63]] |
| **Routine** | Generated port interface for RoutineControl requests (per DiagnosticRoutineInterface). | [[exp-swa-building-block-view-pp154-163]] |
| **RPortPrototype (RPort)** | Required Port: a port of a Software Component that requires (consumes) a Service Instance typed by a ServiceInterface; uses Service Discovery or static configuration to find a matching PPort. | [[exp-swa-cross-cutting-concepts-pp260-269]] |
| **RS** | Requirements Specification | [[exp-pd-related-documentation]] |
| **RS document** | Requirements Specification — defines what a Functional Cluster must do. | [[exp-swa-related-documentation]] |
| **S2RHub** | State Management interface for requesting Suspend-to-RAM entry/exit from all registered S2RSatellites. | [[exp-swa-building-block-view-pp44-53]] |
| **S2RSatellite** | Interface implemented by Adaptive Applications to receive Suspend-to-RAM notifications. | [[exp-swa-building-block-view-pp44-53]] |
| **S2S** | Signal-to-Service (native); enables service-oriented communication between AP and CP instances by carrying signal-based payloads in SOME/IP messages. Reference: [8] COM Management, Signal-Based Network binding. | [[exp-swa-cross-cutting-concepts-pp250-259]] |
| **S2S / Signal-Based** | Signal-to-Service and Signal PDU bindings bridging signal-based and service-oriented communication | [[exp-pd-communication-management]] |
| **Safe Hardware Acceleration (SHA)** | Functional Cluster enabling hardware-accelerated computation on CPU, GPU, or custom accelerators with safety guarantees. | [[exp-swa-building-block-view-pp134-143]] |
| **Safe Hardware Acceleration (SHWA)** | AP FC providing safe API for interacting with hardware accelerators | [[exp-pd-safety]], [[exp-swa-building-block-view-pp124-133]] |
| **Safe storage** | Persistency feature that reports data integrity problems to the application even when recovery using redundant data was possible | [[exp-pd-persistency]] |
| **Safe Time** | Authenticated time synchronisation — a safety feature ensuring the time value can be trusted | [[exp-pd-time-synchronization]] |
| **SafetyConditions** | Field in Vehicle Package specifying safety requirements that must be met for update to proceed | [[exp-pd-update-config-management-2]] |
| **SCHED_DEADLINE** | Linux-specific deadline scheduling policy (allowed but non-portable) | [[exp-pd-operating-system]] |
| **SCHED_FIFO** | POSIX first-in, first-out real-time scheduling policy | [[exp-pd-operating-system]] |
| **SCHED_RR** | POSIX round-robin real-time scheduling policy | [[exp-pd-operating-system]] |
| **SecOC** | Secure Onboard Communication — for authenticated CM messages | [[exp-pd-communication-management]], [[exp-swa-building-block-view-pp64-73]], [[exp-swa-cross-cutting-concepts-pp250-259]] |
| **SecretSeed** | Secret seed object containing a raw bit sequence; supports jump/step operations for counter-based algorithms. | [[exp-swa-building-block-view-pp104-113]] |
| **Security event** | An event raised by FC Firewall to IdsM when a packet is blocked; used for intrusion detection reporting | [[exp-pd-firewall]] |
| **SecurityAccess** | Port interface for UDS SecurityAccess (0x27) service handling; methods: GetSeed, CompareKey. | [[exp-swa-building-block-view-pp154-163]] |
| **semver** | Semantic versioning (https://semver.org) with mandatory build number — used for SWCL versioning | [[exp-pd-update-config-management]] |
| **Send Raw Data Stream** | Use case for transmitting raw data via IEEE1722 (data link layer) or IP-based protocol (network layer). | [[exp-swa-use-case-view-pp188-197]] |
| **Sensor Interfaces** | AP Vehicle Service FC providing standardised ISO 23150-compliant service interfaces for ADAS sensors | [[exp-pd-sensor-interfaces]] |
| **Sensor-specific interface** | Interface providing raw detection data specific to a sensor type (camera detections, lidar detections, etc.) | [[exp-pd-sensor-interfaces]] |
| **SEooC** | Safety Element out of Context — a safety element designed without knowledge of the specific application context; must be integrated safely | [[exp-pd-safety]] |
| **Serializable** | Interface for objects that can serialize themselves publicly (e.g., public keys, certificates). | [[exp-swa-building-block-view-pp84-93]] |
| **Service** | A combination of Events, Methods, and Fields offered by one application to others | [[exp-pd-communication-management]] |
| **Service capability vector** | A vector indicating which optional elements are provided by a service provider; fixed at design time | [[exp-pd-sensor-interfaces]] |
| **Service Deployment Description** | Artifact (ARXML, extends Service Instance Description) — deployment configuration for a service interface with respect to a transport layer (e.g., SOME/IP: service interface ID, message IDs, event groups). | [[tr-meth-methodology-library-pp113-122]], [[tr-meth-use-cases-pp55-64]] |
| **Service Discovery** | The process by which a consuming application finds and connects to a service instance at startup or runtime | [[exp-pd-communication-management]] |
| **Service Discovery Description** | Part of Machine Design; configures service discovery message exchange (multicast IP addresses, UDP ports). | [[tr-meth-use-cases-pp55-64]] |
| **Service Instance** | A concrete deployment of a ServiceInterface; a PPort defines a provided Service Instance; an RPort searches for a provided Service Instance. | [[exp-swa-cross-cutting-concepts-pp260-269]] |
| **Service Instance Description** | Deliverable (ARXML) — definition and configuration of required and provided service instances per transport layer. Extended by Service Deployment Description. | [[tr-meth-methodology-library-pp113-122]], [[tr-meth-use-cases-pp55-64]] |
| **Service Instance Manifest** | Bundled with executable code; specifies how service-oriented communication is configured for a specific transport (e.g., SOME/IP), including E2E and security protection | [[exp-pd-manifest-design]], [[exp-swa-cross-cutting-concepts-pp240-249]], [[tr-meth-methodology-library-pp123-132]], +1 more |
| **Service Instance Mapping** | Artifact (ARXML, extends SW Cluster Design Description) — binding of service instances to ports in Executable instance context. Ensures unambiguous relationship between local service instances and network-level service instances. | [[tr-meth-methodology-library-pp113-122]], [[tr-meth-use-cases-pp55-64]] |
| **Service Interface Description** | Deliverable (ARXML) — definition of adaptive service interfaces with events, methods, and fields. Basis for header file generation. Namespace for header file generation can be defined. Extended by Service Interface Mapping. | [[tr-meth-methodology-library-pp113-122]], [[tr-meth-use-cases-pp35-44]] |
| **Service Interface Mapping** | Artifact (ARXML, extends Service Interface Description) — maps fine-grained service interfaces to coarse-grained service interfaces. In case of element mapping, maps individual interface elements. | [[tr-meth-methodology-library-pp113-122]], [[tr-meth-use-cases-pp35-44]] |
| **Service Registry** | Brokering instance within CM; providers register services, consumers query it (Service Discovery) | [[exp-pd-communication-management]] |
| **Service Topology Description** | Specification of service interfaces, technology-specific service instances, and their allocation to Machines or ECU-Instances. | [[tr-meth-use-cases-pp15-24]], [[tr-meth-use-cases-pp25-34]] |
| **Service versioning** | Mechanism covering different sensor configurations (optional elements, data representation); backward-compatible within the same profile | [[exp-pd-sensor-interfaces]] |
| **Service-based FC** | FC implemented as a separate process reached via Communication Management; transparent for local or remote access | [[exp-pd-architecture-overview]] |
| **ServiceInterface** | Meta-class defining the contract between service provider and consumer; specifies methods, events, fields, and triggers; typed by majorVersion and minorVersion. | [[exp-swa-cross-cutting-concepts-pp260-269]] |
| **ServiceValidation** | Port interface for service validation request handling; methods: Validate, Confirmation. | [[exp-swa-building-block-view-pp154-163]] |
| **Set Value Of Time Base** | Use case for a Time Synchronization Master application setting a time base value. | [[exp-swa-use-case-view-pp188-197]] |
| **SetState(FunctionGroupState)** | Call from State Management to Execution Management to request a Function Group State transition. | [[exp-swa-runtime-view]] |
| **SetTime()** | Time Synchronization Master operation for setting the current time base value. | [[exp-swa-runtime-view-pp224-233]] |
| **SetValue()** | Writes a value associated with a key in memory (not yet persisted). | [[exp-swa-runtime-view-pp224-233]] |
| **Severity level** | A label (e.g., DEBUG, INFO, WARN, ERROR, FATAL) attached to each log message; used for filtering | [[exp-pd-log-and-trace]] |
| **SharedHandle** | Handle returned by OpenKeyValueStorage / OpenFileStorage; can be shared across threads of the same process | [[exp-pd-persistency]] |
| **Shutdown Adaptive Platform** | Use case describing orderly shutdown of the Adaptive Platform. | [[exp-swa-use-case-view]] |
| **SigEncodePrivateCtx** | Private key context for RSA-like signature calculation and short message encoding. | [[exp-swa-building-block-view-pp104-113]] |
| **Signal to Service Translation Description** | Documents the mapping of CP signal-based communication (Sender/Receiver, Client/Server, Trigger) to AP service-oriented communication (SOME/IP) at the port interface and data instance level. | [[tr-meth-use-cases-pp25-34]] |
| **SignatureService** | Extension meta-information service for signature contexts — provides hash algorithm ID and size requirements. | [[exp-swa-building-block-view-pp104-113]] |
| **SignerPrivateCtx** | Signature private key context — signs a hash or message value. | [[exp-swa-building-block-view-pp104-113]] |
| **SIGTERM** | OS signal used by Execution Management to terminate processes during state transitions. | [[exp-swa-runtime-view]] |
| **SIMD (Single Instruction Multiple Data)** | SHA use case for executing the same algorithm over multiple data sets simultaneously (e.g., LiDAR outlier filtering). | [[exp-swa-use-case-view-pp198-207]] |
| **Sink** | An output destination for log messages: network bus (DLT), file, serial console, or hardware/software tracer | [[exp-pd-log-and-trace]] |
| **Skeleton** | Generated abstract C++ base class used by service providers to implement service methods, fire events, and publish fields | [[exp-pd-communication-management]], [[exp-swa-building-block-view-pp64-73]] |
| **Skeleton Approach (Variant 1)** | Offer/StopOffer using inheritance from an abstract base class with pure virtual callback functions. | [[exp-swa-solution-strategy-pp36-43]] |
| **SMControlApplication** | Project-specific Adaptive Application that provides input to the StateMachine; contains the project-specific decision logic | [[exp-pd-state-management]], [[exp-swa-building-block-view-pp44-53]], [[exp-swa-overview-and-goals]], +1 more |
| **SnapshotRecord** | Environmental data captured at the time a DTC becomes active | [[exp-pd-diagnostics]] |
| **SOA** | Service-Oriented Architecture — applications communicate by offering or consuming services, transparently across local and remote boundaries | [[exp-pd-technical-scope-approach]], [[exp-swa-solution-strategy]] |
| **Software Cluster** | Configuration grouping entity: refers to a set of Executables, Processes, and Function Groups for a given purpose; packaged into one Software Package; has version and optional dependency constraints on other Software Clusters; not a runtime entity. | [[exp-swa-cross-cutting-concepts-pp240-249]], [[exp-swa-deployment-view]], [[tr-meth-use-cases-pp15-24]] |
| **Software Cluster Description** | Deliverable — the description for a Software Cluster made up of manifests and executables. Contains Executable(s), Execution Manifest(s), Service Instance Manifest(s), Machine Manifest(s), and Diagnostic Mapping(s). From UCM perspective: the bundle uploaded together for installation. Extended by: Diagnostic Mappings for Adaptive SW, Execution Manifest, Platform Module Configuration, Service Instance Manifest. | [[tr-meth-methodology-library-pp123-132]], [[tr-meth-use-cases-pp65-74]] |
| **Software Package** | The input unit for UCM; contains executables/data for one SWCL plus a Software Package Manifest | [[exp-pd-update-config-management]], [[exp-swa-building-block-view-pp134-143]], [[exp-swa-cross-cutting-concepts-pp240-249]], +1 more |
| **Software Package Manifest** | Metadata file describing a Software Package: name, version, dependencies, sizes, authentication tag | [[exp-pd-update-config-management]] |
| **SoftwareCluster** | Uploadable software package defining all software and configuration for a given purpose; includes artifact locators, checksums, process references, function group reservations, version, vendorId, license, and type approval. | [[exp-swa-cross-cutting-concepts-pp260-269]], [[tr-meth-use-cases-pp75-82]] |
| **SoftwareCluster (metaclass)** | AUTOSAR AP metamodel class representing an uploadable software package. Attributes: artifactChecksum, artifactLocator, claimedFunctionGroup, containedARElement, containedPackageElement, containedProcess, design (ref to SoftwareClusterDesign), diagnosticDeploymentProps, license, moduleInstantiation, releaseNotes, typeApproval, vendorId, vendorSignature (CryptoService Certificate), version. | [[tr-meth-methodology-library-pp133-139]] |
| **SoftwareCluster (SWCL)** | Atomically updateable/deployable unit of software; each can have its own DiagnosticAddress and Diagnostic Server instance | [[exp-pd-diagnostics]], [[exp-pd-update-config-management]] |
| **SoftwareCluster.category** | Enumeration with values APPLICATION_LAYER, PLATFORM, and PLATFORM_CORE that determines packaging rules. | [[exp-swa-deployment-view]] |
| **SOME/IP** | Scalable service-Oriented MiddlewarE over IP — primary service communication protocol | [[exp-pd-communication-management]], [[exp-swa-cross-cutting-concepts-pp250-259]] |
| **SOME/IP-SD** | SOME/IP Service Discovery (native); communicates availability of services and controls event message send behaviour (publish/subscribe). Reference: [14] SOME/IP Service Discovery Protocol Specification. | [[exp-swa-cross-cutting-concepts-pp250-259]] |
| **Source Code Compatibility** | The property that an Adaptive Application can be recompiled and run on a different stack implementation without modifying source code. | [[exp-swa-quality-requirements]] |
| **SOVD** | Service Oriented Vehicle Diagnostics (ASAM SOVD 1.1 / ISO 17978-3) — modern diagnostic approach for HPCs | [[exp-pd-diagnostics]], [[exp-swa-building-block-view-pp164-173]] |
| **SOVD (ara::diag)** | Service-Oriented Vehicle Diagnostics API; extends diagnostic communication per ASAM SOVD standard; triggered by external diagnostic requests. | [[exp-swa-cross-cutting-concepts-pp250-259]] |
| **SOVD Gateway** | DM component providing SOVD protocol handling and bridging to UDS | [[exp-pd-diagnostics]] |
| **SovdOperationExecution** | Native interface for querying status or terminating an ongoing SOVD operation. | [[exp-swa-building-block-view-pp164-173]] |
| **SPEM** | Software Process Engineering Meta-Model Specification; the notation used throughout this document for tasks and work products. | [[tr-meth-introduction]] |
| **SRP** | Single-Responsibility Principle — a component should have exactly one reason to change. | [[exp-swa-solution-strategy]] |
| **Stack Vendor** | Company implementing the AUTOSAR Adaptive Platform standard as a product; owns internal interfaces entirely. | [[exp-swa-architecture-constraints]], [[exp-swa-introduction]] |
| **Standard Application / Interfaces** | Applications or interfaces standardised by AP | [[exp-pd-architecture-overview]] |
| **Start Adaptive Platform** | Use case describing startup of the entire AUTOSAR Adaptive Platform from OS boot. | [[exp-swa-use-case-view]] |
| **startStateTransition(old, new)** | Internal Execution Management operation initiating a Function Group State transition. | [[exp-swa-runtime-view]] |
| **Startup Configuration** | Configuration for how a Process starts in a specific Function Group State: parameters, scheduling priority, resource constraints. | [[exp-swa-cross-cutting-concepts-pp240-249]] |
| **StartupConfig** | Reusable startup configuration for processes; defines environment variables, process arguments, scheduling policy, scheduling priority, termination behavior, and launch/termination timeouts. | [[exp-swa-cross-cutting-concepts-pp260-269]] |
| **StartupConfig.timeout** | Manifest-configured timeout for monitoring process startup/shutdown. | [[exp-swa-runtime-view]] |
| **State Management (SM)** | FC that controls NM via a service interface; partial network management is coordinated through SM's FunctionGroup States | [[exp-pd-network-management]], [[exp-pd-state-management]] |
| **StateClient** | API through which State Management requests Function Group State transitions. | [[exp-swa-building-block-view-pp44-53]] |
| **StateDependentStartupConfig** | Startup configuration conditioned on a set of machine states (FunctionGroupStates); includes execution dependencies, resource consumption boundaries, and resource group reference. | [[exp-swa-cross-cutting-concepts-pp260-269]] |
| **Stateful network inspection** | Packet filtering that tracks connection state (focused on TCP); allows/blocks based on connection context | [[exp-pd-firewall]] |
| **Stateless network inspection** | Packet filtering based on individual packet headers (source/destination IP, port, protocol) without connection tracking | [[exp-pd-firewall]] |
| **StateMachine** | Lightweight framework provided by AP to ease SM development for standard use-cases | [[exp-pd-state-management]] |
| **StateMachineService** | ara::com service interface through which an SMControlApplication interacts with State Management's StateMachine. | [[exp-swa-building-block-view-pp44-53]] |
| **StbM** | Synchronized Time Base Manager — AP Classic Platform equivalent; TS API is designed to wrap StbM functionality | [[exp-pd-time-synchronization]] |
| **std::chrono** | C++11 time library; TS API is designed with a std::chrono-like API flavour | [[exp-pd-time-synchronization]] |
| **std::function Approach (Variant 2)** | Offer/StopOffer using a concrete class with `RegisterCallback()` accepting a `std::function`. | [[exp-swa-solution-strategy-pp36-43]] |
| **StopOffer()** | State Management call to PHM to deregister from RecoveryHandler notifications during shutdown. | [[exp-swa-runtime-view-pp234-236]] |
| **Store Persistent Data in File** | Persistency use case for writing data to a FileStorage. | [[exp-swa-use-case-view-pp188-197]] |
| **Store Persistent Data with Unique ID** | Persistency use case for writing data associated with a key to a KeyValueStorage. | [[exp-swa-use-case-view-pp188-197]] |
| **Store Redundant Data (ref)** | Sub-scenario for writing redundant copies during store operations. | [[exp-swa-runtime-view-pp224-233]] |
| **Stream consumer** | IEEE 1722 application that reads (consumes) datagrams from a stream | [[exp-pd-raw-data-stream]] |
| **Stream ID** | Unique identifier for an IEEE 1722 stream | [[exp-pd-raw-data-stream]] |
| **Stream producer** | IEEE 1722 application that writes (produces) datagrams to a stream | [[exp-pd-raw-data-stream]] |
| **StreamCipherCtx** | Generalized stream cipher context covering all modes of operation. | [[exp-swa-building-block-view-pp94-103]] |
| **Sub-system** | A reduced part of the overall technical system emphasizing specific aspects. May be pure AP, pure CP, or a mixed AP/CP view. | [[tr-meth-use-cases-pp15-24]] |
| **Subject** | The entity requesting access (typically an Adaptive Application or FC) | [[exp-pd-identity-access-management]] |
| **SupervisedEntity** | Interface through which a supervised Process reports checkpoints to PHM. | [[exp-swa-building-block-view-pp124-133]] |
| **Supervision Checkpoint** | A point in a process's control flow that the process must report to PHM to demonstrate liveness and correctness. | [[exp-swa-cross-cutting-concepts-pp240-249]] |
| **supervisionFailed()** | Internal (aapInformative) PHM operation triggered when a supervision check detects a failure. | [[exp-swa-runtime-view-pp234-236]] |
| **Supporting Use Case** | A use case factored out for common behaviour via include/extend only; not triggered directly by an actor. | [[exp-swa-use-case-view]] |
| **Supportive interface** | Interface applicable across sensor types for health and performance reporting | [[exp-pd-sensor-interfaces]] |
| **Suspend-to-RAM** | A sleep mode where system state is preserved in RAM; SM coordinates applications before entering and after resuming | [[exp-pd-state-management]] |
| **SW Cluster Design Description** | Deliverable (ARXML) — the software cluster was identified during System Design as a building block. Covers design aspects of a deployable software entity. Supports arbitrary complexity (single or multiple driving functions). Extended by Associated uploadable elements, Black box of contained SW, Service instance mapping. | [[tr-meth-methodology-library-pp113-122]], [[tr-meth-use-cases-pp25-34]], [[tr-meth-use-cases-pp55-64]] |
| **SW Component Design** | Artifact (ARXML) describing an adaptive SW component with its Ports (R-Ports for requiring service interfaces, P-Ports for providing service interfaces). Extends Application Design Description. Input to Define Executable with enclosed SW Composition. | [[tr-meth-methodology-library-pp93-102]], [[tr-meth-use-cases-pp35-44]] |
| **SW Composition Description** | Artifact (ARXML) describing the (hierarchical) software component structure within an Executable. Extends Executable Description. Input to Define Interaction with Applications/Functional Clusters. | [[tr-meth-methodology-library-pp93-102]], [[tr-meth-use-cases-pp35-44]] |
| **SW Interaction Description** | Artifact (ARXML) describing how Executables access ports of application-level and platform-level software (communication ports + functional cluster access points). Extends Application Design Description. Extended by SW to Diagnostics Interaction Description. | [[tr-meth-methodology-library-pp93-102]], [[tr-meth-use-cases-pp35-44]] |
| **SW Package Description** | Artifact (extends Adaptive Software Package) — container to deploy software artifacts to a Machine, consisting of one or more Software Clusters (including Software Cluster Manifests) and the Software Package Manifest. | [[tr-meth-methodology-library-pp133-139]], [[tr-meth-use-cases-pp75-82]] |
| **SW to Diagnostics Interaction Description** | Artifact (ARXML) — describes how Executables access diagnostic ports; the complete port instance context = port instance inside SW composition + Process Design representing the Executable instance. Extends Application Design Description, DEXT, Diagnostic Mappings for Adaptive SW, and SW Interaction Description. | [[tr-meth-methodology-library-pp103-112]], [[tr-meth-use-cases-pp45-54]] |
| **Switch Firewall State** | Use case for an Adaptive Application switching the active firewall state, causing new firewall rules to be applied. | [[exp-swa-use-case-view-pp198-207]] |
| **SwitchFirewallState()** | Firewall operation triggered by an Adaptive Application to switch the active firewall state. | [[exp-swa-runtime-view-pp224-233]] |
| **SWS** | Software Specification — normative functional cluster specifications | [[exp-pd-related-documentation]] |
| **SWS document** | Software Specification — defines how a Functional Cluster's API and behavior shall be implemented. | [[exp-swa-related-documentation]] |
| **SymmetricBlockCipherCtx** | Interface of a symmetric block cipher context with padding. | [[exp-swa-building-block-view-pp94-103]] |
| **SymmetricKeyWrapperCtx** | Symmetric key wrap/unwrap algorithm context (e.g., AES Key Wrap per RFC 3394/5649). | [[exp-swa-building-block-view-pp94-103]] |
| **sync()** | Internal (aapInformative) message by which Time Synchronization Master distributes the updated time to Slaves. | [[exp-swa-runtime-view-pp224-233]] |
| **Synchronized Master Time Base** | TBR type that acts as the time master for a cluster; provides the reference time | [[exp-pd-time-synchronization]] |
| **Synchronized Slave Time Base** | TBR type that synchronises to a master; applications consume time from this | [[exp-pd-time-synchronization]] |
| **SynchronizedTimeBase** | A time base that is synchronized across multiple nodes via a time synchronization protocol (e.g., gPTP/IEEE 802.1AS). | [[exp-swa-building-block-view-pp74-83]] |
| **SynchronizedTimeBaseConsumer** | Interface for an application acting as a time slave — reads the current synchronized time and its status. | [[exp-swa-building-block-view-pp74-83]] |
| **SynchronizedTimeBaseProvider** | Interface for an application acting as a time master — sets and updates the synchronized time. | [[exp-swa-building-block-view-pp74-83]] |
| **SynchronizedTimeBaseStatus** | A snapshot of the clock state including status flags, configuration, and actual time values. | [[exp-swa-building-block-view-pp74-83]] |
| **SyncToStorage()** | Flushes in-memory key-value changes to persistent storage. | [[exp-swa-runtime-view-pp224-233]] |
| **System Design** | AUTOSAR methodology concept covering both CP and AP software components in a single model, with signal-to-service mapping | [[exp-pd-manifest-design]], [[tr-meth-use-cases-pp25-34]] |
| **System Topology Contribution** | A Machine-scoped contribution to a System Topology Description, produced in the bottom-up approach. | [[tr-meth-use-cases-pp25-34]] |
| **System Topology Description** | Defines sub-systems with required functionalities and communication needs, including Function Group Descriptions, Network Endpoint Descriptions, and Service Topology Description. | [[tr-meth-use-cases-pp25-34]] |
| **Task** | A reusable methodology element that processes input work products to generate new output work products. | [[tr-meth-introduction]] |
| **TaskDefinition** | SPEM element representing a reusable methodology task with defined inputs (Consumes) and outputs (Produces/In/out). | [[tr-meth-methodology-library-pp83-92]] |
| **TaskHandler** | SHWA interface for handling task execution on a selected Device. | [[exp-swa-building-block-view-pp124-133]] |
| **TCP** | Reliable transport protocol for service-oriented communication; TCP port mapping configurable in Manifest. | [[exp-swa-cross-cutting-concepts]] |
| **TCP/IP** | Connection-oriented, bidirectional byte stream over IPv4 or IPv6 | [[exp-pd-raw-data-stream]] |
| **TCP/IP Stack** | External interface used by Diagnostic Management for DoIP transport protocols. | [[exp-swa-building-block-view-pp174-177]] |
| **TEE** | Trusted Execution Environment — isolated execution environment for security-sensitive code | [[exp-pd-cryptography]] |
| **Time Base Resource (TBR)** | A handle representing a specific synchronised time base available in the system; configured at build time | [[exp-pd-time-synchronization]] |
| **Time Synchronization (TS)** | AP Foundation FC providing synchronised time access to applications | [[exp-pd-time-synchronization]] |
| **TimestampProvider** | Callback interface for applications to provide custom timestamps for security events. | [[exp-swa-building-block-view-pp114-123]] |
| **TimeSync Protocol** | IEEE 802.1AS-derived protocol for time synchronization; adopted by AUTOSAR for automotive time-critical and safety-related applications. VLAN tagging per IEEE 802.1Q. | [[exp-swa-cross-cutting-concepts]] |
| **TLS/DTLS** | Transport Layer Security / Datagram TLS (supported); TLS works over TCP; DTLS over UDP; provides authenticity, integrity, and confidentiality for SOME/IP or DDS communication. Reference: [8] COM Management, [9] Manifest. | [[exp-swa-cross-cutting-concepts-pp250-259]] |
| **Top-down approach** | Design flow from abstract/coarse-grained to concrete/fine-grained: System → Software Cluster → Binary → SWC. | [[tr-meth-introduction]] |
| **TPM** | Trusted Platform Module — hardware for key storage and integrity attestation | [[exp-pd-cryptography]] |
| **TPS** | Template Specification (AUTOSAR meta-model artifacts) | [[exp-pd-related-documentation]] |
| **TR** | Technical Report | [[exp-pd-related-documentation]] |
| **Transfer SW Package** | UCM use case for block-wise or streaming transfer of a Software Package and its metadata. | [[exp-swa-use-case-view-pp198-207]] |
| **Transfer Vehicle Data** | Use case for transferring data for updating software across the whole vehicle (Vehicle Package and Software Packages). | [[exp-swa-use-case-view-pp208-213]] |
| **TransferData / TransferExit / TransferStart** | UCM data transfer methods; enable streaming packages without full local buffering | [[exp-pd-update-config-management]] |
| **TransferState** | V-UCM state machine field tracking the per-package transfer status | [[exp-pd-update-config-management-2]] |
| **TransitionTable** | Configuration inside a StateMachine that defines allowed state transitions | [[exp-pd-state-management]] |
| **TransmitCertificate** | Port interface for UDS Authentication sub-function TransmitCertificate. | [[exp-swa-building-block-view-pp154-163]] |
| **Triggering Actor** | An actor that initiates the use case. | [[exp-swa-use-case-view]] |
| **Trust Anchor** | The root of trust (e.g., a public key in non-modifiable persistent memory or HSM); the starting point for the chain of trust | [[exp-pd-execution-management]], [[exp-swa-cross-cutting-concepts]] |
| **Trusted Platform** | A platform property ensuring all executed code has authenticated origin | [[exp-pd-execution-management]], [[exp-swa-cross-cutting-concepts]] |
| **Typed interface** | DiagnosticPortInterface variant where DM handles serialisation; API uses strongly-typed parameters | [[exp-pd-diagnostics]] |
| **UCM** | Update and Configuration Management — triggers Persistency operations during application install/update/remove | [[exp-pd-persistency]], [[exp-pd-state-management]], [[exp-pd-update-config-management]], +1 more |
| **UDP** | Time-sensitive transport protocol for service-oriented communication; UDP port mapping configurable in Manifest. | [[exp-swa-cross-cutting-concepts]] |
| **UDP-NM** | UDP Network Management (native); coordinates groups of machines to synchronously wake up/shut down their communication stacks. Based on periodic NM messages. Reference: [15] Network Management Protocol Specification. | [[exp-swa-cross-cutting-concepts-pp250-259]] |
| **UDP/IP** | Connectionless, unidirectional datagram stream over IPv4 or IPv6 | [[exp-pd-raw-data-stream]] |
| **UdpNM** | AUTOSAR Network Management Protocol over UDP — the NM protocol used in AP | [[exp-pd-network-management]] |
| **UDS** | Unified Diagnostic Services (ISO 14229-1) — the vehicle diagnostic protocol standard | [[exp-pd-diagnostics]] |
| **UdsMessage** | Platform-extension native interface representing a single UDS message exchanged between transport handler and core. | [[exp-swa-building-block-view-pp164-173]] |
| **UdsTransportProtocolHandler** | Platform-extension native interface for implementing pluggable UDS transport protocol handlers. | [[exp-swa-building-block-view-pp164-173]] |
| **UdsTransportProtocolMgr** | Platform-extension native interface for Diagnostic Management's core to receive messages and notifications from transport handlers. | [[exp-swa-building-block-view-pp164-173]] |
| **UdsTransportProtocolPeriodicHandler** | Platform-extension native interface for periodic UDS transmission. | [[exp-swa-building-block-view-pp164-173]] |
| **UML Profile** | A set of stereotypes (prefixed `aap`) that add Adaptive Platform-specific semantics to UML diagrams. | [[exp-swa-solution-strategy]] |
| **UNECE 156** | UN Regulation on Software Update Management Systems for vehicles; referenced for Vehicle Package metadata format. | [[exp-swa-use-case-view-pp208-213]] |
| **UnregisterStatusChangeNotifier()** | Time Synchronization Slave operation to deregister a previously registered notifier. | [[exp-swa-runtime-view-pp224-233]] |
| **Update and Configuration Management (UCM)** | Daemon-based Functional Cluster responsible for updating, installing, and removing software on an Adaptive Platform machine in a safe and secure way. Short name: ucm. | [[exp-swa-building-block-view-pp134-143]] |
| **Update Campaign** | A coordinated set of changes (add, update, remove) to Adaptive Software Packages for a whole vehicle. Consists of VehicleRolloutSteps, each with UcmSteps, each with SoftwarePackageSteps. | [[tr-meth-use-cases-pp75-82]] |
| **Update Campaign Description** | Deliverable — a coordinated set of changes (add, update, remove) to Adaptive Software Packages for a whole vehicle. References TPS Manifest Specification (Vehicle Package chapter). | [[tr-meth-methodology-library-pp133-139]], [[tr-meth-use-cases-pp75-82]] |
| **Update strategy** | Configuration specifying whether persistent data is overwritten or retained when a new application version is installed | [[exp-pd-persistency]] |
| **UpdateRequest** | SM service interface used by UCM to request/manage an update session | [[exp-pd-update-config-management-2]], [[exp-swa-building-block-view-pp44-53]] |
| **UpdatesObserver** | Callback interface for observing key slot content updates. | [[exp-swa-building-block-view-pp104-113]] |
| **UploadService** | Port interface for UDS RequestUpload / TransferData / RequestTransferExit service sequence. | [[exp-swa-building-block-view-pp154-163]] |
| **Use Case** | A solution-neutral description of a platform behaviour at Functional Cluster level; defined with triggering actors, participating actors, preconditions, invariants, postconditions, and scenarios. | [[exp-swa-use-case-view]], [[tr-meth-introduction]] |
| **V-UCM** | Vehicle UCM — coordinates update campaigns across multiple UCMs in a vehicle; acts as UCM Client | [[exp-pd-update-config-management-2]], [[exp-pd-update-config-management]] |
| **Vehicle Driver** | Human actor; may need to consent to download/activate updates for safety reasons | [[exp-pd-update-config-management-2]] |
| **Vehicle Driver Interface** | An application interacting with the human driver for update approval or status notification. | [[exp-swa-use-case-view-pp208-213]] |
| **Vehicle Hardware Architecture** | Specification of all ECUs and the communication infrastructure for a vehicle, including Machines (AP), ECU-Instances (CP), and interconnecting communication infrastructure. | [[tr-meth-use-cases-pp15-24]] |
| **Vehicle Package** | Assembled by OEM backend; contains multiple Software Package Manifests plus a Vehicle Package Manifest with campaign orchestration | [[exp-pd-update-config-management]], [[exp-swa-building-block-view-pp144-153]] |
| **Vehicle Package Manifest** | V-UCM metadata: campaign orchestration, UCM identifiers, vehicle driver notification requirements | [[exp-pd-update-config-management]] |
| **Vehicle Services** | FCs providing vehicle-level functionalities (e.g., Automotive API Gateway, Sensor Interfaces) | [[exp-pd-architecture-overview]], [[exp-pd-automotive-api-gateway]] |
| **Vehicle Software Architecture** | A dedicated view of all AUTOSAR software entities (AP SWCs, CP SWCs, compositions) and their communication relations within the vehicle E/E system. | [[tr-meth-use-cases-pp15-24]] |
| **Vehicle Software Deployment** | Scenario where an OTA Client (backend application) transfers Vehicle Packages over-the-air to VUCM, which then distributes Software Packages to individual Machines and ECUs within the vehicle. | [[exp-swa-deployment-view]] |
| **Vehicle State Manager** | AA collecting states from all vehicle ECUs/Machines; evaluates safety conditions for update | [[exp-pd-update-config-management-2]], [[exp-swa-use-case-view-pp208-213]] |
| **Vehicle Update and Configuration Management (VUCM)** | Daemon-based Functional Cluster responsible for updating software across an entire vehicle including OTA updates. Short name: vucm. | [[exp-swa-building-block-view-pp144-153]] |
| **VehicleDriverApplicationInterface** | ara::com service interface enabling driver interaction (approval, campaign status) during updates. | [[exp-swa-building-block-view-pp144-153]] |
| **VehiclePackageManagement** | ara::com service interface for managing Vehicle Package and Software Package transfers to VUCM. | [[exp-swa-building-block-view-pp144-153]] |
| **VehicleStateManager** | ara::com service interface allowing a Vehicle State Manager application to publish vehicle safety state to VUCM. | [[exp-swa-building-block-view-pp144-153]] |
| **VerifierPublicCtx** | Signature verification public key context — verifies a signature against a hash or message. | [[exp-swa-building-block-view-pp104-113]] |
| **VerifyUpdate** | SM method called by UCM to verify FunctionGroups are running correctly after restart | [[exp-pd-update-config-management-2]] |
| **Violation** | Consequence of failed pre/post-conditions of internal ARA state; non-recoverable; leads to immediate process termination. | [[exp-swa-cross-cutting-concepts-pp240-249]] |
| **VISS** | Vehicle Information Service Specification (COVESA v2.0) — defines the access protocol and API for vehicle data | [[exp-pd-automotive-api-gateway]], [[exp-swa-building-block-view-pp74-83]], [[exp-swa-cross-cutting-concepts-pp250-259]] |
| **VolatileTrustedContainer** | Interface for buffering Cryptography API objects in RAM. | [[exp-swa-building-block-view-pp84-93]] |
| **VSS** | Vehicle Signal Specification (COVESA) — defines the data model (tree of named signals) for vehicle data | [[exp-pd-automotive-api-gateway]] |
| **VSS Importer** | Development tool that imports VSS nodes into AUTOSAR ARXML-modelled service interface definitions | [[exp-pd-automotive-api-gateway]] |
| **VSS node** | A named element in the VSS tree (e.g., `Vehicle.Speed`, `Vehicle.ADAS.LaneChangeMode`) | [[exp-pd-automotive-api-gateway]] |
| **VSS-derived service interface** | An ARXML service interface generated by the VSS Importer for a specific VSS node; internal interface of the Gateway | [[exp-pd-automotive-api-gateway]] |
| **Watchdog** | Hardware/software component that supervises the Platform Health Management daemon; Platform Health Management in turn supervises all other processes. | [[exp-swa-system-scope-and-context]] |
| **WatchdogInterface** | Platform Extension interface for controlling the hardware watchdog; PHM calls it cyclically. | [[exp-swa-building-block-view-pp124-133]] |
| **Work Product** | An artifact or deliverable produced or consumed by a methodology task. May be of kind ARXML, source code, object code, executable, text, or custom. | [[tr-meth-introduction]] |
| **wrongCheckpointId** | An incorrect checkpoint ID used in failure scenario sequences to trigger a supervision failure. | [[exp-swa-runtime-view-pp234-236]] |
| **X.509** | Standard for PKI certificates used in TLS, SecOC, code signing, etc. | [[exp-pd-cryptography]] |
| **X509CustomExtensionsParser** | Callback interface for application-provided parsing of custom X.509 certificate extensions. | [[exp-swa-building-block-view-pp114-123]] |
| **X509Provider** | Interface for X.509 certificate management (volatile and persistent storage). | [[exp-swa-building-block-view-pp104-113]], [[exp-swa-building-block-view-pp114-123]] |
