---
title: "Building Block View — Cryptography X.509, IDS Manager, Firewall"
slug: "exp-swa-building-block-view-pp114-123"
doc_source: "AUTOSAR_AP_EXP_SWArchitecture"
doc_version: "R25-11"
doc_type: "EXP"
page_range: "114-123"
section_ids: ["9"]
cluster: "PlatformDesign"
tags: ["Cryptography", "X509Provider", "X509CustomExtensionsParser", "Certificate", "CertSignRequest", "X509DN", "X509Extensions", "OCSP", "CRL", "Intrusion-Detection-System-Manager", "IDSM", "EventReporter", "ReportingModeProvider", "TimestampProvider", "ContextDataProvider", "QualifiedEventsReceiver", "Firewall", "FirewallStateSwitchInterface", "security-events"]
related: ["exp-swa-building-block-view-pp104-113", "exp-swa-building-block-view-pp124-133"]
depends_on: []
implements: []
arxml_refs: []
uml_artifacts:
  - figure: "Figure 9.66 X.509 Certificate Handling Interfaces"
    extraction_method: "pending_vision"
  - figure: "Figure 9.67 X.509 Certificate Object Interfaces"
    extraction_method: "pending_vision"
  - figure: "Figure 9.68 Taxonomy of X.509 Certificate Object Interfaces"
    extraction_method: "pending_vision"
  - figure: "Figure 9.69 Users of the Cryptography interfaces"
    extraction_method: "pending_vision"
  - figure: "Figure 9.72 Interfaces for reporting security events"
    extraction_method: "pending_vision"
  - figure: "Figure 9.73 Interfaces for providing additional data for security events"
    extraction_method: "pending_vision"
  - figure: "Figure 9.74 Interface for receiving notifications about qualified security events"
    extraction_method: "pending_vision"
status: "extracted"
extraction_date: "2026-02-28"
confidence: "high"
notes: "Cryptography required/provided interfaces also in this chunk (pp. 119-121). IDSM provided interfaces table appears at start of next chunk."
---

# Building Block View — Cryptography X.509, IDS Manager, Firewall

## Purpose
This chunk covers the complete X.509 certificate handling interfaces (X509Provider, X509CustomExtensionsParser, Certificate, CertSignRequest, X509DN, X509Extensions, X509PublicKeyInfo, OcspRequest, OcspResponse), Cryptography's provided/required interfaces, and the Intrusion Detection System Manager Functional Cluster in detail including all defined interfaces (EventReporter, ReportingModeProvider, TimestampProvider, ContextDataProvider, QualifiedEventsReceiver). The Firewall Functional Cluster introduction and its FirewallStateSwitchInterface are also covered.

## Scope & Boundaries
**Covers:** §9.5.1.1.6 X.509 complete, §9.5.1.2–§9.5.1.3 Cryptography provided/required, §9.5.2 Intrusion Detection System Manager (all defined interfaces §9.5.2.1.1–§9.5.2.1.3), §9.5.3 Firewall (defined interfaces, required interfaces introduction).

**Does NOT cover:** Firewall required interfaces table, Safety category Functional Clusters — those begin in [[exp-swa-building-block-view-pp124-133]].

## Key Concepts
| Term | Definition |
|------|------------|
| **X509Provider** | Cryptography interface supporting X.509 certificate operations with volatile and persistent storage. |
| **X509CustomExtensionsParser** | Callback interface for application-provided parsing of custom X.509 certificate extensions. |
| **Certificate** | X.509 Certificate interface providing access to certificate fields and verification. |
| **CertSignRequest** | Certificate Signing Request (CSR) object interface. |
| **Intrusion Detection System Manager (IDSM)** | AP Functional Cluster for reporting, enriching, and propagating security events. |
| **EventReporter** | Interface used by platform components and applications to report security events to IDSM. |
| **ReportingModeProvider** | Interface to configure the reporting mode for each event type at the IDSM. |
| **TimestampProvider** | Callback interface for applications to provide custom timestamps for security events. |
| **ContextDataProvider** | Callback interface for applications to modify context data of security events. |
| **QualifiedEventsReceiver** | Callback interface for applications to receive qualified security event notifications from IDSM. |
| **Firewall** | AP Functional Cluster responsible for filtering network traffic based on Manifest-configured rules. |
| **FirewallStateSwitchInterface** | Interface allowing applications to switch the firewall state (e.g., driving/parking/diagnostic mode). |

## Architecture

### Intrusion Detection System Manager (§9.5.2)
| Property | Value |
|----------|-------|
| Name | Intrusion Detection System Manager |
| ShortName | idsm |
| Category | Security |
| Daemon-based | Yes |

