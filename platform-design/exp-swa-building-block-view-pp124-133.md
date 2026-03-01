---
title: "Building Block View — Safety Category, Platform Health Management, Safe Hardware Acceleration"
slug: "exp-swa-building-block-view-pp124-133"
doc_source: "AUTOSAR_AP_EXP_SWArchitecture"
doc_version: "R25-11"
doc_type: "EXP"
page_range: "124-133"
section_ids: ["9"]
cluster: "PlatformDesign"
tags: ["Safety", "Platform-Health-Management", "PHM", "Safe-Hardware-Acceleration", "SHWA", "SupervisedEntity", "RecoveryAction", "WatchdogInterface", "alive-supervision", "deadline-supervision", "logical-supervision", "Checkpoint", "hardware-acceleration", "TaskHandler", "Queue", "Device", "GPU", "CPU", "GPGPU"]
related: ["exp-swa-building-block-view-pp114-123"]
depends_on: []
implements: []
arxml_refs: []
uml_artifacts:
  - figure: "Figure 9.75 Users of the Intrusion Detection System Manager interfaces"
    extraction_method: "pending_vision"
  - figure: "Figure 9.76 Interfaces required by Intrusion Detection System Manager"
    extraction_method: "pending_vision"
  - figure: "Figure 9.77 Interfaces of Firewall"
    extraction_method: "pending_vision"
  - figure: "Figure 9.78 Interfaces required by Firewall"
    extraction_method: "pending_vision"
  - figure: "Figure 9.79 Functional Clusters in category Safety"
    extraction_method: "pending_vision"
  - figure: "Figure 9.80 Interfaces for supervision (SupervisedEntity)"
    extraction_method: "pending_vision"
  - figure: "Figure 9.81 Interfaces for recovery (RecoveryAction)"
    extraction_method: "pending_vision"
  - figure: "Figure 9.82 Interfaces for watchdog handling (WatchdogInterface)"
    extraction_method: "pending_vision"
  - figure: "Figure 9.83 Users of the SupervisedEntity interface"
    extraction_method: "pending_vision"
  - figure: "Figure 9.84 Interfaces required by Platform Health Management"
    extraction_method: "pending_vision"
  - figure: "Figure 9.85 Interfaces for hardware accelerated execution"
    extraction_method: "pending_vision"
  - figure: "Figure 9.86 Device and related interfaces of Safe Hardware Acceleration"
    extraction_method: "pending_vision"
status: "extracted"
extraction_date: "2026-02-28"
confidence: "high"
notes: "IDSM provided interfaces table and Firewall required interfaces also covered at the start of this chunk."
---

# Building Block View — Safety Category, Platform Health Management, Safe Hardware Acceleration

## Purpose
This chunk covers the completion of IDSM provided/required interfaces and Firewall required interfaces, then the full Safety category: Platform Health Management (alive, deadline, and logical supervision; RecoveryAction; WatchdogInterface; provided/required interfaces) and Safe Hardware Acceleration (hardware accelerated execution interfaces, device selection interfaces).

## Scope & Boundaries
**Covers:** §9.5.2.2–§9.5.2.3 IDSM provided/required interfaces, §9.5.3.2–§9.5.3.3 Firewall provided/required interfaces, §9.6 Safety category, §9.6.1 Platform Health Management (full), §9.6.2 Safe Hardware Acceleration (defined interfaces — TaskHandler, Queue, Platform, Event, Device, DeviceMonitor, DeviceSelector).

**Does NOT cover:** Safe Hardware Acceleration common interfaces (continued beyond p.133 in the source document). Configuration, Diagnostics categories — not covered in chunks 1–17.

