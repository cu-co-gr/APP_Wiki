---
title: "Building Block View — Persistency (cont.), Remote Persistency, Security Category"
slug: "exp-swa-building-block-view-pp84-93"
doc_source: "AUTOSAR_AP_EXP_SWArchitecture"
doc_version: "R25-11"
doc_type: "EXP"
page_range: "84-93"
section_ids: ["9"]
cluster: "PlatformDesign"
tags: ["Persistency", "Remote-Persistency", "KeyValueStorage", "Cryptography", "Security", "HSM", "CryptoProvider", "CryptoContext", "CryptoStack", "key-management", "FileStorage", "installation", "update"]
related: ["exp-swa-building-block-view-pp74-83", "exp-swa-building-block-view-pp94-103"]
depends_on: []
implements: []
arxml_refs: []
uml_artifacts:
  - figure: "Figure 9.46 Interfaces for key-value-based data storage"
    extraction_method: "pending_vision"
  - figure: "Figure 9.47 Interfaces for general persistency handling"
    extraction_method: "pending_vision"
  - figure: "Figure 9.48 Interfaces for installation and update of persistent data"
    extraction_method: "pending_vision"
  - figure: "Figure 9.49 Users of the FileStorage interface"
    extraction_method: "pending_vision"
  - figure: "Figure 9.50 Users of the KeyValueStorage interface"
    extraction_method: "pending_vision"
  - figure: "Figure 9.51 Interfaces required by Persistency"
    extraction_method: "pending_vision"
  - figure: "Figure 9.52 Interface for accessing KeyValueStorage (Remote Persistency)"
    extraction_method: "pending_vision"
  - figure: "Figure 9.53 Interfaces required by Remote Persistency"
    extraction_method: "pending_vision"
  - figure: "Figure 9.54 Functional Clusters in category Security"
    extraction_method: "pending_vision"
  - figure: "Figure 9.55 Common Interfaces of Cryptography"
    extraction_method: "pending_vision"
  - figure: "Figure 9.56 General Cryptography Interfaces"
    extraction_method: "pending_vision"
status: "extracted"
extraction_date: "2026-02-28"
confidence: "high"
notes: ""
---

# Building Block View — Persistency (cont.), Remote Persistency, Security Category

## Purpose
This chunk completes the Persistency Functional Cluster (key-value storage, general handling, installation/update interfaces, provided/required interfaces), covers Remote Persistency in full, introduces the Security category, and covers the start of Cryptography (common interfaces, entry points, and the CryptoProvider/CryptoContext general cryptography interfaces).

## Scope & Boundaries
**Covers:** §9.4.1.1.2–§9.4.1.3 Persistency key-value storage, general handling, update/install interfaces, provided/required; §9.4.2 Remote Persistency (full); §9.5 Security category introduction; §9.5.1 Cryptography — common interfaces through general CryptoProvider/CryptoContext interfaces (§9.5.1.1.1–§9.5.1.1.2).

**Does NOT cover:** Cryptography context interfaces (stream cipher, block cipher, etc.) — those begin in [[exp-swa-building-block-view-pp94-103]].

## Key Concepts
| Term | Definition |
|------|------------|
| **KeyValueStorage** | Persistency abstraction for data structured as key-value pairs, private to one Process. |
| **Remote Persistency** | AP Functional Cluster that integrates KeyValueStorages with ara::com service interfaces, making persistent data remotely accessible. |
| **CryptoProvider** | Factory interface for all supported cryptographic primitives and their keys; the trusted environment for internal crypto communications. |
| **CryptoContext** | Common interface for a mutable cryptographic context (not bound to a single object). |
| **CryptoStack** | The internal interface through which other Functional Clusters access Cryptography services. |
| **HSM** | Hardware Security Module — Cryptography is designed to support encapsulation of security-sensitive operations in an HSM. |
| **EntryPoint** | The main entry point for using the Cryptography API: `LoadCryptoProvider()`, `LoadKeyStorageProvider()`, `LoadX509Provider()`. |
| **IOInterface** | Interface for saving and loading security objects (keys, certificates); controls access permissions and metadata. |
| **Serializable** | Interface for objects that can serialize themselves publicly (e.g., public keys, certificates). |
| **VolatileTrustedContainer** | Interface for buffering Cryptography API objects in RAM. |

