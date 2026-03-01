---
title: "Building Block View — Cryptography Objects, Key Handling, and X.509"
slug: "exp-swa-building-block-view-pp104-113"
doc_source: "AUTOSAR_AP_EXP_SWArchitecture"
doc_version: "R25-11"
doc_type: "EXP"
page_range: "104-113"
section_ids: ["9"]
cluster: "PlatformDesign"
tags: ["Cryptography", "SignerPrivateCtx", "VerifierPublicCtx", "SignatureService", "KeyAgreementPrivateCtx", "MsgRecoveryPublicCtx", "SigEncodePrivateCtx", "KeyDerivationFunctionCtx", "CryptoObject", "RestrictedUseObject", "SymmetricKey", "PrivateKey", "PublicKey", "Signature", "SecretSeed", "KeyStorageProvider", "KeySlot", "UpdatesObserver", "X509Provider", "OCSP", "CRL", "X509DN", "certificate"]
related: ["exp-swa-building-block-view-pp94-103", "exp-swa-building-block-view-pp114-123"]
depends_on: []
implements: []
arxml_refs: []
uml_artifacts:
  - figure: "Figure 9.61 ExtensionService and CryptoContext Interfaces (2 of 2)"
    extraction_method: "pending_vision"
  - figure: "Figure 9.62 SignatureService and CryptoContext Interfaces"
    extraction_method: "pending_vision"
  - figure: "Figure 9.63 Cryptographic Object Interfaces"
    extraction_method: "pending_vision"
  - figure: "Figure 9.64 Taxonomy of Cryptographic Object Interfaces"
    extraction_method: "pending_vision"
  - figure: "Figure 9.65 Cryptographic Key Handling Interfaces"
    extraction_method: "pending_vision"
status: "extracted"
extraction_date: "2026-02-28"
confidence: "high"
notes: "X.509 certificate handling interfaces begin at end of this chunk (p.113) — see next chunk for full X509Provider API."
---

# Building Block View — Cryptography Objects, Key Handling, and X.509

## Purpose
This chunk covers the remaining Cryptography signature and key agreement contexts, the complete taxonomy of cryptographic object interfaces (CryptoObject, RestrictedUseObject, SymmetricKey, SecretSeed, PrivateKey, PublicKey, Signature), the key storage/handling interfaces (KeyStorageProvider, KeySlot, UpdatesObserver), and the start of the X.509 certificate handling interfaces (X509Provider).

## Scope & Boundaries
**Covers:** §9.5.1.1.3 (continuation) — KeyAgreementPrivateCtx, MsgRecoveryPublicCtx, SigEncodePrivateCtx, SignerPrivateCtx, VerifierPublicCtx, SignatureService; §9.5.1.1.4 Cryptographic object interfaces; §9.5.1.1.5 Cryptographic key handling interfaces; §9.5.1.1.6 X.509 certificate handling — X509Provider operations introduction.

**Does NOT cover:** X509CustomExtensionsParser, X.509 certificate object interfaces (Certificate, CertSignRequest, X509DN, etc.) — those are in [[exp-swa-building-block-view-pp114-123]].

## Key Concepts
| Term | Definition |
|------|------------|
| **SignatureService** | Extension meta-information service for signature contexts — provides hash algorithm ID and size requirements. |
| **SignerPrivateCtx** | Signature private key context — signs a hash or message value. |
| **VerifierPublicCtx** | Signature verification public key context — verifies a signature against a hash or message. |
| **KeyAgreementPrivateCtx** | Key agreement (DH or similar) private key context — produces a shared symmetric key or seed. |
| **MsgRecoveryPublicCtx** | Public key context for RSA-like symmetric recovery of a short message and signature verification. |
| **SigEncodePrivateCtx** | Private key context for RSA-like signature calculation and short message encoding. |
| **CryptoObject** | Common interface for all cryptographic objects recognizable by the CryptoProvider. |
| **RestrictedUseObject** | Interface for objects supporting usage restriction (key usage flags). |
| **CryptoPrimitiveId** | Common interface for identification of all CryptoPrimitives and their keys/parameters. |
| **SecretSeed** | Secret seed object containing a raw bit sequence; supports jump/step operations for counter-based algorithms. |
| **KeyStorageProvider** | Interface for managing key slots — transaction-based key slot management. |
| **KeySlot** | Interface enabling access to a physical key slot. |
| **UpdatesObserver** | Callback interface for observing key slot content updates. |
| **X509Provider** | Interface for X.509 certificate management (volatile and persistent storage). |