## Key Concepts
| Term | Definition |
|------|------------|
| **Platform Health Management (PHM)** | AP Functional Cluster performing alive, deadline, and logical supervision of Processes in safety-critical setups; reports failures to State Management. |
| **SupervisedEntity** | Interface through which a supervised Process reports checkpoints to PHM. |
| **RecoveryAction** | Interface through which PHM triggers recovery in State Management upon supervision failure. |
| **WatchdogInterface** | Platform Extension interface for controlling the hardware watchdog; PHM calls it cyclically. |
| **Alive Supervision** | Checks that a supervised entity is not running too frequently and not too rarely. |
| **Deadline Supervision** | Checks that steps in a supervised entity are executed within configured minimum and maximum time. |
| **Logical Supervision** | Checks that the control flow during execution matches the designed control flow. |
| **Checkpoint** | A named point in the control flow reported by a supervised entity to PHM via `ReportCheckpoint()`. |
| **Safe Hardware Acceleration (SHWA)** | AP Functional Cluster offering a mechanism to utilize hardware acceleration for tasks executed in parallel (GPU, CPU, accelerator). |
| **TaskHandler** | SHWA interface for handling task execution on a selected Device. |
| **Queue** | SHWA interface for parallel processing on a selected Device. |
| **Device** | SHWA interface for querying device capabilities (CPU, GPU, accelerator). |
| **DeviceSelector** | SHWA interface/functor for selecting an appropriate device. |

## Architecture

### Platform Health Management (§9.6.1)
| Property | Value |
|----------|-------|
| Name | Platform Health Management |
| ShortName | phm |
| Category | Safety |
| Daemon-based | Yes |

**Responsibilities:** Performs alive, logical, and deadline supervision of Processes in safety-critical setups and reports failures to State Management. Also controls the Watchdog that in turn supervises PHM itself.

State Management and Execution Management are fundamental Functional Clusters that must run and work properly in any case. Therefore, PHM **shall always supervise** the corresponding Processes for State Management and Execution Management. Supervision failures in these Processes shall be recovered by a reset of the Machine (because the normal way of error recovery via SM and EM is no longer reliable).

### Safe Hardware Acceleration (§9.6.2)
| Property | Value |
|----------|-------|
| Name | Safe Hardware Acceleration |
| ShortName | shwa |
| Category | Safety |
| Daemon-based | No |

**Responsibilities:** Offers a mechanism to utilize hardware acceleration for different tasks which can be executed in parallel.

## Requirements
Not specified in source.

## API / Interface

### IDSM — Provided Interfaces (Table 9.22)
| Interface | Requiring Functional Clusters |
|-----------|-------------------------------|
| EventReporter | Communication Management, Diagnostic Management, Firewall |

### IDSM — Required Interfaces (Table 9.23)
| Interface | Purpose |
|-----------|---------|
| TCP/IP Stack (aapInternal) | Propagate qualified security events via the IDS protocol |
| Cryptography :: CryptoStack | Sign security events |
| Execution Management :: ExecutionClient | Report execution state |
| IDSM :: ContextDataProvider | Let application modify context data for security events |
| IDSM :: QualifiedEventsReceiver | Notify about qualified events |
| IDSM :: TimestampProvider | Let application provide a timestamp for security events |
| Log and Trace :: Logger | Log standardized messages |
| Time Synchronization :: SynchronizedTimeBaseConsumer | Determine timestamps of security events |

### Firewall — Required Interfaces (Table 9.24)
| Interface | Purpose |
|-----------|---------|
| TCP/IP Stack (aapInternal) | Enable/disable firewall rules |
| Execution Management :: ExecutionClient | Report execution state |
| IDSM :: EventReporter | Report standardized security events for blocked messages |

### Platform Health Management — Supervision Interfaces

**SupervisedEntity** (aapAPI, aapPortInterface — Meta-model: PhmSupervisedEntityInterface)
| Operation | Description |
|-----------|-------------|
| `ReportCheckpoint()` | Report an occurrence of a checkpoint to PHM. |

### Platform Health Management — Recovery Interfaces

**RecoveryAction** (aapAPI, aapPortInterface — Meta-model: PhmRecoveryActionInterface)
Uses Offer/StopOffer pattern. Used by State Management.
| Operation | Description |
|-----------|-------------|
| `Offer()` | Enable potential invocations of the callback RecoveryHandler(). |
| `StopOffer()` | Disable potential invocations of RecoveryHandler(). |
| `RecoveryHandler()` (aapCallbackMethod) | Callback invoked by PHM upon a supervision failure. Handler invocation must be enabled before using Offer(). |

