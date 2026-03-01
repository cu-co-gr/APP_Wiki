---
title: "Building Block View — Log and Trace, Core, Operating System Interface"
slug: "exp-swa-building-block-view-pp54-63"
doc_source: "AUTOSAR_AP_EXP_SWArchitecture"
doc_version: "R25-11"
doc_type: "EXP"
page_range: "54-63"
section_ids: ["9"]
cluster: "PlatformDesign"
tags: ["Log-and-Trace", "Core", "Operating-System-Interface", "Logger", "LogStream", "DLT", "ara-log", "POSIX-PSE51", "memory-resource", "PolymorphicAllocator", "Result", "Initialize", "Deinitialize", "Abort"]
related: ["exp-swa-building-block-view-pp44-53", "exp-swa-building-block-view-pp64-73"]
depends_on: []
implements: []
arxml_refs: []
uml_artifacts:
  - figure: "Figure 9.15 Interfaces of Log and Trace"
    extraction_method: "pending_vision"
  - figure: "Figure 9.16 Users of the Log and Trace interfaces"
    extraction_method: "pending_vision"
  - figure: "Figure 9.17 Interfaces required by Log and Trace"
    extraction_method: "pending_vision"
  - figure: "Figure 9.18 Interfaces of Core"
    extraction_method: "pending_vision"
  - figure: "Figure 9.19 Interfaces for memory resources"
    extraction_method: "pending_vision"
  - figure: "Figure 9.20 Interfaces for memory handling"
    extraction_method: "pending_vision"
  - figure: "Figure 9.21 Interfaces defined by Operating System Interface"
    extraction_method: "pending_vision"
  - figure: "Figure 9.22 Users of the OperatingSystemInterface"
    extraction_method: "pending_vision"
  - figure: "Figure 9.23 Interfaces required by Operating System Interface"
    extraction_method: "pending_vision"
status: "extracted"
extraction_date: "2026-02-28"
confidence: "high"
notes: "State Management S2RSatellite/S2RHub provided-interface and required-interface sections also begin in this chunk (pp. 54-55)."
---

# Building Block View — Log and Trace, Core, Operating System Interface

## Purpose
This chunk covers the completion of State Management's provided/required interfaces, then the full descriptions of three Runtime Functional Clusters: Log and Trace (ara::log framework), Core (initialization, termination, memory management), and Operating System Interface (POSIX PSE51 wrapper).

## Scope & Boundaries
**Covers:** §9.2.2.2–§9.2.2.3 State Management provided/required interfaces, §9.2.3 Log and Trace (full), §9.2.4 Core (full including memory resource interfaces), §9.2.5 Operating System Interface (full).

**Does NOT cover:** Communication category Functional Clusters — those begin in [[exp-swa-building-block-view-pp64-73]].

## Key Concepts
| Term | Definition |
|------|------------|
| **Logger** | Log and Trace interface representing a logger context (a named logging instance within a process). |
| **LogStream** | Interface for constructing a single log message by appending data using stream operators. |
| **DLT** | Diagnostic Log and Trace — the backend protocol used by Log and Trace for remote logging over a network. |
| **ara::log** | The AUTOSAR Adaptive Platform logging namespace/framework (short name: `log`). |
| **Core** | The Functional Cluster providing platform initialization/de-initialization, process termination, and memory management APIs. |
| **Result** | The standard AP error-handling type — wraps either a value or an error (similar to `std::expected`). |
| **MemoryResource** | Abstract interface for memory allocators (analogous to `std::pmr::memory_resource`). |
| **PolymorphicAllocator** | Allocator whose behavior depends on the MemoryResource it is constructed with. |
| **Operating System Interface** | The Functional Cluster wrapping the POSIX PSE51 profile for use by Adaptive Applications. |
| **POSIX PSE51** | The POSIX profile for multi-threaded real-time embedded applications; the OS API visible to Adaptive Applications. |

## Architecture