**Responsibilities:** Provides functionality to report security events. Security events can be enriched with timestamps, context data, and then propagated as qualified events.

### Firewall (§9.5.3)
| Property | Value |
|----------|-------|
| Name | Firewall |
| ShortName | fw |
| Category | Security |
| Daemon-based | Yes |

**Responsibilities:** Responsible for filtering network traffic based on firewall rules to protect the system from malicious messages. Parses firewall rules from the Manifest and configures the underlying firewall engine. The firewall engine can be realized in different ways (e.g., at TCP/IP stack level or closer to hardware — implementation detail). Supports handling of different modes (driving, parking, diagnostic session) by enabling/disabling firewall rules based on active mode. Reports blocked message security events to Intrusion Detection System Manager.

## Requirements
Not specified in source.

## API / Interface

### X.509 — X509Provider (full, aapAPI, aapNativeInterface)
X.509 Provider interface supporting volatile (session) and persistent internal storage.

| Operation | Description |
|-----------|-------------|
| `BuildDn()` | Create completed X.500 Distinguished Name structure from string representation. |
| `CheckCertStatus()` | Check certificate status by directly provided OCSP response. |
| `CheckCertStatusOnline()` | Check certificate status via On-line Certificate Status Protocol (OCSP). |
| `CleanupVolatileStorage()` | Clean up the volatile certificates storage. |
| `CountCertsInChain()` | Count number of certificates in a serialized certificate chain BLOB. |
| `CreateCertSignRequest()` | Create certification request for a private key loaded to the context. |
| `CreateEmptyDn()` | Create an empty X.500 Distinguished Name (DN) structure. |
| `CreateEmptyExtensions()` | Create an empty X.509 Extensions structure. |
| `CreateOcspRequest()` | Create OCSP request for specified certificate(s). |
| `DecodeDn()` | Decode X.500 Distinguished Name structure from provided serialized format. |
| `FindCertByDn()` | Find a certificate by the subject and issuer Distinguished Names (DN). |
| `FindCertByKeyIds()` | Find a certificate by its SKID & AKID. |
| `FindCertBySn()` | Find a certificate by its serial number and issuer DN. |
| `Import()` | Import the certificate to volatile or persistent storage. |
| `ImportCrl()` | Import Certificate Revocation List (CRL) or Delta CRL from a memory BLOB. |
| `LoadCertificate()` | Load a certificate from the persistent certificate storage. |
| `ParseCert()` | Parse a serialized representation of the certificate and create its instance. |
| `ParseCertChain()` | Parse a serialized representation of the certificate chain and create their instances. |
| `ParseCertSignRequest()` | Parse a certificate signing request (CSR) provided by the user. |
| `ParseCustomCertExtensions()` | Parse the custom X.509 extensions. |
| `ParseOcspResponse()` | Parse serialized OCSP response and create corresponding interface instance. |
| `Remove()` | Remove specified certificate from storage (volatile or persistent) and destroy it. |
| `SendRequest()` | Send prepared certificate request to CA and save it to volatile or persistent storage. |
| `SetAsRootOfTrust()` | Set specified CA certificate as a "root of trust". |
| `SetPendingStatus()` | Set the "pending" status associated to the CSR (already sent to CA). |
| `UpdateCrlOnline()` | Get Certificate Revocation List (CRL) or Delta CRL via online connection. |
| `VerifyCert()` | Verify status of provided certificate by locally stored CA certificates and CRLs only. |
| `VerifyCertChain()` | Verify status of provided certification chain by locally stored CA certificates and CRLs only. |

### X.509 — X509CustomExtensionsParser (aapAPI, aapNativeInterface)
Callback interface implemented by an application for custom X.509 extension parsing.
| Operation | Description |
|-----------|-------------|
| `OnBitString()` | Called when a bit string is encountered. |
| `OnBool()` | Called when a boolean is encountered. |
| `OnGeneralizedTime()` | Called when a generalized time is encountered. |
| `OnIa5String()` | Called when an IA5 string is encountered. |
| `OnInteger()` | Called when an integer is encountered. |
| `OnNull()` | Called when a NULL is encountered. |
| `OnOctetString()` | Called when an octet string is encountered. |
| `OnOid()` | Called when an OID is encountered. |
| `OnParsingEnd()` | Called when parsing is completed. |
| `OnPrintableString()` | Called when a printable string is encountered. |
| `OnSequenceEnd()` / `OnSequenceStart()` | Called when a sequence ends/starts. |
| `OnSetEnd()` / `OnSetStart()` | Called when a set ends/starts. |
| `OnUtcTime()` | Called when a UTC time is encountered. |
| `OnUtf8String()` | Called when a UTF-8 string is encountered. |

