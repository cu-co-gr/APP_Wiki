---
title: "Log and Trace"
slug: "exp-pd-log-and-trace"
doc_source: "AUTOSAR_AP_EXP_PlatformDesign"
doc_version: "R25-11"
doc_type: "EXP"
page_range: "83-84"
section_ids: ["16", "16.1", "16.2"]
cluster: "PlatformDesign"
tags: ["Log-and-Trace", "ara::log", "DLT", "logging", "tracing", "severity-level", "modeled-messages", "non-modeled-messages", "verbose", "non-verbose", "ARXML", "LT-protocol", "ECU-ID", "Time-Synchronization"]
related: ["exp-pd-architecture-overview", "exp-pd-time-synchronization"]
depends_on: []
implements: []
arxml_refs: []
uml_artifacts: [{"figure": "Figure 16.1", "description": "Overview Log and Trace architecture", "extraction_method": "pending_vision"}]
status: "extracted"
extraction_date: "2026-02-28"
confidence: "high"
notes: ""
---

# Log and Trace

## Purpose
The Log and Trace Functional Cluster manages and instruments the logging and tracing features of the AUTOSAR Adaptive Platform. It supports use during development, production, and post-production analysis. Log and Trace provides flexible, configurable logging to multiple output sinks (network bus, file, serial console, hardware/software tracer), with severity-level filtering, a standardised delivery format (LT/DLT protocol), and two classes of messages (modelled and non-modelled) optimised for different resource trade-offs.

## Scope & Boundaries
Covers the Log and Trace overview (§16.1) including sinks, severity levels, LT protocol, and modelled/non-modelled messages; and the architecture (§16.2) including the `ara::log` namespace, the Builder pattern API for non-modelled messages, and the `Logger::Log` API for modelled messages. Does not cover the LT protocol wire format internals; those are in the AUTOSAR DLT Protocol Specification.

## Key Concepts
| Term | Definition |
|------|------------|
| **Log and Trace FC** | Adaptive Platform Service FC managing logging for all AAs and FCs |
| **LT protocol / DLT** | AUTOSAR's standardised Log and Trace protocol; ensures a common delivery and presentation format |
| **Sink** | An output destination for log messages: network bus (DLT), file, serial console, or hardware/software tracer |
| **Severity level** | A label (e.g., DEBUG, INFO, WARN, ERROR, FATAL) attached to each log message; used for filtering |
| **Non-modelled message (verbose)** | Traditional log message: all arguments are serialised and transmitted in full; higher resource cost |
| **Modelled message (non-verbose)** | Log message where static parts are stored in the ARXML model, not transmitted; only dynamic parts transmitted; lower resource cost |
| **ECU ID** | Identifier added by the LT protocol to messages, enabling the logging client to sort/filter by source ECU |
| **Logging framework** | Backend implementation of Log and Trace; may use other FCs (e.g., Time Synchronization) |
| **Builder pattern** | Design pattern used for non-modelled message construction in `ara::log` |
| **`ara::log::Logger::Log`** | Single-call API for sending modelled log messages; enables near-zero cost when log level not reached |

## Architecture
Figure 16.1 (pending vision extraction) shows the Log and Trace architecture. Log and Trace is implemented as an **Adaptive Platform Service** (service-based FC). Applications use the `ara::log` namespace to send log messages to one or more configured sinks.

The **Logging framework** (backend) handles:
- Routing messages to the configured sinks
- LT protocol framing (adding ECU ID and other metadata)
- Interaction with other FCs (e.g., [[exp-pd-time-synchronization|Time Synchronization]] for timestamping)

The `ara::log` FC defines two API styles:
1. **Builder pattern** for non-modelled (verbose) messages — multiple calls to construct and send a message
2. **`ara::log::Logger::Log`** single-call interface for modelled (non-verbose) messages — all arguments passed in one call

## Requirements
| Req ID | Requirement | Rationale |
|--------|-------------|-----------|
| — | Log and Trace must support multiple output sinks | Different deployment scenarios (development lab, production vehicle, post-crash analysis) need different destinations |
| — | Log messages must carry severity levels with per-level filtering | Enables selective logging in production to reduce resource usage |
| — | Log and Trace must use the LT (DLT) protocol | Standardised format ensures compatibility with logging client tools |
| — | Log and Trace must provide both modelled and non-modelled message classes | Different trade-offs between ease-of-use (non-modelled) and efficiency (modelled) are needed |
| — | Platform must maintain stability; Log and Trace must not overload system resources | Excessive logging in production must not impact system behaviour |