## Architecture

### Remote Persistency (§9.4.2)
| Property | Value |
|----------|-------|
| Name | Remote Persistency |
| ShortName | rper |
| Category | Storage |
| Daemon-based | Yes |

**Responsibilities:** Integrates KeyValueStorages and service interfaces to provide persistent storage of data items — making key-value persistent data accessible via ara::com service interfaces to remote consumers.

### Security Category (§9.5)
Three Functional Clusters (Figure 9.54):
1. Cryptography (daemon-based)
2. Intrusion Detection System Manager (daemon-based)
3. Firewall (daemon-based)

### Cryptography (§9.5.1)
| Property | Value |
|----------|-------|
| Name | Cryptography |
| ShortName | crypto |
| Category | Security |
| Daemon-based | Yes |

**Responsibilities:** Provides various cryptographic routines to ensure confidentiality of data, integrity of data (e.g., using hashes), and auxiliary functions for key management and random number generation. Designed to support encapsulation of security-sensitive operations in a separate component such as an HSM. Additional protection via key usage constraints (e.g., decrypt-only) or limiting key availability to individual applications. Can protect session keys and intermediate secrets when processing cryptographic protocols such as TLS and SecOC.

## Requirements
Not specified in source.

## API / Interface

### Persistency — Key-Value Storage Interfaces

**KeyValueStorageOperations** (aapAPI, aapNativeInterface)
| Operation | Description |
|-----------|-------------|
| `OpenKeyValueStorage(): KeyValueStorage` | Open a KeyValueStorage. |
| `GetCurrentKeyValueStorageSize()` | Return space in bytes currently occupied by a KeyValueStorage. |
| `RecoverKeyValueStorage()` | Recover a KeyValueStorage. |
| `ResetKeyValueStorage()` | Reset a KeyValueStorage to the initial state. |

**KeyValueStorage** (aapAPI, aapPortInterface — Meta-model: PersistencyKeyValueStorageInterface)
| Operation | Description |
|-----------|-------------|
| `DiscardPendingChanges()` | Discard changed key-value pairs and re-read from physical storage. |
| `GetAllKeys()` | Return list of all currently available keys. |
| `GetCurrentValueSize()` | Return size in bytes of the value assigned to a key. |
| `GetValue()` | Return the value assigned to a key. |
| `KeyExists()` | Check if a key exists. |
| `RecoverKey()` | Recover a single key. |
| `RemoveAllKeys()` | Remove all keys and associated values. |
| `RemoveKey()` | Remove a key and its associated value. |
| `ResetKey()` | Reset a key to its initial value. |
| `SetValue()` | Store a key in this KeyValueStorage. |
| `SyncToStorage()` | Trigger flushing of changed key-value pairs to physical storage. |

### Persistency — General Handling

**PersistencyHandlingOperations** (aapAPI, aapNativeInterface)
| Operation | Description |
|-----------|-------------|
| `RegisterRecoveryReportCallback()` | Register a recovery reporting callback with Persistency. |

### Persistency — Installation and Update

**InstallationAndUpdateOperations** (aapAPI, aapNativeInterface)
| Operation | Description |
|-----------|-------------|
| `UpdatePersistency()` | Update all FileStorages and KeyValueStorages after a new manifest was installed. |
| `ResetPersistency()` | Reset all FileStorages and KeyValueStorages by entirely removing their content. |
| `CleanUpPersistency()` | Remove backup data and other unused data of all KeyValueStorages and FileStorages. |
| `RegisterApplicationDataUpdateCallback()` | Register an application data update callback with Persistency. |