### X.509 Certificate Object Interfaces

X.509 object taxonomy (Figure 9.68):
```
Serializable
  └── X509Object
        ├── X509PublicKeyInfo
        ├── OcspRequest
        ├── OcspResponse
        ├── X509DN
        ├── X509Extensions
        └── BasicCertInfo
              ├── Certificate (also aapPortInterface)
              └── CertSignRequest
```

**Certificate** (aapAPI, aapPortInterface)
| Operation | Description |
|-----------|-------------|
| `AuthorityKeyId()` | Get the DER-encoded Authority Key Identifier. |
| `EndTime()` | Get the NotAfter of the certificate. |
| `GetFingerprint()` | Calculate a fingerprint from the whole certificate. |
| `GetStatus()` | Return last verification status of the certificate. |
| `IsRoot()` | Check whether this certificate belongs to a root CA. |
| `IssuerDn()` | Get the issuer certificate DN. |
| `SerialNumber()` | Get the serial number of this certificate. |
| `StartTime()` | Get the NotBefore of the certificate. |
| `SubjectKeyId()` | Get the DER-encoded Subject Key Identifier. |
| `VerifyMe()` | Verify signature of the certificate. |
| `X509Version()` | Get the X.509 version of this certificate object. |

**CertSignRequest** (aapAPI, aapNativeInterface)
| Operation | Description |
|-----------|-------------|
| `ExportASN1CertSignRequest()` | Export this CSR in DER-encoded ASN.1 format. |
| `GetSignature()` | Return signature object of the request. |
| `Verify()` | Verify self-signed signature of the certificate request. |
| `Version()` | Return format version of the certificate request. |

**X509Extensions** (aapAPI, aapNativeInterface)
| Operation | Description |
|-----------|-------------|
| `Count()` | Count number of elements in the sequence. |

**X509DN** (aapAPI, aapNativeInterface)
| Operation | Description |
|-----------|-------------|
| `GetAttribute()` | Get a DN attribute. |
| `GetDnString()` | Get the whole Distinguished Name (DN) as a single string. |
| `SetAttribute()` | Set a DN attribute. |
| `SetDn()` | Set whole Distinguished Name from a single string. |

**X509PublicKeyInfo** (aapAPI, aapNativeInterface)
| Operation | Description |
|-----------|-------------|
| `GetAlgorithmId()` | Get the CryptoPrimitiveId instance of this class. |
| `GetPublicKey()` | Get public key object of the subject. |
| `GetRequiredHashAlgId()` | Get an ID of hash algorithm required by current signature algorithm. |
| `GetRequiredHashSize()` | Get the hash size required by current signature algorithm. |
| `GetSignatureSize()` | Get size of the signature value produced and required by the current algorithm. |
| `IsSameKey()` | Verify the sameness of the provided and kept public keys. |

**OcspRequest** / **OcspResponse** (aapAPI, aapNativeInterface)
| Operation | Description |
|-----------|-------------|
| `Version()` | Get version of the OCSP request/response format. |

### Cryptography — Provided Interfaces (Table 9.20)
| Interface | Requiring Functional Clusters |
|-----------|-------------------------------|
| CryptoStack | Communication Management, Diagnostic Management, Intrusion Detection System Manager, Persistency, Raw Data Stream, Time Synchronization, Update and Configuration Management, Vehicle Update and Configuration Management |

### Cryptography — Required Interfaces (Table 9.21)
| Interface | Purpose |
|-----------|---------|
| ManifestAccessor | Read configuration information from Manifests |
| Cryptography :: UpdatesObserver | Notify when a key has been updated |
| Cryptography :: X509CustomExtensionsParser | Propagate parser events for custom extensions |
| Execution Management :: ExecutionClient | Report execution state |

### IDSM — Defined Interfaces for Reporting Security Events

**EventReporter** (aapAPI, aapPortInterface — Meta-model: SecurityEventDefinition)
| Operation | Description |
|-----------|-------------|
| `ReportEvent()` | Create a new security event at the Adaptive Intrusion Detection System Manager. |

**ReportingModeProvider** (aapAPI, aapPortInterface — Meta-model: IdsmReportingModeProviderInterface)
| Operation | Description |
|-----------|-------------|
| `GetReportingMode()` | Get the Reporting Mode for an event type. |
| `SetReportingMode()` | Set the Reporting Mode for an event type. |

### IDSM — Interfaces for Providing Data for Security Events

**ContextDataProvider** (aapAPI, aapPortInterface — Meta-model: IdsmContextProviderInterface)
Uses Offer/StopOffer pattern.
| Operation | Description |
|-----------|-------------|
| `Offer()` | Enable possible invocations of ModifyContextData() by IDSM. |
| `StopOffer()` | Disable invocations of ModifyContextData(). |
| `ModifyContextData()` (aapCallbackMethod) | Callback to modify the original context data. |

