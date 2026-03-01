---
title: "Cross-Cutting Concepts: Trusted Platform and Communication Mechanisms (pp 240-249)"
slug: "exp-swa-cross-cutting-concepts"
doc_source: "AUTOSAR_AP_EXP_SWArchitecture"
doc_version: "R25-11"
doc_type: "EXP"
page_range: "240-249"
section_ids: ["13", "13.13", "13.14", "13.14.1", "13.14.2"]
cluster: "PlatformDesign"
tags:
  - "CrossCuttingConcepts"
  - "TrustedPlatform"
  - "TrustAnchor"
  - "ChainOfTrust"
  - "CommunicationMechanisms"
  - "Ethernet"
  - "MACsec"
  - "TimeSync"
  - "IPv4"
  - "IPv6"
  - "TCP"
  - "UDP"
  - "IPSec"
  - "SOME/IP"
related:
  - "exp-swa-deployment-view"
  - "exp-swa-cross-cutting-concepts-pp250-259"
depends_on: []
implements: []
arxml_refs: []
uml_artifacts: []
status: "extracted"
extraction_date: "2026-02-28"
confidence: "high"
notes: "Covers §13 Trusted Platform (Trust Anchor, chain of trust, Execution Management as trust checkpoint) and §13.14.1–13.14.2 lower-layer and network/transport-layer protocol tables (Ethernet, Ethernet over CAN XL, MACsec, TimeSync, IPv4, IPv6, TCP, UDP, IPSec)."
---

# Cross-Cutting Concepts: Trusted Platform and Communication Mechanisms (pp 240-249)

## Purpose

Chapter 13 Cross-Cutting Concepts documents architectural concerns that span multiple Functional Clusters. This chunk covers the Trusted Platform concept (establishing and maintaining a chain of trust from boot to application launch) and the first two sections of the Communication Mechanisms overview: lower-layer protocols and network/transport-layer protocols.

## Scope & Boundaries

Covers §13.13 Trusted Platform (Trust Anchor, chain of trust, Execution Management as trust anchor handover point, Cryptography verification role) and §13.14 Communication Mechanisms overview (protocol taxonomy: native, adapted, supported, external standard) and §13.14.1 Lower Layer Protocols (Ethernet, Ethernet over CAN XL, MACsec, TimeSync Protocol) and §13.14.2 Network and Transport Layer Protocols (IPv4/ARP/ICMPv4, IPv6/NDP/ICMPv6, TCP, UDP, IPSec/IKEv2).

## Key Concepts

| Term | Definition |
|------|------------|
| Trusted Platform | A system design property ensuring that software running on the platform is authentic and has not been tampered with. |
| Trust Anchor | The first, inherently authentic entity in the chain of trust (e.g., a public key stored in non-modifiable persistent memory or an HSM). Also called Root of Trust. |
| Chain of Trust | A sequence of authenticated boot steps where each step verifies the authenticity of the next before launching it: Bootloader → OS → Execution Management → Adaptive Applications. |
| Hardware Security Module (HSM) | Dedicated hardware providing secure key storage and cryptographic operations; may hold the Trust Anchor. |
| Protocol — native | Protocol specified especially for AUTOSAR usage; a protocol specification is available. |
| Protocol — adapted | AP includes features of a 3rd-party protocol (suite) and may modify or extend them; extension is part of an AUTOSAR specification. |
| Protocol — supported | AP includes features of a 3rd-party protocol in native form; protocol is referred to in AUTOSAR requirements and manifest. |
| Protocol — external standard | Protocol mentioned in AUTOSAR non-normative documents only; not binding from AUTOSAR perspective. |
| Ethernet | MAC layer prerequisite for service-oriented communication; configuration parameters defined for automotive Ethernet media. |
| Ethernet over CAN XL | Tunnelling of Ethernet frames over CAN XL (CanXlProps in Manifest). |
| MACsec | IEEE 802.1AE cryptographic protection for MAC frames; AUTOSAR defines creation and maintenance of secure channels. |
| TimeSync Protocol | IEEE 802.1AS-derived protocol for time synchronization; adopted by AUTOSAR for automotive time-critical and safety-related applications. VLAN tagging per IEEE 802.1Q. |
| IPv4 | Network protocol for IP datagrams; ARP implicitly included for IPv4 address-to-MAC resolution; ICMPv4 for status/error messages. |
| IPv6 | Network protocol for IP datagrams; NDP (Neighbor Discovery Protocol) replaces ARP for IPv6; ICMPv6 for status/error messages. |
| TCP | Reliable transport protocol for service-oriented communication; TCP port mapping configurable in Manifest. |
| UDP | Time-sensitive transport protocol for service-oriented communication; UDP port mapping configurable in Manifest. |
| IPSec | Cryptographic protection for IP datagrams in IPv4/IPv6; IKEv2 implicitly used for security association setup. |

## Architecture

### Trusted Platform — Chain of Trust

```
Trust Anchor (HSM / non-modifiable storage)
    │ authenticates
    ▼
Bootloader
    │ authenticates
    ▼
Operating System (relevant parts)
    │ authenticates
    ▼
Execution Management  ← handed trust here
    │ authenticates (using Crypto Functional Cluster, itself authenticated)
    ▼
Adaptive Applications
```

Two options for chain-of-trust establishment:
1. **Full pre-boot verification** — the entire system (all executables) is checked during startup by the Trust Anchor or authenticated chain before Execution Management takes over.
2. **Execution Management handover** — only the software executed so far has been checked; Execution Management takes over responsibility for authenticating Adaptive Applications before launching them. The system integrator must configure Execution Management accordingly.

### Communication Protocol Taxonomy