### Platform Health Management — Watchdog Interfaces

**WatchdogInterface** (aapNativeInterface, aapPlatformExtension)
Platform extension interface for controlling the hardware watchdog. Realized by the OEM-provided watchdog driver.
| Operation | Description |
|-----------|-------------|
| `AliveNotification()` | Called cyclically by PHM in configurable cycle time. If PHM does not report aliveness in the configured time, WatchdogInterface shall initiate watchdog reaction. Note: this cycle time may differ from the actual hardware watchdog trigger cycle time. |
| `FireWatchdogReaction()` | Initiate an error reaction of the hardware watchdog. |

### Platform Health Management — Provided Interfaces (Table 9.25)
| Interface | Requiring Functional Clusters |
|-----------|-------------------------------|
| RecoveryAction | State Management |
| SupervisedEntity | Diagnostic Management, Execution Management, State Management, Time Synchronization, Update and Configuration Management |

### Platform Health Management — Required Interfaces (Table 9.26)
| Interface | Purpose |
|-----------|---------|
| ManifestAccessor | Read information about SupervisedEntities from Manifests |
| Execution Management :: ExecutionClient | Report state of daemon process to Execution Management |
| Log and Trace :: Logger | Log standardized messages |
| PHM :: WatchdogInterface | Control the hardware watchdog |
| PHM :: RecoveryAction | PHM uses this interface to trigger failure recovery (State Management implements the callback) |

### Safe Hardware Acceleration — Defined Interfaces

**TaskHandler** (aapAPI, aapNativeInterface)
Handles task execution on the selected Device.
| Operation | Description |
|-----------|-------------|
| `Create()` | Constructor. |
| `ParallelFor()` | Execute in parallel with one work-item per array index on the selected Device. Can only be executed within a submitted task to Queue. |
| `SingleTask()` | Execute once on the selected Device. |

**Queue** (aapAPI, aapNativeInterface)
Provides functionality for parallel processing on the selected Device.
| Operation | Description |
|-----------|-------------|
| `Create()` | Create a new Queue. |
| `GetDevice()` | Get the device bound to the Queue. |
| `IsInOrder()` | Get if the Queue tasks execution is ordered. |
| `Submit()` | Submit a task to the Device for execution. |
| `Wait()` | Perform a blocking wait for the completion of all enqueued tasks in the Queue. |

**Platform** (aapAPI, aapNativeInterface)
Interface for querying the available Devices.
| Operation | Description |
|-----------|-------------|
| `GetDevices()` | Get the available Devices. |
| `GetPlatforms()` | Get the available Platforms. |

**Event** (aapAPI, aapNativeInterface)
Manages task execution dependencies.
| Operation | Description |
|-----------|-------------|
| `Create()` | Create a new Event. |
| `GetWaitList()` | Get the events that this Event waits for in the dependency graph. |
| `Wait()` | Block until all commands associated with this Event and any dependent events have completed. |
| `Wait(eventList)` | Behaves as if calling Wait on each event in the event list. |

**Device** (aapAPI, aapNativeInterface)
| Operation | Description |
|-----------|-------------|
| `Create()` | Constructor. |
| `IsAccelerator()` | Check if this device is a hardware accelerator. |
| `IsCpu()` | Check if this device is a CPU. |
| `IsGpu()` | Check if this device is a GPU. |

**DeviceMonitor** (aapAPI, aapNativeInterface)
| Operation | Description |
|-----------|-------------|
| `Create()` | Constructor. |
| `Status()` | Get the device status. |

**DeviceSelector** (aapAPI, aapNativeInterface)
| Operation | Description |
|-----------|-------------|
| `operator()(): void` | Device selector functor. |
| `SelectDevice()` | Select an appropriate device. |

