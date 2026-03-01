---
title: "Time Synchronization"
slug: "exp-pd-time-synchronization"
doc_source: "AUTOSAR_AP_EXP_PlatformDesign"
doc_version: "R25-11"
doc_type: "EXP"
page_range: "57-58"
section_ids: ["11", "11.1", "11.2", "11.3"]
cluster: "PlatformDesign"
tags: ["Time-Synchronization", "ara::tsync", "IEEE-802.1AS", "gPTP", "StbM", "std::chrono", "Time-Base-Resource", "TBR", "Synchronized-Master", "Synchronized-Slave", "Freshness-Value", "safe-time"]
related: ["exp-pd-architecture-overview", "exp-pd-safety"]
depends_on: []
implements: []
arxml_refs: []
uml_artifacts: []
status: "extracted"
extraction_date: "2026-02-28"
confidence: "high"
notes: ""
---

# Time Synchronization

## Purpose
Time Synchronization (TS) provides applications and Functional Clusters on the AUTOSAR Adaptive Platform with access to time information that is synchronised across multiple ECUs and AP instances. Accurate shared time is essential for correlating distributed events, scheduling actions at precise moments, and enabling safety features such as authenticated time synchronisation. The TS module abstracts the underlying synchronisation mechanism and exposes a std::chrono-like API.

## Scope & Boundaries
Covers the TS overview (§11.1), design rationale and functional aspects (§11.2), and architecture including Time Base Resources and TBR types (§11.3). Does not cover the network-level time synchronisation protocol implementation (gPTP stack) — that is handled by the OS or dedicated hardware. The TS module **does not** provide mechanisms to synchronise Time Base Resources to remote time bases; it only brokers access to already-synchronised time bases.

## Key Concepts
| Term | Definition |
|------|------------|
| **Time Synchronization (TS)** | AP Foundation FC providing synchronised time access to applications |
| **Time Base Resource (TBR)** | A handle representing a specific synchronised time base available in the system; configured at build time |
| **Synchronized Master Time Base** | TBR type that acts as the time master for a cluster; provides the reference time |
| **Synchronized Slave Time Base** | TBR type that synchronises to a master; applications consume time from this |
| **gPTP / IEEE 802.1AS** | Generalized Precision Time Protocol — the network time protocol used; AUTOSAR provides an extension/profiling |
| **StbM** | Synchronized Time Base Manager — AP Classic Platform equivalent; TS API is designed to wrap StbM functionality |
| **std::chrono** | C++11 time library; TS API is designed with a std::chrono-like API flavour |
| **Freshness Value (FV)** | Indicator included with each time value indicating how current the time is |
| **Safe Time** | Authenticated time synchronisation — a safety feature ensuring the time value can be trusted |

## Architecture
TS is a Functional Cluster in the **Adaptive Platform Foundation**. Applications access synchronised time exclusively through TBR handles obtained from the TS module. The TS module itself acts as a **broker** between the application and the actual time provider (e.g., an Ethernet gPTP daemon or hardware timestamping). This abstraction hides the underlying synchronisation technology from applications.

Each TBR corresponds to one of two types (mirroring the StbM types):
- **Synchronized Master Time Base** — the time master in the cluster
- **Synchronized Slave Time Base** — synchronises to the master; the type most applications consume

An implementation of a TBR may have dedicated cyclic functionality to retrieve time information from the Ethernet gPTP module (or similar) and keep the TBR synchronised.

Each time value provided by a TBR includes:
- A **Freshness Value (FV)** — indicates how up-to-date the time is
- A **validity status** — signals whether the time can be trusted (essential for safety-critical usage)

## Requirements
| Req ID | Requirement | Rationale |
|--------|-------------|-----------|
| — | TS must provide a std::chrono-like API | Developer familiarity; reduces learning curve for C++ developers |
| — | TS must be based on IEEE 802.1AS (gPTP) | Industry-standard precision time protocol for automotive Ethernet |
| — | Each time value must include a Freshness Value and validity status | Applications must be able to detect stale or untrustworthy time |
| — | TS module must abstract from the actual time base provider | Applications remain portable regardless of the underlying time synchronisation technology |

## API / Interface
| Element | Kind | Description |
|---------|------|-------------|
| `ara::tsync` | C++ namespace | Namespace for Time Synchronization APIs |
| TBR handle | C++ object | Obtained from TS module; specialised class for each TBR type |
| `GetCurrentTime()` | Method | Returns the current synchronised time from a TBR, including FV and validity status |
| Timer creation | Method | Applications can create timers directly from a TBR handle |

## Behavior & Constraints

### Technology Considered During Design (§11.2)
Three existing technologies were evaluated:
1. **StbM** (AUTOSAR Classic Platform Synchronized Time Base Manager)
2. **std::chrono** (C++11) or **boost::chrono**
3. **POSIX time interface**

The resulting design wraps StbM functionality with a **std::chrono-like flavour** — familiar to C++ developers while preserving the automotive-specific features of StbM.

### Functional Aspects Considered
- Startup behaviour
- Shutdown behaviour
- Constructor behaviour (initialisation)
- Normal operation
- Error handling

Planned for future releases:
- Error classification
- Version check

### TBR Architecture (§11.3)
- The application obtains a **TBR handle** from the TS module.
- From this handle, the application can:
  - Query the TBR type (Master or Slave)
  - Obtain a specialised class implementation for that type
  - Create timers directly
- The TS module does **not** itself perform network-level synchronisation (no gPTP messages are sent by TS). A separate Ethernet gPTP module or hardware timestamp engine performs synchronisation; the TBR implementation retrieves this synchronised time cyclically.
- TBRs are **pre-built configured** — the set of available TBRs is fixed at system integration time.

### Time Value Components
Each time value returned by a TBR contains:
- **Freshness Value**: quantifies how recently the time was synchronised to the network master
- **Validity status**: boolean-like indicator; applications must check this before using time in safety-critical decisions

## Rationale & Design Notes
The design choice to model the TS API after **std::chrono** rather than POSIX time is deliberate: C++ developers are increasingly familiar with `std::chrono` and its type-safe duration/time_point types. A std::chrono-like API reduces the risk of unit confusion bugs (a common issue with POSIX `struct timespec` / `struct timeval`).

Wrapping StbM rather than replacing it ensures continuity with Classic Platform investments: existing StbM implementations, test infrastructure, and expertise can be reused in AP implementations.

The **Freshness Value** is a safety feature: in a distributed system, a TBR that has not received gPTP updates for a period may have drifted. Applications can use the FV to detect this condition and take appropriate action (e.g., degrade functionality or trigger a fault).

## Implementation Notes for C++
- TS is in the `ara::tsync` namespace.
- Applications should check the validity status of a time value before using it in safety-critical logic.
- Timer creation from TBR handles enables time-triggered application logic without relying on OS-specific timer APIs.

## Open Points / TBDs
- Error classification: planned for a future release.
- Version check: planned for a future release.

## Cross-References
- **Source:** AUTOSAR_AP_EXP_PlatformDesign R25-11, §11
- **Related specs:**
  - AUTOSAR_CP_SWS_SynchronizedTimeBaseManager [8] — StbM (design basis for TS API)
  - IEEE 802.1AS (gPTP) — underlying time synchronisation protocol
  - AUTOSAR TS Protocol Specification — AUTOSAR extension/profiling of IEEE 802.1AS
- **Implements:** N/A
- **ARXML:** N/A
