---
title: "Cross-Cutting Concepts: Application Layer Protocols and Communication APIs (pp 250-259)"
slug: "exp-swa-cross-cutting-concepts-pp250-259"
doc_source: "AUTOSAR_AP_EXP_SWArchitecture"
doc_version: "R25-11"
doc_type: "EXP"
page_range: "250-259"
section_ids: ["13.14.3", "13.14.4"]
cluster: "PlatformDesign"
tags:
  - "CrossCuttingConcepts"
  - "CommunicationMechanisms"
  - "SOME/IP"
  - "SOME/IP-SD"
  - "S2S"
  - "UDPNM"
  - "DLT"
  - "SecOC"
  - "IDS"
  - "E2E"
  - "DHCPv6"
  - "DDS"
  - "DoIP"
  - "TLS"
  - "DTLS"
  - "VISS"
  - "mDNS"
  - "HTTP"
  - "ara::com"
  - "ara::rds"
  - "ara::diag"
related:
  - "exp-swa-cross-cutting-concepts"
  - "exp-swa-cross-cutting-concepts-pp260-269"
depends_on: []
implements: []
arxml_refs: []
uml_artifacts: []
status: "extracted"
extraction_date: "2026-02-28"
confidence: "high"
notes: "Covers §13.14.3 application layer protocols (Tables 13.3 and 13.4: SOME/IP, SOME/IP-SD, S2S, UDP-NM, DLT, SecOC, IDS protocol, E2E, DHCPv4, DHCPv6, IPC, DNS, mDNS, DDS, DoIP, TLS/DTLS, OAuth2.0, HTTP/HTTPS, VISS) and §13.14.4 Communication APIs (ara::com, ara::rds, ara::adi::sensoritf, SOVD/ara::diag, ara::aag)."
---

# Cross-Cutting Concepts: Application Layer Protocols and Communication APIs (pp 250-259)

## Purpose

This section documents the application-layer protocols relevant to the AUTOSAR Adaptive Platform (both native AUTOSAR protocols and externally-defined protocols used in the AP context) and the Communication API surface available to Adaptive Applications.

## Scope & Boundaries

Covers §13.14.3 Application Layer Protocols (Table 13.3: native protocols — SOME/IP, SOME/IP-SD, S2S, UDP-NM, DLT, SecOC, IDS protocol, E2E; Table 13.4: non-native protocols — DHCPv4, DHCPv6, IPC, DNS, mDNS, DDS, DoIP, TLS/DTLS, OAuth 2.0, HTTP/HTTPS, VISS) and §13.14.4 Communication APIs (ara::com, ara::rds, ara::adi::sensoritf, SOVD as part of ara::diag, ara::aag).

## Key Concepts

| Term | Definition |
|------|------------|
| SOME/IP | Scalable service-oriented middleware over IP (native); transport for service-oriented communication over IP. Services consist of events, methods, and fields. Reference: [13] SOME/IP Protocol Specification. |
| SOME/IP-SD | SOME/IP Service Discovery (native); communicates availability of services and controls event message send behaviour (publish/subscribe). Reference: [14] SOME/IP Service Discovery Protocol Specification. |
| S2S | Signal-to-Service (native); enables service-oriented communication between AP and CP instances by carrying signal-based payloads in SOME/IP messages. Reference: [8] COM Management, Signal-Based Network binding. |
| UDP-NM | UDP Network Management (native); coordinates groups of machines to synchronously wake up/shut down their communication stacks. Based on periodic NM messages. Reference: [15] Network Management Protocol Specification. |
| DLT | Diagnostic Log and Trace (native); sends diagnostic, log, and trace information over the network with metadata, supports severity-level filtering. Reference: [16] Log and Trace Protocol Specification. |
| SecOC | Secure Onboard Communication (native); authentication and integrity protection of PDU-based communication between machines; requires SecOC module on both sender and receiver. Reference: [17] Specification of Secure Onboard Communication Protocol. |
| IDS Protocol | Intrusion Detection System Protocol (native); propagates qualified security events in a machine- and communication-mechanism-independent way. Reference: [18] Specification of Intrusion Detection System Protocol. |
| E2E | End-to-End Protection Protocol (native); safety communication integrity via end-to-end protection with status reporting to application. Reference: [19] E2E Protocol Specification. |
| DHCPv4 | Dynamic Host Configuration Protocol v4 (external standard); enables IPv4 endpoint to obtain network configuration dynamically from a serving instance. |
| DHCPv6 | DHCP for IPv6 (supported); enables IPv6 endpoint to obtain network configuration dynamically; Dhcpv6Props configurable in Manifest. |
| IPC | Inter-Process Communication (external standard); lightweight data exchange between processes on the same machine; mechanisms: shared memory, message queues, pipes, sockets. |
| DNS | Domain Name Service (supported); resolves hostnames to IP addresses; dnsServerAddress configurable in Manifest. |
| mDNS | Multicast DNS (external standard); name resolution without a central server; relevant for SOVD gateway discovery by backend connectivity. |
| DDS | Data Distribution Service (supported); OMG middleware protocol and API standard for data-centric connectivity; alternative to SOME/IP for service-oriented communication. Reference: [21] Requirements on Data Distribution Service. |
| DoIP | Diagnostics over Internet Protocol (supported); ISO 13400-2; transports UDS messages over IP networks. Reference: [22] Specification of Diagnostic Manager, DoIP section. |
| TLS/DTLS | Transport Layer Security / Datagram TLS (supported); TLS works over TCP; DTLS over UDP; provides authenticity, integrity, and confidentiality for SOME/IP or DDS communication. Reference: [8] COM Management, [9] Manifest. |
| OAuth 2.0 | Open Authorization (external standard); IETF standard for authorizing access to web resources; relevant for SOVD resource access authorization. |
| HTTP/HTTPS | Hypertext Transfer Protocol (Secured) (external standard); used for SOVD-based communication; Diagnostic Manager requires socket connections (port, IP address) for HTTP/HTTPS connection establishment. |
| VISS | Vehicle Information Service Specification (external standard); external entity requests/receives vehicle signal information via Automotive API Gateway; must be mapped to an internal communication protocol at the gateway. |
| ara::com | AUTOSAR communication API providing service-oriented communication (publish/subscribe); network bindings for SOME/IP, DDS, and signal-to-service (S2S) mapping. |
| ara::rds | Raw Data Stream API; for exchange of raw data between sensor devices and applications. |
| ara::adi::sensoritf | Sensor interface API; data communication between sensors and data fusion units for automated driving functions; ISO 23150 standard. |
| SOVD (ara::diag) | Service-Oriented Vehicle Diagnostics API; extends diagnostic communication per ASAM SOVD standard; triggered by external diagnostic requests. |
| ara::aag | Automotive API Gateway API; provides access for external endpoints to request services from Adaptive Applications; mapping required at the vehicle network border between external protocols and ara::com. |