**GpuSelector**, **CpuSelector**, **AcceleratorSelector** (aapAPI, aapNativeInterface)
Specialized device selector types for GPU, CPU, and hardware accelerator selection respectively.

## Behavior & Constraints
- All three supervision types (Alive, Deadline, Logical) can be used independently and are performed based on reporting of Checkpoints by the supervised entity.
- PHM shall always supervise SM and EM processes; supervision failures in SM or EM shall trigger Machine reset (not recoverable via normal SM/EM mechanisms).
- `WatchdogInterface::AliveNotification()` is called cyclically at a configurable rate by PHM — if PHM itself fails (stops calling `AliveNotification()`), the hardware watchdog will trigger independently.
- `RecoveryAction::RecoveryHandler()` is invoked by PHM upon supervision failure; the handler invocation must be enabled via `Offer()` before PHM can call it.
- `Queue::Submit()` submits work to the device; work items submitted to the same Queue may or may not execute in order depending on `IsInOrder()`.
- `TaskHandler::ParallelFor()` can only be called within a submitted task to a Queue — it dispatches parallel work items from within an already-submitted task.

## Rationale & Design Notes
PHM's mandatory supervision of SM and EM reflects a fundamental safety architecture decision: these two components form the "nervous system" of the AP — if either fails, the normal error recovery path (SM requests Execution Management to restart a process) is no longer available. The only safe response is a hardware reset via the watchdog. This creates a supervision chain: hardware watchdog → PHM → (SM + EM) → all other processes.

The WatchdogInterface as a Platform Extension (not a standardized API) reflects that hardware watchdog implementations vary significantly across automotive SoCs. By making it a Platform Extension, the AUTOSAR standard enables OEMs to provide their hardware-specific watchdog driver while PHM provides the uniform supervision logic on top.

The three-type supervision model (Alive/Deadline/Logical) covers different failure modes:
- **Alive** — detects deadlock (process stops running) and runaway (process runs too often)
- **Deadline** — detects timing violations between checkpoints (performance regression or timing anomalies)
- **Logical** — detects control flow deviations (unexpected execution paths, indicating bugs or corruption)

Safe Hardware Acceleration's design follows the SYCL/OpenCL programming model (Platform → Device → Queue → Task), providing a standardized interface layer over heterogeneous hardware acceleration platforms (GPU, FPGA, custom accelerators). This enables Adaptive Applications to use hardware acceleration in a portable way. The "Safe" prefix indicates that the design considers the safety implications of hardware acceleration in automotive contexts.

The Event dependency graph in SHWA (`GetWaitList()`) enables the expression of complex task dependency chains — task A must complete before task B starts — without requiring the application to implement its own synchronization. This is critical for correct GPU/accelerator programming where explicit synchronization is essential for data consistency.

## Implementation Notes for C++
- `Queue::Submit()` is non-blocking — it enqueues work; `Queue::Wait()` blocks until all enqueued work completes.
- `TaskHandler::ParallelFor()` is analogous to `std::for_each` with parallel execution policy — each loop iteration runs as an independent work item on the Device.
- Device selectors (GpuSelector, CpuSelector, AcceleratorSelector) can be passed to Queue/Platform factory functions to select the appropriate device type automatically.
- `SupervisedEntity::ReportCheckpoint()` must be called from the supervised Process (not from another process) — PHM associates checkpoint reports with the calling process.
- `RecoveryAction` instances are created by State Management using the Manifest-configured PhmRecoveryActionInterface; SM must call `Offer()` before PHM can invoke `RecoveryHandler()`.

## Open Points / TBDs
- Safe Hardware Acceleration common interfaces (Figure 9.87 and 9.88 referenced in source at p.131 but not yet reached in this chunk range) extend beyond p.133.

## Cross-References
- **Source:** AUTOSAR_AP_EXP_SWArchitecture R25-11, §9.5.2.2–§9.6.2.1 (pp. 124–133)
- **Related specs:** AUTOSAR_FO_PRS_IntrusionDetectionSystem
- **Implements:**
- **ARXML:**