**TimestampProvider** (aapAPI, aapPortInterface — Meta-model: IdsmTimestampProviderInterface)
Uses Offer/StopOffer pattern.
| Operation | Description |
|-----------|-------------|
| `Offer()` | Enable possible invocations of GetTimestamp() by IDSM. |
| `StopOffer()` | Disable invocations of GetTimestamp(). |
| `GetTimestamp()` (aapCallbackMethod) | Callback function to retrieve the timestamp. |

### IDSM — Interface for Receiving Qualified Security Events

**QualifiedEventsReceiver** (aapAPI, aapPortInterface — Meta-model: IdsmQualifiedEventsReceiverInterface)
Uses Offer/StopOffer pattern.
| Operation | Description |
|-----------|-------------|
| `Offer()` | Enable invocations of OnEventQualification. |
| `StopOffer()` | Disable invocations of OnEventQualification. |
| `OnEventQualification()` (aapCallbackMethod) | Implemented by application; invoked by IDSM on qualification of a security event with versioned context data. |

### Firewall — Defined Interfaces

**FirewallStateSwitchInterface** (aapAPI, aapPortInterface — Meta-model: FirewallStateSwitchInterface)
| Operation | Description |
|-----------|-------------|
| `SwitchFirewallState()` | Trigger a switch of the firewall state. |

The Firewall does not provide interfaces to other Functional Clusters.

## Behavior & Constraints
- `EventReporter` uses the InstanceSpecifier pattern (aapPortInterface) — one instance per SecurityEventDefinition in the Manifest; each reports a distinct event type.
- `TimestampProvider` and `ContextDataProvider` use the Offer/StopOffer pattern — IDSM calls the callbacks only while they are in the "offered" state.
- `QualifiedEventsReceiver::OnEventQualification()` is called with versioned context data — applications receive enriched, qualified security event notifications.
- Firewall rules are loaded from the Manifest at startup; mode-based enable/disable allows runtime rule switching via `SwitchFirewallState()`.
- Firewall security events are reported to IDSM for all blocked messages — connecting the Firewall into the broader AUTOSAR intrusion detection system.

## Rationale & Design Notes
The IDSM design separates three concerns that have distinct ownership:
1. **Reporting** (EventReporter) — owned by any platform component or application that detects a security-relevant event
2. **Enrichment** (TimestampProvider, ContextDataProvider) — owned by applications with additional context (e.g., a custom timestamp from a specific time source, or application-specific context data for an event)
3. **Qualification and propagation** (QualifiedEventsReceiver) — owned by applications that need to act on security events (e.g., an OEM security monitoring application)

This separation means the IDSM daemon acts as an event bus with enrichment: it collects raw events, requests enrichment callbacks from registered providers, qualifies events according to rules, and notifies receivers. The platform itself (Communication Management, Firewall, Diagnostic Management) reports events as standard reporters.

The X.509 CustomExtensionsParser with its SAX-like callback model (OnBitString, OnSequenceStart, etc.) is an elegant design for handling the open-ended nature of X.509 extensions. Instead of trying to pre-define all possible extension types, the platform provides a streaming parser that invokes application callbacks for each ASN.1 token — enabling OEMs to handle proprietary certificate extensions without modifying the platform code.

The Firewall's "implementation detail" note about the firewall engine location (TCP/IP stack level or hardware) is significant: it allows implementations to push firewall rules into kernel netfilter rules, hardware offload, or smart NIC firmware while presenting a uniform configuration interface to the platform.

## Implementation Notes for C++
- `EventReporter` instances are created via the InstanceSpecifier port interface pattern — one per event type defined in the Manifest.
- `ContextDataProvider::ModifyContextData()` and `TimestampProvider::GetTimestamp()` are callbacks — they must be registered via `Offer()` before IDSM can invoke them.
- `X509Provider::SetAsRootOfTrust()` must be called during initialization to establish the trust anchor before any certificate chain validation.
- `VerifyCert()` and `VerifyCertChain()` use only locally stored CA certificates and CRLs — online OCSP requires `CheckCertStatusOnline()`.

## Open Points / TBDs
Not specified in source.

## Cross-References
- **Source:** AUTOSAR_AP_EXP_SWArchitecture R25-11, §9.5.1.1.6–§9.5.3.1 (pp. 114–123)
- **Related specs:** AUTOSAR_FO_PRS_IntrusionDetectionSystem, AUTOSAR_AP_SWS_CommunicationManagement
- **Implements:**
- **ARXML:**