## Architecture
The Cryptography API's object model distinguishes between:
- **Contexts** (CryptoContext subtypes) — stateful, mutable processing states
- **Objects** (CryptoObject subtypes) — immutable, identifiable cryptographic values (keys, signatures, seeds)
- **Key Storage** (KeyStorageProvider, KeySlot) — persistent/volatile storage management for keys

Object taxonomy (Figure 9.64):
```
CryptoObject
  └── RestrictedUseObject (usage-restricted)
        ├── SymmetricKey
        ├── SecretSeed
        ├── PrivateKey
        ├── PublicKey  (also Serializable)
        └── Signature  (also Serializable)
```

## Requirements
Not specified in source.

## API / Interface

### KeyDerivationFunctionCtx (continued from previous chunk)
`SetSourceKeyMaterial()` — Set (deploy) key-material to the key derivation algorithm context.

### KeyAgreementPrivateCtx (aapAPI, aapNativeInterface)
Key agreement private key context (Diffie-Hellman or conceptually similar).
| Operation | Description |
|-----------|-------------|
| `AgreeKey()` | Produce a common symmetric key via execution of the key-agreement algorithm between this private key. |
| `AgreeSeed()` | Produce a common secret seed via execution of the key-agreement algorithm between this private key. |
| `GetExtensionService()` | Get the ExtensionService instance. |
| `Reset()` | Clear the crypto context. |
| `SetKey()` | Set (deploy) a key to the key agreement private algorithm context. |

### MsgRecoveryPublicCtx (aapAPI, aapNativeInterface)
Public key context for asymmetric recovery of a short message and its signature verification (RSA-like).
| Operation | Description |
|-----------|-------------|
| `DecodeAndVerify()` | Process (encrypt/decrypt) an input block according to the cryptor configuration. |
| `GetExtensionService()` | Get the ExtensionService instance. |
| `GetMaxInputSize()` | Get maximum expected size of the input data block. |
| `GetMaxOutputSize()` | Get maximum possible size of the output data block. |
| `Reset()` | Clear the crypto context. |
| `SetKey()` | Set (deploy) a key to the msg recovery public algorithm context. |

### SigEncodePrivateCtx (aapAPI, aapNativeInterface)
Private key context for asymmetric signature calculation and short message encoding (RSA-like).
| Operation | Description |
|-----------|-------------|
| `GetExtensionService()` | Get the ExtensionService instance. |
| `GetMaxInputSize()` | Get maximum expected size of the input data block. |
| `GetMaxOutputSize()` | Get maximum possible size of the output data block. |
| `Reset()` | Clear the crypto context. |
| `SetKey()` | Set (deploy) a key to the sig encode private algorithm context. |
| `SignAndEncode()` | Process (sign and encode) an input block according to the cryptor configuration. |

### SignatureService (aapAPI, aapNativeInterface)
Extension meta-information service for signature contexts.
| Operation | Description |
|-----------|-------------|
| `GetRequiredHashAlgId()` | Get an ID of hash algorithm required by the current signature algorithm. |
| `GetRequiredHashSize()` | Get the hash size required by the current signature algorithm. |
| `GetSignatureSize()` | Get size of the signature value produced and required by the current algorithm. |

### SignerPrivateCtx (aapAPI, aapNativeInterface)
Signature private key context interface.
| Operation | Description |
|-----------|-------------|
| `GetSignatureService()` | Get the SignatureService instance. |
| `Reset()` | Clear the crypto context. |
| `SetKey()` | Set (deploy) a key to the signer private algorithm context. |
| `Sign()` | Sign a directly provided hash or message value. |
| `SignPreHashed()` | Sign a provided digest value stored in the hash-function context. |

