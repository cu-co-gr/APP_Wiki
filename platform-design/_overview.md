---
title: "Platform Design — Overview"
cluster: "PlatformDesign"
type: overview
articles:
  - exp-pd-architecture-overview
  - exp-pd-technical-scope-approach
  - exp-pd-manifest-design
  - exp-pd-operating-system
  - exp-pd-execution-management
  - exp-pd-state-management
  - exp-pd-communication-management
  - exp-pd-diagnostics
  - exp-pd-persistency
  - exp-pd-time-synchronization
  - exp-pd-network-management
  - exp-pd-update-config-management
  - exp-pd-update-config-management-2
  - exp-pd-identity-access-management
  - exp-pd-cryptography
  - exp-pd-log-and-trace
  - exp-pd-safety
  - exp-pd-core-types
  - exp-pd-firewall
  - exp-pd-raw-data-stream
  - exp-pd-automotive-api-gateway
  - exp-pd-sensor-interfaces
  - exp-pd-related-documentation
  - exp-swa-introduction
  - exp-swa-overview-and-goals
  - exp-swa-system-scope-and-context
  - exp-swa-architecture-constraints
  - exp-swa-quality-requirements
  - exp-swa-solution-strategy
  - exp-swa-solution-strategy-pp36-43
  - exp-swa-building-block-view-pp44-53
  - exp-swa-building-block-view-pp54-63
  - exp-swa-building-block-view-pp64-73
  - exp-swa-building-block-view-pp74-83
  - exp-swa-building-block-view-pp84-93
  - exp-swa-building-block-view-pp94-103
  - exp-swa-building-block-view-pp104-113
  - exp-swa-building-block-view-pp114-123
  - exp-swa-building-block-view-pp124-133
  - exp-swa-building-block-view-pp134-143
  - exp-swa-building-block-view-pp144-153
  - exp-swa-building-block-view-pp154-163
  - exp-swa-building-block-view-pp164-173
  - exp-swa-building-block-view-pp174-177
  - exp-swa-use-case-view
  - exp-swa-use-case-view-pp188-197
  - exp-swa-use-case-view-pp198-207
  - exp-swa-use-case-view-pp208-213
  - exp-swa-runtime-view
  - exp-swa-runtime-view-pp224-233
  - exp-swa-runtime-view-pp234-236
  - exp-swa-deployment-view
  - exp-swa-cross-cutting-concepts-pp240-249
  - exp-swa-cross-cutting-concepts
  - exp-swa-cross-cutting-concepts-pp250-259
  - exp-swa-cross-cutting-concepts-pp260-269
  - exp-swa-related-documentation
---

# Platform Design Cluster

## Cluster Purpose

The Platform Design cluster contains explanatory (EXP) articles that describe the *rationale and architectural thinking* behind the AUTOSAR Adaptive Platform. These are non-normative documents — they explain *why* the platform is designed the way it is, complementing the normative Software Specification (SWS) documents in the Foundation and Communication clusters.

Two source documents form this cluster:

- **EXP_PlatformDesign** — Module-by-module design overview. One article per functional cluster area (Execution Management, Communication, Diagnostics, etc.). Best entry point for understanding the overall platform.
- **EXP_SWArchitecture** — Full arc42 architecture description of the platform. Covers building blocks, use cases, runtime scenarios, deployment, and cross-cutting concepts.

---

## Module Map (EXP_PlatformDesign)