## Architecture

Communication API stack for Adaptive Applications:

```
Adaptive Application
├── ara::com          ← service-oriented communication (SOME/IP, DDS, S2S bindings)
├── ara::rds          ← raw data stream (IEEE1722, TCP/UDP)
├── ara::adi::sensoritf ← sensor interface (ISO 23150)
├── ara::diag (SOVD)  ← service-oriented vehicle diagnostics
└── ara::aag          ← automotive API gateway

Communication Management (Functional Cluster)
├── SOME/IP / SOME/IP-SD (service discovery)
├── DDS (alternative binding)
├── S2S (signal-to-service, AP↔CP bridging)
└── E2E protection (safety)

Network Stack (OS)
├── TCP / UDP
├── IPv4 (+ ARP, ICMPv4) / IPv6 (+ NDP, ICMPv6)
├── TLS / DTLS (security overlay)
├── IPSec
└── Ethernet / Ethernet over CAN XL

Protocol Variants
├── DoIP     ← diagnostic messages transport
├── DLT      ← log and trace
├── UDP-NM   ← network management
├── SecOC    ← secure PDU communication
├── IDS      ← security event propagation
└── DHCPv6 / DNS ← address management
```

## Requirements

| Req ID | Requirement | Rationale |
|--------|-------------|-----------|
| (implicit) | SOME/IP shall be available as a network binding for ara::com on an Adaptive Machine. | SOME/IP is the primary native service-oriented communication protocol for AUTOSAR AP. |
| (implicit) | E2E protection result shall be provided together with received data to the application. | The application is responsible for handling E2E check failures; it must receive both the data and the status. |
| (implicit) | SecOC requires both sending and receiving machines to implement a SecOC module. | SecOC is symmetric; both endpoints must participate for PDU authentication to function. |
| (implicit) | If a DNS server is supported by an Adaptive Machine, it shall be configured via dnsServerAddress in the Manifest. | Centralised configuration of network services via Manifest. |
| (implicit) | ara::aag mapping shall be provided at the border of the vehicle to map external network communication mechanisms to ara::com. | VISS and other external protocols must be translated to AP-internal communication means. |

## API / Interface

### Communication APIs

| API | Rationale | AUTOSAR Reference |
|-----|-----------|------------------|
| ara::com | Service-oriented communication; publish/subscribe; network bindings: SOME/IP, DDS, S2S | [8] COM Management specification |
| ara::rds | Raw data exchange between sensor devices and applications | [24] Specification of Raw Data Stream |
| ara::adi::sensoritf | Sensor data communication for automated driving (ISO 23150) | [25] Specification of Sensor Interfaces |
| SOVD (ara::diag) | Service-oriented vehicle diagnostics (ASAM SOVD); extends ara::diag for HTTP/HTTPS-based diagnostic access | [22] Specification of Diagnostic Manager, SOVD Transport Layer |
| ara::aag | Automotive API Gateway; provides unified access for external endpoints to Adaptive Application services | [23] Specification of Automotive API Gateway |