### VerifierPublicCtx (aapAPI, aapNativeInterface)
Signature verification public key context interface.
| Operation | Description |
|-----------|-------------|
| `GetSignatureService()` | Get the SignatureService instance. |
| `Verify()` | Verify signature BLOB by a directly provided hash or message value. |
| `VerifyPrehashed()` | Verify a signature by a digest value stored in the hash-function context. |

### Cryptographic Object Interfaces

**CryptoObject** (aapAPI, aapNativeInterface)
Common interface for all cryptographic objects recognizable by the CryptoProvider.
| Operation | Description |
|-----------|-------------|
| `GetCryptoPrimitiveId()` | Return the CryptoPrimitiveId of this object. |
| `GetObjectId()` | Return the object's COIdentifier (includes type and UID). |
| `GetPayloadSize()` | Return actual size of the object's payload. |
| `HasDependence()` | Return the COIdentifier of the object this object depends on. |
| `IsExportable()` | Get the exportability attribute of the crypto object. |
| `IsSession()` | Return the session (or temporary) attribute of the object. |
| `Save()` | Save itself to provided IOInterface. |

**RestrictedUseObject** (aapAPI, aapNativeInterface)
Common interface for all objects supporting usage restriction.
| Operation | Description |
|-----------|-------------|
| `GetAllowedUsage()` | Get allowed usages of this object. |

**CryptoPrimitiveId** (aapAPI, aapNativeInterface)
Common interface for identification of all CryptoPrimitives and their keys/parameters.
| Operation | Description |
|-----------|-------------|
| `GetPrimitiveId()` | Get vendor-specific ID of the primitive. |
| `GetPrimitiveName()` | Get a unified name of the primitive. |

**SecretSeed** (aapAPI, aapNativeInterface)
Secret seed object containing a raw bit sequence (no filtering of allowed/disallowed values).
| Operation | Description |
|-----------|-------------|
| `Clone()` | Clone this object to a new session object. |
| `Jump()` | Set value of this seed as a "jump" from its current state to specified number of steps per the crypto algorithm's counting expression. |
| `JumpFrom()` | Set value as a "jump" from an initial state to specified number of steps. |
| `Next()` | Set next value of the secret seed per the counting expression. |
| `operator^=()` | XOR value of this seed with another one and save result to this object (leading bytes updated if sizes differ). |

**SymmetricKey** (aapAPI, aapNativeInterface)
Symmetric key interface. (No additional operations beyond RestrictedUseObject in source.)

**PublicKey** (aapAPI, aapNativeInterface)
General asymmetric public key interface.
| Operation | Description |
|-----------|-------------|
| `CheckKey()` | Check the key for its correctness. |
| `HashPublicKey()` | Calculate hash of the public key value. |

**PrivateKey** (aapAPI, aapNativeInterface)
Generalized asymmetric private key interface.
| Operation | Description |
|-----------|-------------|
| `GetPublicKey()` | Get the public key correspondent to this private key. |

**Signature** (aapAPI, aapNativeInterface)
Interface for keeping Digital Signature, Hash Digest, (Hash-based) Message Authentication Code (MAC/HMAC).
| Operation | Description |
|-----------|-------------|
| `GetHashAlgId()` | Get an ID of hash algorithm used for this signature object production. |
| `GetRequiredHashSize()` | Get the hash size required by the current signature algorithm. |

### Key Handling Interfaces

**KeyStorageProvider** (aapAPI, aapNativeInterface)
Key storage provider interface.
| Operation | Description |
|-----------|-------------|
| `BeginTransaction()` | Begin a new transaction for key slots update. |
| `CommitTransaction()` | Commit changes of the transaction to storage. |
| `GetRegisteredObserver()` | Get the currently registered UpdatesObserver for key slots. |
| `LoadKeySlot()` | Load a key slot. |
| `RegisterObserver()` | Register an UpdatesObserver for key slots. |
| `RollbackTransaction()` | Rollback all changes executed during the transaction in storage. |
| `UnsubscribeObserver()` | Unregister an UpdatesObserver from key slots. |