```mermaid
graph TD
    ARCH[[exp-pd-architecture-overview<br/>Architecture]] --> EM[exp-pd-execution-management<br/>Execution Management]
    ARCH --> SM[exp-pd-state-management<br/>State Management]
    ARCH --> CM[exp-pd-communication-management<br/>Communication Mgmt]
    ARCH --> OS[exp-pd-operating-system<br/>Operating System]
    ARCH --> MAN[exp-pd-manifest-design<br/>Manifest Design]

    EM --> PHM[exp-pd-safety<br/>Safety / PHM]
    CM --> DIAG[exp-pd-diagnostics<br/>Diagnostics]
    CM --> NM[exp-pd-network-management<br/>Network Management]
    CM --> TS[exp-pd-time-synchronization<br/>Time Sync]

    ARCH --> PERS[exp-pd-persistency<br/>Persistency]
    ARCH --> UCM[exp-pd-update-config-management<br/>UCM]
    ARCH --> IAM[exp-pd-identity-access-management<br/>IAM]
    ARCH --> CRYPT[exp-pd-cryptography<br/>Cryptography]
    ARCH --> LOG[exp-pd-log-and-trace<br/>Log and Trace]
    ARCH --> FW[exp-pd-firewall<br/>Firewall]
    ARCH --> RDS[exp-pd-raw-data-stream<br/>Raw Data Stream]
    ARCH --> APIG[exp-pd-automotive-api-gateway<br/>API Gateway]
    ARCH --> SI[exp-pd-sensor-interfaces<br/>Sensor Interfaces]
    ARCH --> CT[exp-pd-core-types<br/>Core Types]
```

---

## arc42 Structure (EXP_SWArchitecture)

```mermaid
graph LR
    INTRO[1. Introduction] --> GOALS[2. Goals & Constraints]
    GOALS --> SOL[4. Solution Strategy]
    SOL --> BBV[5. Building Block View]
    BBV --> UCV[10. Use-Case View]
    UCV --> RTV[11. Runtime View]
    RTV --> DEP[12. Deployment View]
    DEP --> CCC[13. Cross-Cutting Concepts]
```

---

## Articles — EXP_PlatformDesign (23 articles)

| Article | Title | Pages | Confidence |
|---------|-------|-------|-----------|
| [[exp-pd-architecture-overview]] | Architecture | 19-28 | high |
| [[exp-pd-technical-scope-approach]] | Technical Scope and Approach | 13-18 | high |
| [[exp-pd-manifest-design]] | Manifest Design | 29-33 | high |
| [[exp-pd-operating-system]] | Operating System | 34-36 | high |
| [[exp-pd-execution-management]] | Execution Management | 37-39 | high |
| [[exp-pd-state-management]] | State Management | 40-42 | high |
| [[exp-pd-communication-management]] | Communication Management | 43-47 | high |
| [[exp-pd-diagnostics]] | Diagnostics | 48-52 | high |
| [[exp-pd-persistency]] | Persistency | 53-56 | high |
| [[exp-pd-time-synchronization]] | Time Synchronization | 57-58 | high |
| [[exp-pd-network-management]] | Network Management | 59-61 | medium |
| [[exp-pd-update-config-management]] | Update and Configuration Management | 62-71 | high |
| [[exp-pd-update-config-management-2]] | Update and Configuration Management (V-UCM) | 72-77 | high |
| [[exp-pd-identity-access-management]] | Identity and Access Management | 78-79 | high |
| [[exp-pd-cryptography]] | Cryptography | 80-82 | high |
| [[exp-pd-log-and-trace]] | Log and Trace | 83-84 | high |
| [[exp-pd-safety]] | Safety | 85-90 | high |
| [[exp-pd-core-types]] | Core Types | 91-94 | high |
| [[exp-pd-firewall]] | Firewall | 96-97 | high |
| [[exp-pd-raw-data-stream]] | Raw Data Stream | 98-99 | high |
| [[exp-pd-automotive-api-gateway]] | Automotive API Gateway | 100-101 | high |
| [[exp-pd-sensor-interfaces]] | Sensor Interfaces | 103-104 | high |
| [[exp-pd-related-documentation]] | Related Documentation | 11-12 | low |

---

## Articles — EXP_SWArchitecture (34 articles)

### Introduction & Constraints

| Article | Title | Pages |
|---------|-------|-------|
| [[exp-swa-introduction]] | Introduction to AUTOSAR AP Software Architecture | 8-9 |
| [[exp-swa-overview-and-goals]] | Overview and Goals | 10-17 |
| [[exp-swa-system-scope-and-context]] | System Scope and Context | 18-21 |
| [[exp-swa-architecture-constraints]] | Architecture Constraints | 22-29 |
| [[exp-swa-quality-requirements]] | Quality Requirements | 30-33 |
| [[exp-swa-related-documentation]] | Related Documentation | — |

### Solution Strategy (§4)