### Persistency — Provided Interfaces (Table 9.17)
| Interface | Requiring Functional Clusters |
|-----------|-------------------------------|
| KeyValueStorageOperations | Remote Persistency |
| FileStorage | Diagnostic Management, Update and Configuration Management, Vehicle Update and Configuration Management |
| KeyValueStorage | Diagnostic Management, Remote Persistency, State Management, Time Synchronization, Update and Configuration Management, Vehicle Update and Configuration Management |

### Persistency — Required Interfaces (Table 9.18)
| Interface | Purpose |
|-----------|---------|
| ManifestAccessor | Read configuration information from Manifests |
| Non-volatile Storage (aapInternal) | Access non-volatile storage from the OS (e.g., filesystem) |
| Cryptography :: CryptoStack | Ensure confidentiality and integrity of persisted data |
| Log and Trace :: Logger | Provide information about errors and internal states |

### Remote Persistency — Defined Interface

**RemotePersistency_{storage}** (aapAraComServiceInterface, aapAPI)
One service interface instance per configured storage, named with the storage identifier.
| Operation | Description |
|-----------|-------------|
| `GetAllKeys()` | Get names of all data items configured in Manifest or introduced at runtime. |
| `GetValue_{type}()` | Read the value of a data item of type {type}. |
| `KeyExists()` | Check if a data item has been configured in the Manifest or was introduced at runtime. |
| `RemoveAllKeys()` | Remove all data items from the storage that were created at runtime or by deployment. (Items available as fields are not removed.) |
| `RemoveKey()` | Remove a data item from the storage created at runtime or by deployment. (Items available as fields cannot be removed.) |
| `SetValue_{type}()` | Update value of a data item of type {type}, or create it if it does not exist. |
| `DataElement_{key}` (Field) | Field for accessing the configured Key-Value Pair {key}. |

### Remote Persistency — Required Interfaces (Table 9.19)
| Interface | Purpose |
|-----------|---------|
| Persistency :: KeyValueStorageOperations | Access an underlying KeyValueStorage |
| Persistency :: KeyValueStorage | Access an underlying KeyValueStorage |

### Cryptography — Common Interfaces

**EntryPoint** (aapAPI, aapNativeInterface)
| Operation | Description |
|-----------|-------------|
| `LoadCryptoProvider()` | Factory that creates or returns existing singleton instance of a specific CryptoProvider. |
| `LoadKeyStorageProvider()` | Factory that creates or returns an existing singleton instance of the KeyStorageProvider. |
| `LoadX509Provider()` | Factory that creates or returns an existing singleton instance of the X509Provider. |
| `GenerateRandomData()` | Generate random data of the requested size. |
| `GetSecureCounter()` | Get current value of 128-bit Secure Counter supported by the CryptoStack. |

**IOInterface** (aapAPI, aapNativeInterface)
| Operation | Description |
|-----------|-------------|
| `GetAllowedUsage()` | Return actual allowed key/seed usage flags defined by the key slot prototype and current container content. |
| `GetCapacity()` | Return capacity of the underlying resource. |
| `GetCryptoObjectType()` | Return the type of the object referenced by this IOInterface. |
| `GetObjectId()` | Return an ID of an object stored to this IOInterface. |
| `GetPayloadSize()` | Return size of an object payload stored in the underlying buffer. |
| `GetPrimitiveId()` | Get vendor-specific ID of the primitive. |
| `GetTypeRestriction()` | Return content type restriction. |
| `IsObjectExportable()` | Return the exportable attribute of an object stored to the container. |
| `IsObjectSession()` | Return the session (or temporary) attribute of an object. |
| `IsValid()` | Get whether the underlying KeySlot is valid. |
| `IsVolatile()` | Return volatility of the underlying buffer. |
| `IsWritable()` | Get whether the underlying KeySlot is writable. |

**Serializable** (aapAPI, aapNativeInterface)
| Operation | Description |
|-----------|-------------|
| `ExportPublicly()` | Serialize itself publicly. |

**VolatileTrustedContainer** (aapAPI, aapNativeInterface)
| Operation | Description |
|-----------|-------------|
| `GetIOInterface()` | Retrieve the IOInterface used for importing/exporting objects into this container. |

