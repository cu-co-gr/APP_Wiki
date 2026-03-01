---
title: "Firewall"
slug: "exp-pd-firewall"
doc_source: "AUTOSAR_AP_EXP_PlatformDesign"
doc_version: "R25-11"
doc_type: "EXP"
page_range: "96-97"
section_ids: ["20"]
cluster: "PlatformDesign"
tags: ["Firewall", "FC-Firewall", "IdsM", "intrusion-detection", "network-filtering", "stateless-inspection", "stateful-inspection", "deep-packet-inspection", "Machine-Manifest", "security-events", "AUTOSAR-MetaModel", "TCP", "Ethernet"]
related: ["exp-pd-architecture-overview", "exp-pd-identity-access-management", "exp-pd-communication-management"]
depends_on: []
implements: []
arxml_refs: ["FirewallRule", "MachineManifest"]
uml_artifacts: [{"figure": "Figure 20.1", "description": "Firewall pattern matching algorithm", "extraction_method": "pending_vision"}, {"figure": "Figure 20.2", "description": "Firewall architecture diagram", "extraction_method": "pending_vision"}]
status: "extracted"
extraction_date: "2026-02-28"
confidence: "high"
notes: "Section 19 (Chapter 19) is not present in the chunk list; chunk_0020 maps to §20."
---

# Firewall

## Purpose
The Firewall Functional Cluster manages and enforces Ethernet traffic filtering for an AUTOSAR Adaptive Platform instance. It applies a pattern-matching algorithm against a configurable set of firewall rules (stored in the Machine Manifest) to allow or block inbound network packets. The FC Firewall acts as a management cluster that configures the underlying firewall engine; it supports stateless, stateful, and deep-packet-inspection filtering, state-dependent filtering, and security event reporting to the Intrusion Detection System Manager (IdsM).

## Scope & Boundaries
Covers the Firewall overview, pattern-matching algorithm (§20), firewall rule structure and configuration, three inspection categories, state-dependent filtering, and security event integration with IdsM. Does not specify the internal implementation of the firewall engine (typically located at TCP/IP stack level or below) — that is implementation-defined.

## Key Concepts
| Term | Definition |
|------|------------|
| **FC Firewall** | Functional Cluster managing firewall rules and configuring the underlying firewall engine |
| **Firewall engine** | Low-level component (typically at TCP/IP stack or below) that performs actual packet inspection and filtering |
| **Firewall rule** | A pattern + action pair: if the network packet matches the pattern, the action (allow/block) is applied |
| **Default action** | The action taken when no firewall rule matches a packet |
| **Stateless network inspection** | Packet filtering based on individual packet headers (source/destination IP, port, protocol) without connection tracking |
| **Stateful network inspection** | Packet filtering that tracks connection state (focused on TCP); allows/blocks based on connection context |
| **Deep packet inspection (DPI)** | Filtering at the application layer protocol level; inspects payload content |
| **Firewall state** | An OEM-defined named state (e.g., DRIVING, PARKED, DIAGNOSTIC) associated with different firewall rule sets |
| **Security event** | An event raised by FC Firewall to IdsM when a packet is blocked; used for intrusion detection reporting |
| **IdsM** | Intrusion Detection System Manager — receives and processes security events from FC Firewall; may store them or forward to a SOC |
| **Machine Manifest** | The ARXML deployment artifact from which the FC Firewall reads its rule configuration |

## Architecture
Figure 20.1 (pending vision extraction) shows the pattern-matching algorithm: the firewall iterates the rule list in order; the first matching rule's action is applied; if no rule matches, the default action is applied.

Figure 20.2 (pending vision extraction) shows the architecture:
```
Machine Manifest (filter rules)
        |
   FC Firewall  ← State Machine (firewall state)
        |               ↕ (Security Events)
   Firewall Engine    IdsM ← OEM IdsM application
        |
  [Network packets]
```

FC Firewall reads firewall rules from the **Machine Manifest** (AUTOSAR MetaModel format) and configures the firewall engine accordingly. The Firewall Engine sits at the TCP/IP stack layer or below and performs actual packet inspection.