| Article | Title | Pages |
|---------|-------|-------|
| [[exp-swa-solution-strategy]] | Solution Strategy | 34-35 |
| [[exp-swa-solution-strategy-pp36-43]] | Solution Strategy (cont.) — Plugin Variants, Offer/StopOffer, Deployment | 36-43 |

### Building Block View (§5–§9)

| Article | Title | Pages |
|---------|-------|-------|
| [[exp-swa-building-block-view-pp44-53]] | Building Block View — EM, SM | 44-53 |
| [[exp-swa-building-block-view-pp54-63]] | Building Block View — Log and Trace, Core, OSI | 54-63 |
| [[exp-swa-building-block-view-pp64-73]] | Building Block View — Communication Management and Raw Data Stream | 64-73 |
| [[exp-swa-building-block-view-pp74-83]] | Building Block View — NM, Time Sync, API Gateway, Persistency | 74-83 |
| [[exp-swa-building-block-view-pp84-93]] | Building Block View — Persistency (cont.), Remote Persistency, Security | 84-93 |
| [[exp-swa-building-block-view-pp94-103]] | Building Block View — Cryptography Context Interfaces | 94-103 |
| [[exp-swa-building-block-view-pp104-113]] | Building Block View — Cryptography Objects, Key Handling, X.509 | 104-113 |
| [[exp-swa-building-block-view-pp114-123]] | Building Block View — Cryptography X.509, IDS Manager, Firewall | 114-123 |
| [[exp-swa-building-block-view-pp124-133]] | Building Block View — Safety, PHM, Safe Hardware Acceleration | 124-133 |
| [[exp-swa-building-block-view-pp134-143]] | Building Block View — SHA Common Interfaces and UCM | 134-143 |
| [[exp-swa-building-block-view-pp144-153]] | Building Block View — VUCM, Registry, Diagnostic Management | 144-153 |
| [[exp-swa-building-block-view-pp154-163]] | Building Block View — Diagnostic Management Request-Handling and Security | 154-163 |
| [[exp-swa-building-block-view-pp164-173]] | Building Block View — Diagnostic Management Multiple-Condition, EcuReset, SOVD | 164-173 |
| [[exp-swa-building-block-view-pp174-177]] | Building Block View — SOVD Iterators and Diagnostic Required Interfaces | 174-177 |

### Use-Case View (§10)

| Article | Title | Pages |
|---------|-------|-------|
| [[exp-swa-use-case-view]] | Use-Case View — Template and EM/SM Use Cases | 178-187 |
| [[exp-swa-use-case-view-pp188-197]] | Use-Case View — Time Sync, API Gateway, Persistency | 188-197 |
| [[exp-swa-use-case-view-pp198-207]] | Use-Case View — Firewall, PHM, SHA, UCM | 198-207 |
| [[exp-swa-use-case-view-pp208-213]] | Use-Case View — Vehicle UCM Use Cases | 208-213 |

### Runtime View (§11)

| Article | Title | Pages |
|---------|-------|-------|
| [[exp-swa-runtime-view]] | Runtime View — EM and SM Scenarios | 214-223 |
| [[exp-swa-runtime-view-pp224-233]] | Runtime View — Raw Data Stream, Time Sync, Persistency, Firewall | 224-233 |
| [[exp-swa-runtime-view-pp234-236]] | Runtime View — PHM Scenarios | 234-236 |

### Deployment & Cross-Cutting Concepts (§12–§13)

| Article | Title | Pages |
|---------|-------|-------|
| [[exp-swa-deployment-view]] | Deployment View | 237-239 |
| [[exp-swa-cross-cutting-concepts-pp240-249]] | Cross-Cutting Concepts — Platform Entities, Manifests, Error Handling | 240-249 |
| [[exp-swa-cross-cutting-concepts]] | Cross-Cutting Concepts — Trusted Platform and Communication | 240-249 |
| [[exp-swa-cross-cutting-concepts-pp250-259]] | Cross-Cutting Concepts — Application Protocols and Communication APIs | 250-259 |
| [[exp-swa-cross-cutting-concepts-pp260-269]] | Cross-Cutting Concepts — Service-Oriented Communication and Appendix | 260-269 |
