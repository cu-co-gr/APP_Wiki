---
title: "Cryptography"
slug: "exp-pd-cryptography"
doc_source: "AUTOSAR_AP_EXP_PlatformDesign"
doc_version: "R25-11"
doc_type: "EXP"
page_range: "80-82"
section_ids: ["15", "15.1", "15.2", "15.3"]
cluster: "PlatformDesign"
tags: ["Cryptography", "ara::crypto", "ara::crypto::x509", "HSM", "TEE", "TPM", "CryptoAPI", "CryptoServiceManager", "CryptoDriver", "X.509", "CRL", "OCSP", "CMP", "key-management", "TLS", "SecOC", "IAM"]
related: ["exp-pd-identity-access-management", "exp-pd-architecture-overview", "exp-pd-safety"]
depends_on: []
implements: []
arxml_refs: []
uml_artifacts: [{"figure": "Figure 15.1", "description": "Crypto Stack - Reference Architecture", "extraction_method": "pending_vision"}, {"figure": "Figure 15.2", "description": "CKI Key Management Interactions", "extraction_method": "pending_vision"}]
status: "extracted"
extraction_date: "2026-02-28"
confidence: "high"
notes: ""
---

# Cryptography

## Purpose
The Cryptography (Crypto) Functional Cluster provides a standardised API for common cryptographic operations and secure key management on the AUTOSAR Adaptive Platform. It supports dynamic key generation, crypto job processing at runtime, and data stream operations. The API is designed to encapsulate security-sensitive operations in a separate, potentially hardware-backed component (HSM, TEE, TPM), shielding keys and security decisions from the application layer.

## Scope & Boundaries
Covers the Crypto API overview (§15), the security architecture and reference architecture of the Crypto Stack (§15.1), the key management architecture (§15.2), and remarks on API extension (§15.3). Does not cover the implementation of cryptographic algorithms — those are provided by the Crypto Driver (which may be a hardware accelerator or software library). X.509 certificate management (CMP, namespace `ara::crypto::x509`) is also introduced here.

## Key Concepts
| Term | Definition |
|------|------------|
| **Crypto FC** | Functional Cluster providing cryptographic operations and key management to applications and other FCs |
| **CryptoAPI** | The standardised interface exposed by FC Crypto to applications and other FCs |
| **Crypto Stack** | The layered software stack: application → CryptoAPI → Crypto Service Manager → Crypto Driver |
| **Crypto Service Manager** | Optional central unit coordinating platform-level tasks (access control, certificate storage) across applications; handles offloading to Crypto Driver |
| **Crypto Driver** | Lower-level component implementing crypto operations; may be an HSM, TEE, or software library |
| **HSM** | Hardware Security Module — hardware that implements crypto operations and shields managed keys |
| **TEE** | Trusted Execution Environment — isolated execution environment for security-sensitive code |
| **TPM** | Trusted Platform Module — hardware for key storage and integrity attestation |
| **Key usage policy** | Constraints on how a key can be used (e.g., decrypt-only, sign-only); enforced by the Crypto Stack |
| **CMP** | Certificate Management Provider — `ara::crypto::x509` component managing X.509 certificates, CRLs, and OCSP |
| **X.509** | Standard for PKI certificates used in TLS, SecOC, code signing, etc. |
| **CRL** | Certificate Revocation List — list of revoked certificates; managed by CMP |
| **OCSP** | Online Certificate Status Protocol — real-time certificate status check; CMP prepares requests and parses responses |
| **CKI** | Crypto Key Interface — the key management interface within the Crypto Stack |
| **Provisioning key** | A trusted key used to introduce new keys into the system in a trusted fashion |
| **Key update / revocation** | Well-defined, authorised operations for modifying keys despite possible application compromise |

## Architecture
Figure 15.1 (pending vision extraction) shows the Crypto Stack reference architecture:

```
Applications (AUTOSAR AP, native, hybrid)
        |
   AUTOSAR AP CryptoStack API
        |
  [Crypto Service Manager]  ← platform-level: access control, cert storage
        |
   [Crypto Driver]          ← HSM / TEE / software crypto library
```

The Crypto API is the top-level interface. Applications and other FCs link against it. The implementation may:
1. Use a **Crypto Service Manager** to coordinate platform-level tasks (access control, certificate storage) consistently across all applications
2. Use the Crypto Service Manager to offload operations to a **Crypto Driver** (HSM) — the expected typical strategy

The Crypto Driver may implement the complete set of key management and crypto functions to:
- Accelerate crypto operations in hardware
- Shield managed keys from malicious applications (keys never leave the HSM)

Figure 15.2 (pending vision extraction) shows the CKI Key Management Interactions.