## API / Interface
| Element | Kind | Description |
|---------|------|-------------|
| `ara::log` | C++ namespace | Top-level namespace for all Log and Trace APIs |
| `ara::log::Logger` | C++ class | Per-context logger instance; carries Application ID and context ID |
| Non-modelled message API | Builder pattern methods | `LogDebug()`, `LogInfo()`, `LogWarn()`, `LogError()`, `LogFatal()` — return a `LogStream` for chaining arguments |
| `ara::log::Logger::Log(...)` | Single-call method | Modelled message API; all arguments passed at once; near-zero cost when log level not reached |
| Utility methods | C++ functions | Conversion of decimal values to hex or binary for LT protocol-compliant serialisation |

## Behavior & Constraints

### Output Sinks
Configurable sinks include:
- **Network bus** (DLT over Ethernet) — primary sink for diagnostic and development tools
- **File** on the local filesystem
- **Serial console** — for early boot or fallback logging
- **Hardware or software tracer** — for performance-sensitive timing analysis

Multiple sinks can be active simultaneously.

### Severity Levels
Each log message is tagged with a severity level. The Log and Trace component can be configured to only output messages **at or above** a configured threshold. Each severity level has a **separate method** in the API. This enables:
- Verbose debug output during development
- Only warnings and errors in production
- Dynamic reconfiguration without recompilation

### LT Protocol and ECU ID
The LT (DLT) protocol:
- Ensures a standardised delivery and presentation format
- Adds additional information such as **ECU ID** to each message
- Enables logging clients to relate, sort, or filter received frames by source ECU

### Non-Modelled (Verbose) Messages
- All arguments are added to an internal message buffer and serialised for output
- All parts (static and dynamic) are transmitted over the network
- Higher resource impact: CPU time for serialisation, network load for transmission
- Easier to use — no prior modelling required
- Suitable for: quick algorithm and control flow analytics during development

### Modelled (Non-Verbose) Messages
- Static parts (unchanging string fragments, argument names) are stored in the **ARXML model** and not transmitted over the network
- Only dynamic parts (argument values) are transmitted
- Lower resource impact on network and CPU
- Requires prior modelling (arguments must match the model)
- Suitable for: timing-related analysis, production systems

**Performance advantage of `Logger::Log`:** The single-call interface for modelled messages allows an efficient log level check:
```
if (log_level_not_reached) return;   // near-zero cost early exit
// else: serialise and send dynamic parts only
```
In contrast, non-modelled message APIs require multiple function calls (constructing the LogStream, adding arguments) even when the message is ultimately discarded due to the log level threshold.

### Platform Stability
The Adaptive Platform and Log and Trace FC are jointly responsible for ensuring platform stability. Logging must not cause system resource exhaustion (CPU, memory, network bandwidth) even when high-frequency logging is enabled.

## Rationale & Design Notes
The two-message-class design (modelled vs. non-modelled) reflects the different priorities in different lifecycle phases:
- **Development**: ease of use and full message visibility matter most → non-modelled
- **Production**: resource efficiency and network load reduction matter most → modelled

The Builder pattern for non-modelled messages is familiar to C++ developers (reminiscent of `std::ostream <<` chaining) and provides a natural, readable way to compose log messages inline. The single-call `Logger::Log` for modelled messages is designed specifically to enable compiler and runtime optimisations that are not possible with the multi-call builder approach.

Relying on Time Synchronization for timestamps means log messages across different ECUs can be correlated in absolute time — essential for debugging distributed real-time behaviour.

## Implementation Notes for C++
- Obtain a `ara::log::Logger` instance per application context (Application ID + Context ID).
- For production builds, prefer modelled messages (`Logger::Log`) over non-modelled to minimise network load.
- Non-modelled messages are suitable for development and debugging.
- Use utility methods for hex/binary conversion when the LT protocol requires specific serialisation formats.

## Open Points / TBDs
Not specified in source.

## Cross-References
- **Source:** AUTOSAR_AP_EXP_PlatformDesign R25-11, §16
- **Related specs:**
  - AUTOSAR DLT Protocol Specification — LT protocol wire format
  - AUTOSAR_AP_SWS_LogAndTrace — normative Log and Trace specification
  - AUTOSAR_AP_SWS_TimeSync — Time Synchronization used for log timestamps
- **Implements:** N/A
- **ARXML:** N/A