### Log and Trace (§9.2.3)
| Property | Value |
|----------|-------|
| Name | Log and Trace |
| ShortName | log |
| Category | Runtime |
| Daemon-based | No |

**Responsibilities:** Provides functionality to build and log messages of different severity. Adaptive Applications can be configured to forward log messages to various sinks: network, serial bus, console, and non-volatile storage.

### Core (§9.2.4)
| Property | Value |
|----------|-------|
| Name | Core |
| ShortName | core |
| Category | Runtime |
| Daemon-based | No |

**Responsibilities:** Provides functionality for initialization and de-initialization of the AUTOSAR Runtime for Adaptive Applications as well as termination of Processes. Also provides memory resource types.

### Operating System Interface (§9.2.5)
| Property | Value |
|----------|-------|
| Name | Operating System Interface |
| ShortName | n/a |
| Category | Runtime |
| Daemon-based | No |

**Responsibilities:** Provides services for implementing multi-threaded real-time embedded applications (Adaptive Applications) using the POSIX PSE51 profile. Supports Threads, scheduling control, shared resource primitives (Semaphores, memory locking), asynchronous signals, message passing, high-resolution timers/clocks. Note: POSIX PSE51 does not include filesystem APIs and does not provide means to execute/control Processes (that is Execution Management's role).

**Important:** A typical AP stack does not provide an actual implementation of the OS Interface because all functionality is already provided by the standard C++ library.

## Requirements
Not specified in source.

## API / Interface

### Log and Trace — Defined Interfaces

**Logger** (aapAPI, aapNativeInterface)
| Operation | Description |
|-----------|-------------|
| `IsEnabled()` | Check if the provided log level is enabled in the current configured log level. |
| `Log(MsgId, Params)` | Log a message modeled in the Manifest. |
| `LogDebug(): LogStream` | Create a LogStream object with Debug severity. |
| `LogError(): LogStream` | Create a LogStream object with Error severity. |
| `LogFatal(): LogStream` | Create a LogStream object with Fatal severity. |
| `LogInfo(): LogStream` | Create a LogStream object with Info severity. |
| `LogVerbose(): LogStream` | Create a LogStream object with Verbose severity. |
| `LogWarn(): LogStream` | Create a LogStream object with Warn severity. |
| `WithLevel(): LogStream` | Create a LogStream object with the provided log level. |

**LogOperations** (aapAPI, aapNativeInterface)
| Operation | Description |
|-----------|-------------|
| `CreateLogger(): Logger` | Creates a Logger object, holding the context registered in the logging framework. |
| `Arg()` | Create a wrapper object holding a value and optional name/unit. |
| `BinFormat()` | Conversion of integer to binary value (2's complement, width depends on type). |
| `HexFormat()` | Conversion of integer to hexadecimal value. |
| `remoteClientState()` | Fetch connection state from the DLT back-end of a possibly available remote client. |

**LogStream** (aapAPI, aapNativeInterface)
| Operation | Description |
|-----------|-------------|
| `operator<<()` | Write a value into the log message; multiple overloads for format control. |
| `Flush()` | Send out the current log buffer and initiate a new message stream (only needed if LogStream is reused within the same scope). |
| `WithLocation()` | Add source file location into the message. |

### Log and Trace — Provided Interfaces (Table 9.6)
| Interface | Requiring Functional Clusters |
|-----------|-------------------------------|
| Logger | Automotive API Gateway, Communication Management, Diagnostic Management, Execution Management, Intrusion Detection System Manager, Network Management, Persistency, Platform Health Management, Raw Data Stream, State Management, Time Synchronization, Update and Configuration Management, Vehicle Update and Configuration Management |

### Log and Trace — Required Interfaces (Table 9.7)
| Interface | Purpose |
|-----------|---------|
| ManifestAccessor | Read information about modeled messages from the Manifests |
| Non-volatile Storage (aapInternal) | Write log messages to non-volatile storage (e.g., filesystem) |
| TCP/IP Stack (aapInternal) | Write log messages to an IP-based network stream |
| Time Synchronization :: SynchronizedTimeBaseConsumer | Determine timestamps associated with log messages |

### Core — Defined Interfaces

**InitAndShutdown** (aapAPI, aapNativeInterface)
| Operation | Description |
|-----------|-------------|
| `Initialize()` | Initialize data structures and threads of the AUTOSAR Adaptive Runtime for Applications. Must be called before any interaction with the Runtime. |
| `Deinitialize()` | Destroy all data structures and threads of the AUTOSAR Adaptive Runtime for Applications. After this call, no interaction with the Runtime is possible. |

**ProcessTermination** (aapAPI, aapNativeInterface)
| Operation | Description |
|-----------|-------------|
| `Abort()` | Abort the current process. This function will never return to its caller. |
| `SetAbortHandler()` | Set a custom global abort handler function and return the previously installed one. |

**MemoryResource** (aapAPI, aapNativeInterface)
| Operation | Description |
|-----------|-------------|
| `allocate()` | Allocate specified amount of memory from this MemoryResource. |
| `deallocate()` | Deallocate memory from this MemoryResource. |
| `is_equal()` | Compare for equality with another MemoryResource. |
| `do_allocate()`, `do_deallocate()`, `do_is_equal()` | Virtual implementation hooks. |

**MonotonicBufferResource** (aapAPI, aapNativeInterface)
Special-purpose MemoryResource that releases allocated memory only when the resource is destroyed. Intended for very fast allocations when memory is used to build a few objects then released all at once.
Additional operations: `release()`, `upstream_resource()`

**SynchronizedPoolResource** (aapAPI, aapNativeInterface)
Special-purpose MemoryResource accessible from multiple threads without external synchronization. Allocation requests served from a collection of pools for different block sizes.
Additional operations: `options()`, `release()`, `upstream_resource()`

**UnsynchronizedPoolResource** (aapAPI, aapNativeInterface)
Special-purpose MemoryResource that is NOT thread-safe. Allocation requests served from a collection of pools for different block sizes.
Additional operations: `options()`, `release()`, `upstream_resource()`

**StandardMemoryResourceOperations** (aapAPI, aapNativeInterface)
| Operation | Description |
|-----------|-------------|
| `NewDeleteResource()` | Get a MemoryResource using the global `operator new` and `operator delete`. |
| `NullMemoryResource()` | Get a MemoryResource that performs no allocation. |

**DefaultMemoryResourceOperations** (aapAPI, aapNativeInterface)
| Operation | Description |
|-----------|-------------|
| `GetDefaultResource()` | Get the default MemoryResource. |
| `SetDefaultResource()` | Set the default MemoryResource to be used. |

**PolymorphicAllocator** (aapAPI, aapNativeInterface)
An allocator whose allocation behavior depends on the MemoryResource from which it is constructed.
| Key Operations | Description |
|----------------|-------------|
| `allocate()` / `deallocate()` | Standard allocator operations. |
| `allocate_bytes()` / `deallocate_bytes()` | Allocate/free raw aligned memory. |
| `allocate_object()` / `deallocate_object()` | Allocate/free raw memory suitable for an object or array. |
| `construct()` / `destroy()` | Construct/destroy an object in allocated storage. |
| `new_object()` / `delete_object()` | Allocate+construct / destroy+deallocate an object. |
| `resource()` | The underlying MemoryResource. |
| `select_on_container_copy_construction()` | Create a new PolymorphicAllocator for use by container copy constructor. |

**Result** (aapAPI, aapNativeInterface)
The standard AP error-handling datatype. Wraps either a value or an error. Used as the standard mechanism to return values from APIs that may fail.
| Operation | Description |
|-----------|-------------|
| `Value()` / `operator*()` / `operator->()` | Access the contained value. |
| `Error()` | Access the contained error. |

### Core — Provided/Required Interfaces
Core currently provides no interfaces to other Functional Clusters and requires no interfaces.

### Operating System Interface — Defined Interfaces

**OperatingSystemInterface** (aapAPI, aapNativeInterface)
Represents the POSIX PSE51 profile — the API for Adaptive Applications. Not detailed further in this document.

### Operating System Interface — Provided Interfaces (Table 9.8)
| Interface | Requiring Functional Clusters |
|-----------|-------------------------------|
| OperatingSystemInterface | Communication Management |

### Operating System Interface — Required Interfaces (Table 9.9)
| Interface | Purpose |
|-----------|---------|
| Single-Process POSIX API (aapInternal, OS) | POSIX PSE51 profile services, e.g., Threads |

## Behavior & Constraints
- Log and Trace is not daemon-based — the logging library runs in the application process context, with the backend (DLT daemon or similar) running separately.
- Logger contexts are automatically registered against the logging back-end during creation and automatically de-registered during process shutdown.
- `Core::Initialize()` must be called before any interaction with the AUTOSAR Adaptive Runtime for Applications; `Core::Deinitialize()` must be called before process exit.
- `Core::Abort()` will never return to its caller — it terminates the process abnormally.
- POSIX PSE51 and the OS Interface do not provide any means to execute and control Processes — that is exclusively Execution Management's role.
- A typical AP stack does not provide an actual OS Interface implementation; the standard C++ library already provides the PSE51 functionality.
- `MemoryResource` types follow the C++ `std::pmr` pattern — `do_allocate/do_deallocate/do_is_equal` are the virtual hooks; `allocate/deallocate/is_equal` are the public non-virtual interface.

## Rationale & Design Notes
**Log and Trace** is deliberately not daemon-based, meaning the logging library is linked into every application process. This avoids the overhead and latency of IPC for the hot logging path. The DLT back-end connection (for remote log collection) is managed by the library transparently; `remoteClientState()` allows applications to check if a remote DLT client is connected, enabling conditional verbose logging.

**Core** is the platform's analog to the C++ runtime initialization. The explicit `Initialize()` / `Deinitialize()` lifecycle ensures the AP's internal thread pools, communication registrations, and memory resources are properly set up and torn down in a controlled order — this is important for deterministic shutdown in safety-critical systems. The `Result` type is the AP's answer to exception-free error handling in C++, following the general automotive preference for explicit error codes over exceptions.

The three `MemoryResource` types (Monotonic, SynchronizedPool, UnsynchronizedPool) follow the `std::pmr` design from C++17, giving applications fine-grained control over allocation strategies without the overhead of the default heap. `MonotonicBufferResource` is particularly useful for request-scoped allocations where all memory is freed at once.

**Operating System Interface** as a "do nothing" Functional Cluster (the stack provides no actual implementation) is architecturally honest: it formalizes the fact that the POSIX PSE51 API is part of the platform's public contract with applications, even though the implementation comes from the OS itself. This makes the dependency explicit in the architecture model.

## Implementation Notes for C++
- `ara::log::CreateLogger()` is the entry point for all logging — call once per application context (typically one per process or named subsystem).
- `LogStream` objects returned by `LogInfo()` etc. are typically used as temporaries with `<<` operators; `Flush()` is only needed for explicit buffer control.
- `ara::core::Initialize()` should be the first call in `main()`; `ara::core::Deinitialize()` should be called before `return` from `main()`.
- `ara::core::Result<T>` should be checked with `.Value()` only after confirming no error, or use `.Error()` / pattern matching.
- Use `ara::core::PolymorphicAllocator` with `ara::core::SynchronizedPoolResource` for multi-threaded container allocations; use `UnsynchronizedPoolResource` for single-threaded hot paths.

## Open Points / TBDs
Not specified in source.

## Cross-References
- **Source:** AUTOSAR_AP_EXP_SWArchitecture R25-11, §9.2.2.2–§9.2.5 (pp. 54–63)
- **Related specs:** AUTOSAR_FO_PRS_LogAndTraceProtocol, AUTOSAR_AP_SWS_CommunicationManagement
- **Implements:**
- **ARXML:**