| Context | Meaning |
|---------|---------|
| native | AUTOSAR-defined protocol; full spec in AUTOSAR documents. |
| adapted | 3rd-party protocol suite adopted with AUTOSAR-specific extensions. |
| supported | 3rd-party protocol referenced in AUTOSAR requirements/manifest without modification. |
| external standard | Referenced in non-normative AUTOSAR docs only; not binding. |

## Requirements

| Req ID | Requirement | Rationale |
|--------|-------------|-----------|
| (implicit) | The system integrator shall ensure that the chain of trust is maintained from the Trust Anchor to Execution Management launch. | Without an unbroken chain, the authenticity of Execution Management itself cannot be guaranteed. |
| (implicit) | If Cryptography Functional Cluster is used to verify authenticity of executables, the Crypto Functional Cluster itself shall be authenticated by a trusted entity before use. | The verification tool must itself be trusted before it can establish trust. |
| (implicit) | The Watchdog shall be enabled prior to startup of the AUTOSAR Adaptive Platform (by Bootloader or OS). | PHM must begin servicing the Watchdog immediately after it starts; the Watchdog cannot be enabled by PHM itself. |

## API / Interface

Not specified (cross-cutting concept). Key manifest elements referenced:

| Protocol | AUTOSAR Reference | Manifest Element |
|----------|------------------|-----------------|
| Ethernet | EthernetCommunicationConnector | [9] Manifest |
| Ethernet over CAN XL | CanXlProps | [9] Manifest |
| MACsec | [11] MACsec and MKA Protocols | Manifest |
| TimeSync Protocol | [12] Time Synchronization over Ethernet Protocol Specification | Manifest |
| IPv4 | Ipv4Props | [9] Manifest |
| IPv6 | Ipv6Props | [9] Manifest |
| TCP | TcpProps | [9] Manifest |
| UDP | UdpProps | [9] Manifest |
| IPSec | [8] COM Management, [9] Manifest | Manifest |

## Behavior & Constraints

### Trusted Platform

- The Trust Anchor is **authentic by definition** — it is the starting point of the chain and cannot be verified by a prior step.
- Each step authenticates the next before launching it. If any step fails authentication, the chain is broken and the system should not proceed.
- If the Crypto Functional Cluster is used as the verification tool, it must itself be authenticated before use. This creates a bootstrapping requirement: the crypto service must be started and authenticated early in the boot sequence.
- Execution Management takes over authentication responsibility for Adaptive Applications after boot completes. Adaptive Applications are authenticated before being launched.

### Lower Layer Protocols

| Protocol | AUTOSAR Context | Key Note |
|----------|----------------|----------|
| Ethernet | supported | MAC layer prerequisite for SOME/IP and other service-oriented communication. |
| Ethernet over CAN XL | supported | Tunnels Ethernet frames over CAN XL for ECUs without native Ethernet. |
| MACsec (IEEE 802.1AE) | supported | Cryptographic protection of MAC frames; AUTOSAR defines secure channel creation/maintenance. |
| TimeSync (IEEE 802.1AS-derived) | adopted | Time synchronization for automotive; supports VLAN tagging (IEEE 802.1Q); safety-related applicable. |

### Network and Transport Layer Protocols

| Protocol | AUTOSAR Context | Key Note |
|----------|----------------|----------|
| IPv4 + ARP + ICMPv4 | supported | ARP is implicitly included for IPv4 endpoints (MAC address resolution). ICMPv4 for network status/error messages. |
| IPv6 + NDP + ICMPv6 | supported | NDP replaces ARP in IPv6 networks for address configuration and discovery. ICMPv6 for status/error messages. |
| TCP | supported | Reliable transport for service-oriented communication; TCP port mapping configurable. |
| UDP | supported | Time-sensitive transport for service-oriented communication; UDP port mapping configurable. |
| IPSec (IKEv2) | supported | Cryptographic protection of IP datagrams; IKEv2 implicitly used for security association setup. Supports authentication of remote endpoints. |

Note: External vehicle connectivity protocols (C-V2X, IEEE 802.11p, Bluetooth LE, USB, etc.) are explicitly out of scope for this protocol table.

## Rationale & Design Notes

The "Trust Anchor hands off to Execution Management" design places Execution Management at the centre of runtime trust: it is the last OS-launched process and the first platform process. Once Execution Management is running and trusted, it becomes the gatekeeper for all subsequent Adaptive Application launches.

The protocol taxonomy (native, adapted, supported, external standard) provides a clear framework for understanding AUTOSAR's relationship with each protocol: native means AUTOSAR owns the spec; supported means AUTOSAR references a 3rd-party spec without modification; external standard means the protocol may be useful in AUTOSAR context but is not normatively referenced.

## Implementation Notes for C++

Not specified in source.

## Open Points / TBDs

- The exact mechanism for verifying executables (hash verification, signature verification, HSM-based attestation) is implementation-specific and not standardized by AUTOSAR.
- ARP and NDP are stated as "not mentioned by AUTOSAR specification" but are implicitly included; their exact configuration handling is vendor-specific.

## Cross-References

- **Source:** AUTOSAR_AP_EXP_SWArchitecture R25-11, §13.13, §13.14.1, §13.14.2
- **Related specs:** IEEE 802.1AE (MACsec); IEEE 802.1AS (TimeSync); [11] AUTOSAR MACsec and MKA Protocols; [12] AUTOSAR Time Synchronization over Ethernet Protocol Specification; [9] AUTOSAR Specification of Manifest
- **Implements:** Trusted Platform chain-of-trust architecture; lower-layer and transport-layer protocol inventory
- **ARXML:** EthernetCommunicationConnector, CanXlProps, Ipv4Props, Ipv6Props, TcpProps, UdpProps, Dhcpv6Props
