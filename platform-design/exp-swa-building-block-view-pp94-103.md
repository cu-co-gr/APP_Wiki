---
title: "Building Block View — Cryptography Context Interfaces"
slug: "exp-swa-building-block-view-pp94-103"
doc_source: "AUTOSAR_AP_EXP_SWArchitecture"
doc_version: "R25-11"
doc_type: "EXP"
page_range: "94-103"
section_ids: ["9"]
cluster: "PlatformDesign"
tags: ["Cryptography", "CryptoContext", "StreamCipherCtx", "BlockCipherCtx", "EncryptorPrivateCtx", "DecryptorPrivateCtx", "SymmetricBlockCipherCtx", "BlockService", "CryptoService", "ExtensionService", "KeyEncapsulatorPublicCtx", "KeyDecapsulatorPrivateCtx", "SymmetricKeyWrapperCtx", "RandomGeneratorCtx", "KeyDerivationFunctionCtx"]
related: ["exp-swa-building-block-view-pp84-93", "exp-swa-building-block-view-pp104-113"]
depends_on: []
implements: []
arxml_refs: []
uml_artifacts:
  - figure: "Figure 9.57 BlockService and CryptoContext Interfaces"
    extraction_method: "pending_vision"
  - figure: "Figure 9.58 CryptoService and CryptoContext Interfaces"
    extraction_method: "pending_vision"
  - figure: "Figure 9.59 DigestService and CryptoContext Interfaces (AuthCipher, Hash, MAC)"
    extraction_method: "pending_vision"
  - figure: "Figure 9.60 ExtensionService and CryptoContext Interfaces (1 of 2)"
    extraction_method: "pending_vision"
status: "extracted"
extraction_date: "2026-02-28"
confidence: "high"
notes: ""
---

# Building Block View — Cryptography Context Interfaces

## Purpose
This chunk covers the full set of Cryptography context interfaces: the extension service meta-information interfaces (BlockService, CryptoService, DigestService, ExtensionService, SignatureService), and the concrete crypto context implementations for stream ciphers, block ciphers, asymmetric encryption/decryption, authenticated ciphers, hash functions, MAC, key encapsulation/decapsulation, key wrapping, random number generation, and key derivation.

## Scope & Boundaries
**Covers:** §9.5.1.1.3 Cryptography context interfaces (BlockService, StreamCipherCtx, CryptoService, EncryptorPrivateCtx, DecryptorPrivateCtx, SymmetricBlockCipherCtx, DigestService, AuthCipherCtx, HashFunctionCtx, MessageAuthnCodeCtx, ExtensionService, KeyEncapsulatorPublicCtx, KeyDecapsulatorPrivateCtx, SymmetricKeyWrapperCtx, RandomGeneratorCtx, KeyDerivationFunctionCtx — starts here).

**Does NOT cover:** KeyAgreementPrivateCtx, MsgRecoveryPublicCtx, SigEncodePrivateCtx, SignerPrivateCtx, VerifierPublicCtx — those continue in [[exp-swa-building-block-view-pp104-113]].

## Key Concepts
| Term | Definition |
|------|------------|
| **BlockService** | Extension meta-information service for block cipher contexts — provides IV/nonce size information. |
| **CryptoService** | Extension meta-information service for cryptographic contexts — provides block size and max input/output sizes. |
| **DigestService** | Extension meta-information service for digest-producing contexts — provides digest size and state flags. |
| **ExtensionService** | Basic meta-information service for all contexts — provides key length constraints and availability info. |
| **StreamCipherCtx** | Generalized stream cipher context covering all modes of operation. |
| **SymmetricBlockCipherCtx** | Interface of a symmetric block cipher context with padding. |
| **AuthCipherCtx** | Generalized authenticated cipher context (e.g., AES-GCM). |
| **HashFunctionCtx** | Hash function interface (e.g., SHA-256). |
| **MessageAuthnCodeCtx** | Keyed MAC/HMAC context interface. |
| **KeyEncapsulatorPublicCtx** | Asymmetric key encapsulation mechanism (KEM) public key context. |
| **KeyDecapsulatorPrivateCtx** | Asymmetric key decapsulation mechanism (KEM) private key context. |
| **SymmetricKeyWrapperCtx** | Symmetric key wrap/unwrap algorithm context (e.g., AES Key Wrap per RFC 3394/5649). |
| **RandomGeneratorCtx** | Random number generator context. |
| **KeyDerivationFunctionCtx** | Key derivation function context (e.g., HKDF, PBKDF2). |

## Architecture
The Cryptography API follows a factory/context pattern. The `CryptoProvider` factory creates context objects of the appropriate type. Each context is stateful and follows an init-use-reset lifecycle. Extension service interfaces (BlockService, CryptoService, DigestService, ExtensionService, SignatureService) provide meta-information about the algorithm loaded into a context, accessible via `GetBlockService()`, `GetCryptoService()`, `GetDigestService()`, etc.

