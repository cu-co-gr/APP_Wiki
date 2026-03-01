---
title: "Persistency"
slug: "exp-pd-persistency"
doc_source: "AUTOSAR_AP_EXP_PlatformDesign"
doc_version: "R25-11"
doc_type: "EXP"
page_range: "53-56"
section_ids: ["10", "10.1", "10.2", "10.3", "10.4"]
cluster: "PlatformDesign"
tags: ["Persistency", "ara::per", "Key-Value-Storage", "File-Storage", "non-volatile-memory", "CRC", "redundancy", "safe-storage", "encryption", "MAC", "UCM", "InstanceSpecifier", "PersistencyInterface"]
related: ["exp-pd-update-config-management", "exp-pd-communication-management", "exp-pd-architecture-overview"]
depends_on: []
implements: []
arxml_refs: ["PersistencyKeyValueStorageInterface", "PersistencyDataElement", "FunctionalClusterInteractsWithPersistencyDeploymentMapping"]
uml_artifacts: [{"figure": "Figure 10.1", "description": "Typical usage of Persistency within an Adaptive Application", "extraction_method": "pending_vision"}]
status: "extracted"
extraction_date: "2026-02-28"
confidence: "high"
notes: ""
---

# Persistency

## Purpose
Persistency offers standardised mechanisms for Adaptive Applications and other Functional Clusters to store information in the non-volatile memory of an Adaptive Machine. Data persists across boot cycles and ignition cycles. Persistency provides both Key-Value Storage for structured data and File Storage for arbitrary file-based data, with built-in integrity, safety, security (encryption/authentication), and quota management features.

## Scope & Boundaries
Covers the Persistency overview (§10.1), Key-Value Storage (§10.2), File Storage (§10.3), and UCM integration use cases (§10.4). Does not cover the internal implementation of storage backends (filesystem, flash drivers) — those are implementation-defined. Persistent data is **private to one process** of one application; sharing data across processes must go through [[exp-pd-communication-management|Communication Management]].

## Key Concepts
| Term | Definition |
|------|------------|
| **Persistency** | AP Foundation FC providing standardised non-volatile storage APIs |
| **Key-Value Storage** | Storage type holding multiple Key-Value pairs; keys are unique within a storage location |
| **File Storage** | Storage type allowing creation and access of named files within a storage location; analogous to a filesystem directory |
| **InstanceSpecifier** | Handle used to address a specific storage location in the Persistency API |
| **PersistencyInterface** | Application design artefact describing how an application accesses persistent storage |
| **SharedHandle** | Handle returned by OpenKeyValueStorage / OpenFileStorage; can be shared across threads of the same process |
| **CRC** | Cyclic Redundancy Check — used as part of redundant information for data integrity |
| **M-out-of-N copies** | Redundancy scheme where at least M out of N copies must be consistent for data to be considered valid |
| **Safe storage** | Persistency feature that reports data integrity problems to the application even when recovery using redundant data was possible |
| **Encryption** | Persistency feature ensuring confidentiality of stored data |
| **MAC (Message Authentication Code)** | Persistency feature ensuring authenticity of stored data |
| **UCM** | Update and Configuration Management — triggers Persistency operations during application install/update/remove |
| **Update strategy** | Configuration specifying whether persistent data is overwritten or retained when a new application version is installed |

## Architecture
Persistency is a Functional Cluster in the **Adaptive Platform Foundation**. Figure 10.1 (pending vision extraction) shows a typical usage pattern: an Adaptive Application process accesses multiple Key-Value Storages and File Storages simultaneously.

Persistent data is always **private to one process** of one application. There is no mechanism to share persistent data between different processes — this is a deliberate design decision to prevent a second communication path outside [[exp-pd-communication-management|Communication Management]]. Concurrent access from **multiple threads of the same process** is supported via SharedHandle sharing or by independently calling `Open*` in each thread.

UCM interacts with Persistency during software lifecycle events (install, update, configuration update, de-install) as described in §10.4.

## Requirements
| Req ID | Requirement | Rationale |
|--------|-------------|-----------|
| — | Persistency must provide Key-Value Storage and File Storage | Different data structures require different storage mechanisms |
| — | Persistent data must be private to one process | Prevents unintended communication channels between processes |
| — | Persistency must detect data corruption using redundant information | Non-volatile storage is susceptible to bit-rot and physical errors |
| — | Persistency must support safe storage (report integrity issues even after recovery) | Safety-critical applications need to know if stored data had an integrity problem |
| — | Persistency must support encryption and MAC | Confidentiality and authenticity of stored data are security requirements |
| — | Persistency must support quota management | Prevents one application from exhausting shared non-volatile storage |