**KeySlot** (aapAPI, aapPortInterface — Meta-model: CryptoKeySlot)
Key slot interface for access to a physical key slot.
| Operation | Description |
|-----------|-------------|
| `Clear()` | Clear the content of this key slot. |
| `GetContentProps()` | Get actual properties of content in the key slot. |
| `GetPrototypedProps()` | Get the prototyped properties of the key slot. |
| `IsEmpty()` | Check the slot for emptiness. |
| `MyProvider()` | Retrieve the instance of the CryptoProvider that owns this KeySlot. |
| `Open()` | Open this key slot and return an IOInterface to its content. |
| `SaveCopy()` | Save the content of a provided source IOInterface to this key slot. |

**UpdatesObserver** (aapAPI, aapNativeInterface)
Interface for observing updates on key slots.
| Operation | Description |
|-----------|-------------|
| `OnUpdate()` | Called if the content of the specified slots was changed. |

### X.509 — X509Provider (start, continued in next chunk)
X.509 Provider interface supporting two internal storage types: volatile (session) and persistent.

Key operations (full list continues in [[exp-swa-building-block-view-pp114-123]]):
- `BuildDn()` — Create completed X.500 Distinguished Name structure from string representation
- `CheckCertStatus()` — Check certificate status by directly provided OCSP response
- `CheckCertStatusOnline()` — Check certificate status via Online Certificate Status Protocol (OCSP)
- `CleanupVolatileStorage()` — Clean up the volatile certificates storage
- `CountCertsInChain()` — Count number of certificates in a serialized certificate chain BLOB
- `CreateCertSignRequest()` — Create certification request for a private key loaded to the context
- `CreateEmptyDn()` — Create an empty X.500 Distinguished Name structure
- `CreateEmptyExtensions()` — Create an empty X.509 Extensions structure
- `CreateOcspRequest()` — Create OCSP request for specified certificate(s)

## Behavior & Constraints
- `KeyStorageProvider` transaction model: changes are staged until `CommitTransaction()` is called; `RollbackTransaction()` undoes all staged changes.
- `KeySlot::Open()` returns an `IOInterface` — the IOInterface is the access token for reading/writing the key slot content.
- `SecretSeed::Jump()` and `JumpFrom()` support counter-based crypto algorithms where an arbitrary position in a sequence can be computed efficiently.
- `PublicKey::CheckKey()` performs algorithm-specific validity checks (e.g., point-on-curve for EC keys).
- `PrivateKey::GetPublicKey()` derives the corresponding public key from a private key — useful for key pair operations.

## Rationale & Design Notes
The transaction model in `KeyStorageProvider` is essential for atomic key updates — in security-critical applications, a partially written key is worse than no key at all. The `BeginTransaction()` / `CommitTransaction()` / `RollbackTransaction()` model ensures atomicity of multi-slot key updates (e.g., simultaneously updating a symmetric key and its associated nonce counter).

`SecretSeed` with `Jump()` / `JumpFrom()` / `Next()` operations supports stream cipher and counter mode use cases where specific positions in a pseudorandom sequence need to be computed without stepping through all intermediate values — this is critical for efficient parallel processing of large data streams.

The `UpdatesObserver` pattern for key slots allows the platform (and applications) to react to key rotation events in a loosely coupled way — for example, Communication Management can be notified when a SecOC key is updated and automatically apply the new key to active connections.

## Implementation Notes for C++
- `SignerPrivateCtx::Sign()` takes a hash value directly; `SignPreHashed()` takes a `HashFunctionCtx` that has already processed the message. Use `SignPreHashed()` when the hash was computed separately (e.g., for large messages processed in chunks).
- `VerifierPublicCtx::VerifyPrehashed()` accepts a `HashFunctionCtx` — matching the `SignPreHashed()` counterpart.
- `KeySlot::Open()` returns an IOInterface that provides `IsWritable()` — always check before attempting write operations.
- `KeyStorageProvider::RegisterObserver()` supports only one observer at a time (consistent with the maximum-one-notifier pattern used throughout the AP).

## Open Points / TBDs
Not specified in source.

## Cross-References
- **Source:** AUTOSAR_AP_EXP_SWArchitecture R25-11, §9.5.1.1.3–§9.5.1.1.6 start (pp. 104–113)
- **Related specs:** AUTOSAR_FO_PRS_SecOCProtocol, AUTOSAR_FO_PRS_E2EProtocol
- **Implements:**
- **ARXML:**