## Requirements
Not specified in source.

## API / Interface

### BlockService (aapAPI, aapNativeInterface)
Extension meta-information service for block cipher contexts.
| Operation | Description |
|-----------|-------------|
| `GetActualIvBitLength()` | Get actual bit-length of initialization vector loaded to the context. |
| `GetBlockSize()` | Get block (or internal buffer) size of the base algorithm. |
| `GetIvSize()` | Get default expected size of the initialization vector or nonce. |
| `IsValidIvSize()` | Verify validity of specific initialization vector length. |

### StreamCipherCtx (aapAPI, aapNativeInterface)
Generalized stream cipher context covering all modes of operation.
| Operation | Description |
|-----------|-------------|
| `CountBytesInCache()` | Count number of bytes kept in the context cache. |
| `EstimateMaxInputSize()` | Estimate maximal number of input bytes processable without output buffer overflow. |
| `EstimateRequiredCapacity()` | Estimate minimal required output buffer capacity for a given input. |
| `FinishBytes()` | Process the final part of message (possibly not aligned to block-size boundary). |
| `GetBlockService()` | Get the BlockService instance. |
| `GetTransformation()` | Get transformation configured for this context (Encrypt or Decrypt). |
| `IsBytewiseMode()` | Check if operation mode supports byte-wise processing. |
| `IsSeekableMode()` | Check if seek operation is supported in the current mode. |
| `ProcessBlocks()` | Process initial parts of message aligned to block-size boundary. |
| `ProcessBytes()` | Process a non-final part of message (not aligned to block-size boundary). |
| `Reset()` | Clear the crypto context. |
| `Seek()` | Set position of the next byte within the stream encryption/decryption gamma. |
| `SetKey()` | Set (deploy) a key to the stream cipher algorithm context. |
| `Start()` | Initialize the context for new data stream processing or generation. |

### CryptoService (aapAPI, aapNativeInterface)
Extension meta-information service for cryptographic contexts.
| Operation | Description |
|-----------|-------------|
| `GetBlockSize()` | Get block (or internal buffer) size of the base algorithm. |
| `GetMaxInputSize()` | Get maximum expected size of the input data block. |
| `GetMaxOutputSize()` | Get maximum possible size of the output data block. |

### EncryptorPrivateCtx (aapAPI, aapNativeInterface)
Asymmetric encryption private key context interface.
| Operation | Description |
|-----------|-------------|
| `GetCryptoService()` | Get the CryptoService instance. |
| `ProcessBlock()` | Encrypt an input block according to the encryptor configuration. |
| `Reset()` | Clear the crypto context. |
| `SetKey()` | Set (deploy) a key to the decryptor private algorithm context. |

### DecryptorPrivateCtx (aapAPI, aapNativeInterface)
Asymmetric decryption private key context interface.
| Operation | Description |
|-----------|-------------|
| `GetCryptoService()` | Get the CryptoService instance. |
| `ProcessBlock()` | Decrypt an input block according to the decryptor configuration. |
| `Reset()` | Clear the crypto context. |
| `SetKey()` | Set (deploy) a key to the decryptor private algorithm context. |

### SymmetricBlockCipherCtx (aapAPI, aapNativeInterface)
Interface of a symmetric block cipher context with padding.
| Operation | Description |
|-----------|-------------|
| `GetCryptoService()` | Get the CryptoService instance. |
| `GetTransformation()` | Get the kind of transformation configured (Encrypt or Decrypt). |
| `ProcessBlock()` | Process (encrypt/decrypt) an input block. |
| `ProcessBlocks()` | Process (encrypt/decrypt) input blocks. |
| `Reset()` | Clear the crypto context. |
| `SetKey()` | Set (deploy) a key to the symmetric algorithm context. |

### DigestService (aapAPI, aapNativeInterface)
Extension meta-information service for digest-producing contexts.
| Operation | Description |
|-----------|-------------|
| `Compare()` | Compare the calculated digest against an expected value. |
| `GetDigestSize()` | Get the output digest size. |
| `IsFinished()` | Check current status of the stream processing (finished or not). |
| `IsStarted()` | Check current status of the stream processing (started or not). |

### AuthCipherCtx (aapAPI, aapNativeInterface)
Generalized authenticated cipher context (e.g., AES-GCM, ChaCha20-Poly1305).
| Operation | Description |
|-----------|-------------|
| `Check()` | Check the calculated digest against an expected signature object. |
| `GetDigest()` | Retrieve the calculated digest. |
| `GetDigestService()` | Get the DigestService instance. |
| `GetMaxAssociatedDataSize()` | Get maximal supported size of associated public data. |
| `GetTransformation()` | Get transformation configured (Encrypt or Decrypt). |
| `ProcessConfidentialData()` | Process confidential data and return the result. |
| `Reset()` | Clear the crypto context. |
| `SetKey()` | Set (deploy) a key to the authenticated cipher symmetric algorithm context. |
| `Start()` | Initialize context for new data processing or generation. |
| `UpdateAssociatedData()` | Update the digest calculation by the specified (associated) data. |