## API / Interface
| Element | Kind | Description |
|---------|------|-------------|
| `ara::per` | C++ namespace | Top-level namespace for Persistency APIs |
| `OpenKeyValueStorage(InstanceSpecifier)` | C++ function | Opens a Key-Value Storage; returns a SharedHandle |
| `OpenFileStorage(InstanceSpecifier)` | C++ function | Opens a File Storage; returns a SharedHandle |
| `SetValue(key, value)` | Method on KV handle | Stores a key-value pair at runtime |
| `GetValue(key)` | Method on KV handle | Retrieves a stored value by key |
| `SharedHandle` | C++ type | Copyable handle to a storage instance; usable across threads of the same process |

## Behavior & Constraints

### Key-Value Storage (§10.2)
Supported data type categories:
1. **Platform types** as defined in AUTOSAR_AP_SWS_PlatformTypes [7]
2. **Simple byte arrays** resulting from application-level streaming of complex types
3. **Implementation Data Types** referenced via `dataTypeForSerialization` in `PersistencyKeyValueStorageInterface`, or specialised as `PersistencyDataElements`

**Data type migration during update:** Persistency provides data type mappings to migrate values from one type to another when an application is updated to a version using a different type for the same key.

Keys can be:
- Defined at **configuration time** (application design or deployment)
- Added at **runtime** via `SetValue()`

Keys must be unique within a Key-Value Storage.

### File Storage (§10.3)
- A File Storage is analogous to a **filesystem directory**: the application can create multiple files but no subdirectories.
- Files are identified by unique file names within their File Storage.
- Suitable for unstructured or large data that does not fit the Key-Value model.

### Integrity and Safety
- **Redundant information** (CRC, Hash values, M-out-of-N copies) detects data corruption.
- Mechanisms can be used together or independently.
- **Safe storage**: even if data is recovered using redundant copies, Persistency reports to the application that an integrity problem occurred — enabling safety-critical applications to take appropriate action.

### Security
- **Encryption**: Ensures confidentiality; data is encrypted before writing to physical storage.
- **MAC**: Ensures authenticity; data integrity and origin can be verified when read back.

### Quota Management
- Persistency provides statistics on used resources.
- Configurable quotas prevent any single application from exhausting storage.

### UCM Integration (§10.4)
Four main use cases for UCM lifecycle events:
1. **New application installation** — UCM triggers EM, which triggers Persistency to deploy initial persistent data from Manifest configuration.
2. **Application update** — UCM triggers EM, which triggers Persistency to update persistent data according to configured update strategy (overwrite or retain).
3. **Configuration update without restart** — Persistency checks for configuration updates and refreshes storages by closing and re-opening them.
4. **Application de-installation** — UCM removes remaining persistent data using URIs from Persistency configuration.

Deployment precedence: deployment-stage configuration overrides application-design configuration; if deployment-stage config is missing, application-design config is used.

## Rationale & Design Notes
The decision to make persistent data **private to one process** (rather than allowing shared persistent storage) enforces a clean architectural boundary: all inter-application data exchange must go through CM (the explicit communication interface). This prevents hidden dependencies between applications via shared files or shared key-value stores, which would undermine the AP's isolation and portability guarantees.

The distinction between Key-Value Storage and File Storage reflects real-world storage patterns: structured configuration and calibration data fits naturally into Key-Value pairs, while large binary blobs (learned models, maps, audio/video data) are better handled as files.

The layered integrity/safety/security features (CRC + Hash + M-out-of-N + encryption + MAC) allow system designers to select the appropriate level of protection for each storage based on the application's safety and security requirements, without mandating a fixed overhead for all use cases.

## Implementation Notes for C++
- `OpenKeyValueStorage` and `OpenFileStorage` return `SharedHandle` objects. These handles can be copied to and used from multiple threads within the same process.
- `SetValue()` at runtime creates keys not previously defined in the configuration — useful for dynamic data.
- After `ara::core::Initialize()`, applications may need to open storages before making other Persistency API calls.

## Open Points / TBDs
Not specified in source.

## Cross-References
- **Source:** AUTOSAR_AP_EXP_PlatformDesign R25-11, §10
- **Related specs:**
  - AUTOSAR_AP_SWS_PlatformTypes [7] — primitive data types for KV storage
  - AUTOSAR_AP_TPS_ManifestSpecification [5] — Persistency configuration in manifests
  - AUTOSAR_AP_SWS_UCM (UCM) — lifecycle events triggering Persistency operations
- **Implements:** N/A
- **ARXML:** PersistencyKeyValueStorageInterface, PersistencyDataElement, FunctionalClusterInteractsWithPersistencyDeploymentMapping