### Cryptography — CryptoProvider and CryptoContext

**CryptoProvider** (aapAPI, aapNativeInterface)
Factory interface for all supported crypto primitives and a trusted environment for internal communications between them. Key operations include:
- `AllocVolatileContainer()` — Allocate a VolatileTrustedContainer
- `ConvertToAlgId()` / `ConvertToAlgName()` — Convert between algorithm names and vendor-specific IDs
- `Create*Ctx()` — Factory methods for all crypto context types (see next chunk for full list)
- `GeneratePrivateKey()`, `GenerateSeed()`, `GenerateSymmetricKey()` — Key generation
- `Load*()` — Load objects from IOInterface (private key, public key, symmetric key, secret seed, any object)
- `Import/Export*Object()` — Import/export objects publicly or in secured manner
- `GetPayloadStorageSize()`, `GetSerializedSize()` — Size queries

**CryptoContext** (aapAPI, aapNativeInterface)
Common interface for mutable cryptographic contexts.
| Operation | Description |
|-----------|-------------|
| `GetCryptoPrimitiveId()` | Returns a CryptoPrimitiveId instance containing instance identification. |
| `IsInitialized()` | Check if the crypto context is already initialized and ready to use. |
| `MyProvider()` | Get a reference to the CryptoProvider of this context. |

## Behavior & Constraints
- `KeyValueStorage::SyncToStorage()` must be called explicitly to persist changes; calling it is the application's responsibility.
- `KeyValueStorage::DiscardPendingChanges()` reverts all in-memory changes not yet synced — a recovery tool after failed operations.
- Remote Persistency fields (`DataElement_{key}`) are ara::com Fields; items available as fields cannot be removed via `RemoveKey()` or `RemoveAllKeys()` — they are managed through the service lifecycle.
- Cryptography's `LoadCryptoProvider()`, `LoadKeyStorageProvider()`, `LoadX509Provider()` are singleton factories — they return the same instance on repeated calls.
- Key constraints (e.g., decrypt-only usage restriction) are enforced at the CryptoStack level — attempts to use a key outside its allowed usage will fail.

## Rationale & Design Notes
**Remote Persistency** bridges two standardized AP concepts: ara::com service interfaces and Persistency's key-value store. This allows externally connected applications (including applications on other machines) to access persistent data via the standard service-oriented communication model — without needing direct filesystem access. The "fields cannot be removed" constraint on named data elements ensures service interface stability.

**Cryptography** as a daemon-based component is a critical design decision. Running cryptographic operations in a separate process enables:
- Isolation: a compromised application cannot directly access key material
- HSM integration: the daemon can forward operations to an HSM via a hardware-specific driver without exposing the HSM interface to applications
- Access control: key usage can be restricted per-application via the Manifest

The singleton factory pattern (`Load*Provider()`) for CryptoProvider, KeyStorageProvider, and X509Provider ensures that all applications share the same provider instance, enabling consistent key management across the platform. The `IOInterface` abstraction allows the same API to be used regardless of whether a key slot is backed by RAM, flash, or HSM storage.

## Implementation Notes for C++
- `OpenKeyValueStorage()` and `OpenFileStorage()` are named constructors returning handles; must be called before any key-value or file operations.
- `SyncToStorage()` is the explicit commit operation; not calling it means changes exist only in RAM and will be lost on reset.
- `LoadCryptoProvider()` should be called once at initialization; the returned provider is a shared singleton.
- Crypto contexts are stateful; `Reset()` clears the context for reuse without re-loading the key.

## Open Points / TBDs
Not specified in source.

## Cross-References
- **Source:** AUTOSAR_AP_EXP_SWArchitecture R25-11, §9.4.1.1.2–§9.5.1.1.2 (pp. 84–93)
- **Related specs:** AUTOSAR_AP_SWS_Diagnostics, AUTOSAR_AP_TPS_ManifestSpecification
- **Implements:**
- **ARXML:**