X.509 Certificate Management Provider (CMP) is in namespace **`ara::crypto::x509`** and is responsible for:
- X.509 certificate parsing and verification
- Authentic certificate storage and local searching by attributes
- Storage, management, and processing of CRLs and Delta CRLs
- OCSP request preparation and response parsing

## Requirements
| Req ID | Requirement | Rationale |
|--------|-------------|-----------|
| — | Crypto API must support dynamic key generation and crypto jobs at runtime | Applications may need to generate ephemeral keys for session-level security |
| — | Crypto API must support operating on data streams | Enables processing of large data (e.g., TLS record layer) without full buffering |
| — | Keys may be stored internally in the crypto backend or externally imported on demand | Reduces storage requirements while maintaining flexibility |
| — | API must support encapsulation of security-sensitive operations in a separate component (HSM) | Keys should never be exposed to the application layer |
| — | Application access to keys must be constrainable (e.g., decrypt-only, per IAM policy) | Least-privilege key access; limits damage from a compromised application |
| — | CMP must manage X.509 certificates, CRLs, and OCSP | PKI management is required for TLS, SecOC, code signing |

## API / Interface
| Element | Kind | Description |
|---------|------|-------------|
| `ara::crypto` | C++ namespace | Top-level namespace for all Crypto APIs |
| `ara::crypto::x509` (CMP) | C++ namespace | X.509 Certificate Management Provider |
| Crypto operations API | C++ interface | Encryption, decryption, signing, MAC computation, hash, key exchange |
| Key management API | C++ interface | Key generation, import, export (encrypted handles only), key update, revocation |
| Certificate handling API | C++ interface | Certificate parsing, verification, storage, CRL/OCSP management |

## Behavior & Constraints

### Key Storage Options
- **Internal storage**: Keys stored inside the crypto backend (HSM) — most secure; keys never leave hardware
- **External storage**: Keys stored externally, imported on demand — reduces storage requirements

### Key Usage Constraints
- Keys can be constrained to particular usages: e.g., **decrypt-only**, **sign-only**
- Key availability can be limited to **individual applications** as reported by IAM
- This ensures that even if an application is compromised, it cannot misuse keys it holds

### Session Key Protection
- The API supports protecting **session keys** and **intermediate secrets** when processing protocols such as TLS and SecOC
- This allows these protocols to be implemented securely without exposing intermediate state to the application

### Key Management Architecture (§15.2)
Keys and associated data are managed in **end-to-end protected form**. Two key introduction pathways:
1. **Trusted introduction**: via an existing provisioning key; end-to-end protected from the key authority
2. **Untrusted introduction**: local key generation (without a provisioning key chain)

Applications cannot modify keys except via well-defined, **authorised requests** (key update, revocation). Assuming an appropriately secured crypto backend/driver, the application layer has no direct access to raw key material.

### API Extension (§15.3)
New usage patterns that require new or modified permission/policy validation logic should be tied to **new key usage policy flags** (not ad-hoc access checks). For example, alternative provisioning keys with different ownership/permission requirements introduce a new key usage policy flag and enforce the new logic in all key management operations involving those keys. This keeps the policy model extensible without breaking existing implementations.

## Rationale & Design Notes
The decision to define only the **high-level Crypto Stack API** (not the internal implementation) gives AP implementors freedom to choose their cryptographic backend (software library, HSM, TEE) while ensuring applications always see a consistent, portable API. This is consistent with AP's general strategy of profiling existing standards rather than dictating implementations.

The layered architecture (API → Crypto Service Manager → Crypto Driver) is designed so that the **Crypto Service Manager** can serve as a single point for platform-level concerns (access control, certificate storage) that would otherwise need to be duplicated in every application. The Crypto Driver abstraction ensures that hardware acceleration is transparently exploitable without application code changes.

Key usage policies are a critical safety/security feature: in a multi-application environment, a key used for one purpose (e.g., authenticating firmware updates) must never be misused for another purpose (e.g., decrypting application data). Policy flags enforce this at the API level, independently of how the application is coded.

## Implementation Notes for C++
- Crypto operations are in namespace `ara::crypto`.
- X.509 certificate management is in `ara::crypto::x509`.
- Applications should use **encrypted key handles** rather than raw key material wherever possible.
- Asynchronous crypto job submission (via ara::core::Future) is the recommended pattern for long-running operations that should not block the application.

## Open Points / TBDs
Not specified in source.

## Cross-References
- **Source:** AUTOSAR_AP_EXP_PlatformDesign R25-11, §15
- **Related specs:**
  - AUTOSAR_AP_SWS_Cryptography — normative Crypto specification
  - AUTOSAR_AP_EXP_IdentityAndAccessManagement [10] — IAM reports key availability per application
  - AUTOSAR_FO_PRS_E2EProtocol [14] — SecOC uses Crypto for authentication
- **Implements:** N/A
- **ARXML:** N/A