### HashFunctionCtx (aapAPI, aapNativeInterface)
Hash function interface.
| Operation | Description |
|-----------|-------------|
| `Finish()` | Finish the digest calculation and optionally produce the "signature" object. |
| `GetDigest()` | Get requested part of calculated digest. |
| `GetDigestService()` | Get the DigestService instance. |
| `Start()` | Initialize context for new data stream processing or generation. |
| `Update()` | Update the digest calculation context by a new part of the message. |

### MessageAuthnCodeCtx (aapAPI, aapNativeInterface)
Keyed message authentication code context interface (MAC/HMAC).
| Operation | Description |
|-----------|-------------|
| `Check()` | Check the calculated digest against an expected "signature" object. |
| `Finish()` | Finish the digest calculation and optionally produce the "signature" object. |
| `GetDigest()` | Get requested part of calculated digest to existing memory buffer. |
| `GetDigestService()` | Get the DigestService instance. |
| `Reset()` | Clear the crypto context. |
| `SetKey()` | Set (deploy) a key to the message authentication code algorithm context. |
| `Start()` | Initialize context for new data stream processing or generation. |
| `Update()` | Update the digest calculation context by a new part of the message. |

### ExtensionService (aapAPI, aapNativeInterface)
Basic meta-information service for all contexts.
| Operation | Description |
|-----------|-------------|
| `GetActualKeyBitLength()` | Get actual bit-length of a key loaded to the context. |
| `GetActualKeyCOUID()` | Get the CryptoObjectUid of the key deployed to the context. |
| `GetAllowedUsage()` | Get allowed usages of this context (according to key object attributes loaded to this context). |
| `GetMaxKeyBitLength()` | Get maximum supported key length in bits. |
| `GetMinKeyBitLength()` | Get minimal supported key length in bits. |
| `IsKeyAvailable()` | Check if a key has been set to this context. |
| `IsKeyBitLengthSupported()` | Verify if the specific key length is supported by the context. |

### KeyEncapsulatorPublicCtx (aapAPI, aapNativeInterface)
Asymmetric key encapsulation mechanism (KEM) public key context.
| Operation | Description |
|-----------|-------------|
| `AddKeyingData()` | Add the content to be encapsulated (payload) per RFC 5990 ("keying data"). |
| `Encapsulate()` | Encapsulate the last set keying-data. |
| `GetEncapsulatedSize()` | Get fixed size of the encapsulated data block. |
| `GetExtensionService()` | Get the ExtensionService instance. |
| `GetKekEntropy()` | Get entropy (bit-length) of the key encryption key (KEK) material. |
| `Reset()` | Clear the crypto context. |
| `SetKey()` | Set (deploy) a key to the key encapsulator public algorithm context. |

### KeyDecapsulatorPrivateCtx (aapAPI, aapNativeInterface)
Asymmetric key decapsulation mechanism (KEM) private key context.
| Operation | Description |
|-----------|-------------|
| `DecapsulateKey()` | Decapsulate the keying data for subsequent processing (e.g., secure communication). |
| `DecapsulateSeed()` | Decapsulate key material. |
| `GetEncapsulatedSize()` | Get fixed size of the encapsulated data block. |
| `GetExtensionService()` | Get the ExtensionService instance. |
| `GetKekEntropy()` | Get entropy (bit-length) of the KEK material. |
| `Reset()` | Clear the crypto context. |
| `SetKey()` | Set (deploy) a key to the key decapsulator private algorithm context. |

### SymmetricKeyWrapperCtx (aapAPI, aapNativeInterface)
Symmetric key wrap algorithm context (AES compatible with RFC 3394 or RFC 5649).
| Operation | Description |
|-----------|-------------|
| `CalculateWrappedKeySize()` | Calculate size of wrapped key in bytes from original key length in bits. |
| `GetExtensionService()` | Get the ExtensionService instance. |
| `GetMaxTargetKeyLength()` | Get maximum length of target key supported by the implementation. |
| `GetTargetKeyGranularity()` | Get expected granularity of the target key (block size). |
| `Reset()` | Clear the crypto context. |
| `SetKey()` | Set (deploy) a key to the symmetric key wrapper algorithm context. |
| `UnwrapConcreteKey()` | Execute "key unwrap" for the provided BLOB and produce a key object of the expected type. |
| `UnwrapKey()` | Execute "key unwrap" for the provided BLOB and produce a key object. |
| `UnwrapSeed()` | Execute "key unwrap" for the provided BLOB and produce a SecretSeed object. |
| `WrapKeyMaterial()` | Execute "key wrap" for the provided key material. |