### Application Layer Protocol Tables

**Native protocols (Table 13.3):**

| Protocol | AUTOSAR Context | Purpose |
|----------|----------------|---------|
| SOME/IP | native | Service-oriented communication over IP (events, methods, fields). |
| SOME/IP-SD | native | Service discovery; publish/subscribe event control. |
| S2S | native | Signal-to-service conversion for AP↔CP interworking. |
| UDP-NM | native | Network cluster wake/sleep coordination. |
| DLT | native | Diagnostic log and trace over network; severity filtering. |
| SecOC | native | PDU authentication and integrity between machines. |
| IDS | native | Security event propagation across the vehicle architecture. |
| E2E | native | Safety communication integrity protection with status reporting. |

**Non-native protocols (Table 13.4):**

| Protocol | AUTOSAR Context | Purpose |
|----------|----------------|---------|
| DHCPv4 | external standard | Dynamic IPv4 network configuration. |
| DHCPv6 | supported | Dynamic IPv6 network configuration; Dhcpv6Props in Manifest. |
| IPC | external standard | Lightweight inter-process communication (shared memory, queues, pipes). |
| DNS | supported | Hostname-to-IP resolution; dnsServerAddress in Manifest. |
| mDNS | external standard | Serverless name resolution; relevant for SOVD gateway discovery. |
| DDS | supported | Data-centric middleware; alternative to SOME/IP for service-oriented communication. |
| DoIP | supported | UDS transport over IP (ISO 13400-2). |
| TLS/DTLS | supported | Transport security for SOME/IP or DDS over TCP/UDP. |
| OAuth 2.0 | external standard | Authorization for SOVD resource access. |
| HTTP/HTTPS | external standard | SOVD-based diagnostic communication; requires socket connection configuration. |
| VISS | external standard | Vehicle signal access via Automotive API Gateway; requires gateway mapping. |

## Behavior & Constraints

- There is no implication that all listed protocols are mandatory for a proper Adaptive Machine setup; deployment depends on project-specific requirements.
- External vehicle connectivity protocols (C-V2X, 802.11p, Bluetooth LE, USB, etc.) are explicitly out of scope for this protocol overview.
- DDS is positioned as an alternative to SOME/IP; ara::com supports both bindings, allowing applications to be written once and deployed with either transport.
- mDNS and OAuth 2.0 are cited specifically in the context of SOVD; their use in other contexts is not excluded but is not normatively covered.
- IPC (shared memory, message queues, pipes) is listed as "external standard" because while it is widely used within AP implementations, it is not standardized at the AUTOSAR API level.

## Rationale & Design Notes

The native AUTOSAR protocols (SOME/IP, SOME/IP-SD, S2S, UDP-NM, DLT, SecOC, IDS, E2E) form a complete communication stack for automotive service-oriented architectures: SOME/IP provides the service transport, SOME/IP-SD provides discovery, S2S bridges to Classic Platform, UDP-NM manages network lifecycle, DLT provides observability, SecOC provides authentication, IDS provides intrusion detection propagation, and E2E provides safety integrity.

The inclusion of DDS as a supported alternative reflects the growing interest in data-centric communication (particularly in ADAS and autonomous driving) where DDS Quality of Service (QoS) policies provide more fine-grained control than SOME/IP event send behaviour.

## Implementation Notes for C++

- `ara::com` is the primary C++ API for service-oriented communication; the binding to SOME/IP, DDS, or S2S is configured in the Manifest and transparent to application code.
- `ara::rds` is used for raw byte stream communication, typically for high-bandwidth sensor data that does not require SOME/IP framing overhead.
- `ara::adi::sensoritf` is based on ISO 23150 (Road Vehicles — Interface between sensor and data fusion); relevant for automated driving sensor stacks.

## Open Points / TBDs

- DHCPv4 has no AUTOSAR reference ("no reference" in Table 13.4); its configuration is implementation-specific.
- The potential non-exhaustive nature of the external standard protocol list is acknowledged; inclusion requires justification based on high potential in automotive context.

## Cross-References

- **Source:** AUTOSAR_AP_EXP_SWArchitecture R25-11, §13.14.3, §13.14.4
- **Related specs:** [8] COM Management; [13] SOME/IP Protocol Specification; [14] SOME/IP-SD Protocol Specification; [15] UDP-NM Protocol Specification; [16] DLT Protocol Specification; [17] SecOC Protocol Specification; [18] IDS Protocol Specification; [19] E2E Protocol Specification; [21] DDS Requirements; [22] Diagnostic Manager specification; [23] Automotive API Gateway specification; [24] Raw Data Stream specification; [25] Sensor Interfaces specification; ISO 23150; ISO 13400-2 (DoIP); ASAM SOVD
- **Implements:** AP communication protocol inventory and API catalogue
- **ARXML:** Dhcpv6Props, dnsServerAddress, TcpProps, UdpProps, Ipv4Props, Ipv6Props