## Requirements
| Req ID | Requirement | Rationale |
|--------|-------------|-----------|
| — | Firewall rules must be configurable via the Machine Manifest | Rules are deployment-time configuration; using the AUTOSAR MetaModel ensures tool compatibility |
| — | Firewall must support three inspection categories: stateless, stateful, DPI | Different threat vectors require different inspection depths |
| — | Firewall must support OEM-defined states with per-state rule sets | Vehicle behaviour differs by operating mode; appropriate traffic profiles differ accordingly |
| — | Firewall must report security events to IdsM when packets are blocked | Blocked packets may indicate intrusion attempts; IdsM correlates and escalates events |

## API / Interface
| Element | Kind | Description |
|---------|------|-------------|
| Firewall state API | Service interface | User-application sets the current firewall state (e.g., PARKED, DRIVING, DIAGNOSTIC) |
| Security event notification | Interface to IdsM | FC Firewall raises security events to IdsM when configured blocked-message events occur |
| Machine Manifest configuration | ARXML | Firewall rules defined as FirewallRule model elements in the Machine Manifest |

## Behavior & Constraints

### Pattern-Matching Algorithm
For each incoming network packet:
1. Iterate through the configured list of firewall rules in order.
2. If the packet **matches** the rule's pattern: apply the rule's **action** (allow or block) and stop.
3. If no rule matches: apply the **default action**.

This is a standard first-match rule evaluation (analogous to iptables / nftables semantics).

### Inspection Categories
1. **Stateless network inspection**: Filters based on individual packet header fields (source IP, destination IP, source port, destination port, protocol). No connection tracking. Efficient but cannot distinguish connection state.

2. **Stateful network inspection** (TCP-focused): Tracks connection state (SYN, established, FIN). Allows only packets that are part of legitimate established connections. More robust against IP spoofing and port scanning.

3. **Deep packet inspection (DPI)**: Inspects application-layer protocol payload. Enables blocking of malformed or policy-violating application messages regardless of correct transport-layer headers.

### State-Dependent Filtering
- OEM-defined **firewall states** can be configured (e.g., DRIVING, PARKED, DIAGNOSTIC_SESSION).
- Firewall rules are associated with specific firewall states.
- Only rules associated with the **currently active firewall state** are applied for packet inspection.
- A user-application sets the current firewall state via the FC Firewall API.
- Example: in DIAGNOSTIC_SESSION state, diagnostic protocol ports are open; in DRIVING state, they are blocked.

### Security Events / IdsM Integration
- FC Firewall can be configured to **raise security events** when specific types of packets are blocked.
- Security events are reported to **IdsM** (Intrusion Detection System Manager).
- IdsM:
  - Performs event qualification and further processing
  - May forward events to a **SOC** (Security Operations Centre) for real-time monitoring
  - May store events **persistently on the ECU** for later forensic analysis

## Rationale & Design Notes
The separation of FC Firewall (management cluster) from the Firewall Engine (enforcement component) follows the general AP pattern of separating policy management from enforcement. FC Firewall handles the AUTOSAR-specific concerns (MetaModel-based rule configuration, state management, IdsM integration), while the Firewall Engine can be any existing network filtering implementation (Linux netfilter/iptables, dedicated hardware firewall, etc.).

State-dependent filtering is important for automotive because the appropriate security perimeter changes depending on vehicle state. A diagnostic session legitimately opens otherwise-blocked ports; blocking those ports in DRIVING mode prevents attack surface exposure while driving. This state-driven approach allows fine-grained, context-appropriate security policy without manual reconfiguration.

The IdsM integration reflects the growing importance of vehicle cybersecurity (ISO 21434, UN ECE WP.29 R155): blocked packets are potential intrusion indicators and must be recorded and reported for cybersecurity monitoring.

## Implementation Notes for C++
Not specified in source.

## Open Points / TBDs
Not specified in source.

## Cross-References
- **Source:** AUTOSAR_AP_EXP_PlatformDesign R25-11, §20
- **Related specs:**
  - AUTOSAR_AP_SWS_Firewall — normative Firewall specification
  - AUTOSAR_AP_SWS_IdsM — Intrusion Detection System Manager
  - AUTOSAR_AP_TPS_ManifestSpecification [5] — Machine Manifest, FirewallRule model
- **Implements:** N/A
- **ARXML:** FirewallRule (in MachineManifest)