### RandomGeneratorCtx (aapAPI, aapNativeInterface)
Interface of a random number generator context.
| Operation | Description |
|-----------|-------------|
| `AddEntropy()` | Update internal state of the RNG by mixing with provided additional entropy. |
| `Generate()` | Return an allocated buffer with a generated random sequence of the requested size. |
| `GetExtensionService()` | Get the ExtensionService instance. |
| `Seed()` | Set the internal state of the RNG using the provided seed. |
| `SetKey()` | Set the internal state of the RNG using the provided seed. |

### KeyDerivationFunctionCtx (aapAPI, aapNativeInterface) — partial
Key derivation function interface (continues in next chunk).
| Operation | Description |
|-----------|-------------|
| `AddSalt()` | Add a salt value stored in a non-secret memory region. |
| `AddSecretSalt()` | Add a secret salt value stored in a SecretSeed object. |
| `ConfigIterations()` | Configure the number of iterations to be applied by default. |
| `DeriveKey()` | Derive a symmetric key from the provided key material and context configuration. |
| `DeriveSeed()` | Derive key material (secret seed) from the provided "master" key material and context configuration. |
| `GetExtensionService()` | Get the ExtensionService instance. |
| `GetKeyIdSize()` | Get the fixed size of the target key ID required by the diversification algorithm. |
| `GetTargetAlgId()` | Get the symmetric algorithm ID of the target key. |
| `GetTargetAllowedUsage()` | Get allowed key usage of target key. |
| `GetTargetKeyBitLength()` | Get the bit-length of target (diversified) keys. |
| `Init()` | Initialize context by setting at least the target key ID. |
| `Reset()` | Clear the crypto context. |
| `SetSourceKeyMaterial()` | Set (deploy) key-material to the key derivation algorithm context. |

## Behavior & Constraints
- Crypto contexts must be initialized (`SetKey()` and/or `Start()`) before processing operations can be called; `IsInitialized()` on the base `CryptoContext` interface reports readiness.
- `Reset()` clears context for reuse — key must be reloaded with `SetKey()` after Reset if a new operation sequence begins.
- `AuthCipherCtx::UpdateAssociatedData()` must be called before `ProcessConfidentialData()` for AEAD algorithms; order is enforced by the context state machine.
- `HashFunctionCtx` / `MessageAuthnCodeCtx`: `Start()` → `Update()` (multiple) → `Finish()` → `GetDigest()` is the expected sequence.
- `RandomGeneratorCtx::Seed()` and `SetKey()` serve the same purpose (set RNG state) — both operations are provided for flexibility.
- `SymmetricKeyWrapperCtx` compatibility note: for AES, should be compatible with RFC 3394 or RFC 5649.

## Rationale & Design Notes
The extension service pattern (BlockService, CryptoService, DigestService, ExtensionService, SignatureService) separates meta-information access from operational functions. This allows the platform to provide algorithm-specific information (IV sizes, digest sizes, key length constraints) in a type-safe way without forcing every context interface to carry all possible meta-information. The pattern uses `GetXxxService()` factory methods on each context to retrieve the appropriate meta-information service for that context type.

The KEM (Key Encapsulation Mechanism) interfaces (`KeyEncapsulatorPublicCtx` / `KeyDecapsulatorPrivateCtx`) reflect the post-quantum cryptography preparation: KEM is the key exchange mechanism used in algorithms like Kyber/ML-KEM that are intended to replace classical Diffie-Hellman key exchange in a post-quantum world.

`SymmetricKeyWrapperCtx` exists to address key transfer between HSM slots and application-level key storage — a key wrapped with AES Key Wrap can be stored in non-secure memory and later unwrapped inside the HSM, maintaining key confidentiality throughout.

## Implementation Notes for C++
- All context operations return `ara::core::Result<T>` — always check for errors before using the returned value.
- `StreamCipherCtx::ProcessBlocks()` handles block-aligned data efficiently; `ProcessBytes()` handles non-aligned data with internal buffering; `FinishBytes()` processes the final partial block.
- `HashFunctionCtx::Finish()` produces a signature object if requested — this is the output of a hash, usable as input to a `VerifierPublicCtx` or MAC comparison.
- `RandomGeneratorCtx::Generate()` allocates the output buffer — the caller receives ownership and is responsible for deallocation.

## Open Points / TBDs
Not specified in source.

## Cross-References
- **Source:** AUTOSAR_AP_EXP_SWArchitecture R25-11, §9.5.1.1.3 (pp. 94–103)
- **Related specs:** AUTOSAR_AP_SWS_CommunicationManagement (SecOC, TLS), AUTOSAR_FO_PRS_SecOCProtocol
- **Implements:**
- **ARXML:**