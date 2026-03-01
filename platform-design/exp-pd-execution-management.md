---
title: "Execution Management"
slug: "exp-pd-execution-management"
doc_source: "AUTOSAR_AP_EXP_PlatformDesign"
doc_version: "R25-11"
doc_type: "EXP"
page_range: "37-39"
section_ids: ["6", "6.1", "6.2", "6.3", "6.4", "6.5"]
cluster: "PlatformDesign"
tags: ["Execution-Management", "ara::exec", "startup", "shutdown", "ResourceGroup", "FunctionGroup", "Trusted-Platform", "Trust-Anchor", "HSM", "chain-of-trust", "authenticated-startup", "freedom-from-interference"]
related: ["exp-pd-operating-system", "exp-pd-state-management", "exp-pd-architecture-overview", "exp-pd-manifest-design"]
depends_on: ["exp-pd-operating-system"]
implements: []
arxml_refs: ["ExecutionManifest", "MachineManifest"]
uml_artifacts: [{"figure": "Figure 6.1", "description": "AP start-up sequence", "extraction_method": "pending_vision"}]
status: "extracted"
extraction_date: "2026-02-28"
confidence: "high"
notes: ""
---

# Execution Management

## Purpose
Execution Management (EM) is the Functional Cluster responsible for all aspects of system execution management on the AUTOSAR Adaptive Platform. It initialises the platform, manages the ordered startup and shutdown of all Functional Clusters and Adaptive Applications, configures resource limitations, and can establish a Trusted Platform by authenticating executables before launching them.

## Scope & Boundaries
Covers platform lifecycle startup (§6.2), EM responsibilities (§6.3), resource limitation via ResourceGroups (§6.4), and the Trusted Platform / chain-of-trust mechanism (§6.5). EM does **not** perform runtime scheduling of applications — that is the responsibility of the [[exp-pd-operating-system|Operating System]]. EM does **not** decide which applications start or when — that policy belongs to [[exp-pd-state-management|State Management]] via Function Group States.

## Key Concepts
| Term | Definition |
|------|------------|
| **Execution Management (EM)** | The first AP process launched by the OS; manages platform and application lifecycle |
| **Executable** | A binary file on the filesystem; corresponds to one or more Process configurations |
| **Process** | An OS-level process instantiated from an Executable; the unit EM manages |
| **ResourceGroup** | Named OS resource quota (CPU time, memory) to which processes are assigned |
| **FunctionGroup** | A group of applications whose lifecycle state is changed together; controlled by State Management |
| **FunctionGroupState** | A named state within a FunctionGroup; EM starts/stops processes based on these states |
| **Trusted Platform** | A platform property ensuring all executed code has authenticated origin |
| **Trust Anchor** | The root of trust (e.g., a public key in non-modifiable persistent memory or HSM); the starting point for the chain of trust |
| **Chain of Trust** | A sequence of authenticated hand-offs from the Trust Anchor through bootloader, OS, EM, and finally each AA |
| **HSM** | Hardware Security Module — secure hardware that can store keys and perform authentication |
| **Authenticated Startup** | EM feature that validates authenticity and integrity of each Application before launching it |

## Architecture
EM is the **initial process** launched by the OS after boot. It then launches all other Functional Cluster processes in the correct order, followed by Adaptive Applications. Figure 6.1 (pending vision extraction) shows the AP start-up sequence.

EM works in conjunction with the [[exp-pd-operating-system|OS]] to configure run-time scheduling. It reads both the Machine Manifest and the Execution Manifest (see [[exp-pd-manifest-design]]) to determine startup order and dependencies. [[exp-pd-state-management|State Management]] then takes over policy control by requesting FunctionGroup state changes, which EM acts upon.

## Requirements
| Req ID | Requirement | Rationale |
|--------|-------------|-----------|
| — | EM must be launched as the AP's initial process after OS init | EM controls all subsequent process creation |
| — | EM must determine startup order from Execution Manifest and Machine Manifest | Dependencies declared in manifests govern safe startup ordering |
| — | EM must support ResourceGroups to limit CPU and memory per application | Freedom from interference — a misbehaving app must not starve others |
| — | EM must support authenticated startup (optional) | Establishes Trusted Platform; prevents unauthorised code execution |
| — | EM must not be responsible for runtime scheduling | Scheduling is the OS's responsibility; EM only configures OS scheduling parameters |

## API / Interface
| Element | Kind | Description |
|---------|------|-------------|
| `ara::exec` | C++ namespace | ARA interface for Execution Management interactions |
| FunctionGroup State change service | Service | State Management commands EM to set FunctionGroup states; EM responds by starting/stopping processes |

## Behavior & Constraints

### System Startup Sequence
1. OS is initialised and boots.
2. EM is launched as the **first platform process**.
3. EM launches all Adaptive Platform Foundation processes (other FCs) in dependency order.
4. Once Foundation is up, EM launches Adaptive Application processes.
5. Startup order is derived from the Machine Manifest and Execution Manifest declarations.

An Adaptive Application may consist of multiple **Executable** elements (typically one executable file each). Each Executable may have multiple **Process configurations**.

### Authenticated Startup (optional)
- EM can optionally authenticate every Application before launching it.
- Starting from a Trust Anchor, each step in the boot chain authenticates the next component before launching it.
- Example chain: Trust Anchor → bootloader → OS → EM → each AA executable.
- If authentication fails for an executable, EM can optionally prevent its launch.
- The entity performing authentication at each step must itself have been authenticated by an already-trusted entity (e.g., the previously launched process or an HSM).
- If the Crypto API is used to verify authentication, the Crypto API itself must first be authenticated by a trusted entity.

### EM Responsibilities (§6.3)
1. **Platform Lifecycle Startup** — initialise the AP and deployed Applications.
2. **Application Lifecycle Management** — ordered startup and shutdown; derives ordering from declared execution dependencies.
3. **State Management Support** — after startup, EM provides a service allowing SM to control lifecycle by changing FunctionGroup States.

### Resource Limitation (§6.4)
- Each application's processes are assigned to one or more **ResourceGroups**.
- Each ResourceGroup enforces a limit on CPU time and/or memory.
- This prevents an incorrectly behaving application from consuming resources at the expense of other applications (freedom from interference).

## Rationale & Design Notes
The decision to have EM as the **first** process (rather than a daemon started later) ensures that all subsequent process launches can be authenticated and resource-limited from the very beginning. Without this, an early-launched malicious or faulty process could compromise later ones.

The separation of **policy** (which state to be in — owned by State Management) from **mechanism** (how to start/stop processes — owned by EM) is a classic separation-of-concerns design. This makes the State Management implementation project-specific (as it must be, since system state depends on vehicle architecture) while EM remains a standardised, reusable component.

The Trust Anchor concept (§6.5) is deliberately flexible regarding implementation: it can be a public key in fused ROM, a key stored in an HSM, or any other secure storage mechanism. AP specifies the concept and requirements but leaves the concrete mechanism to the system designer, who is responsible for ensuring the chain of trust is never broken.

## Implementation Notes for C++
- Application processes interact with EM via `ara::exec` namespace APIs.
- EM is itself not bound to ARA (it uses OS-level APIs to create processes); only AA interactions with EM go through ARA.

## Open Points / TBDs
Not specified in source.

## Cross-References
- **Source:** AUTOSAR_AP_EXP_PlatformDesign R25-11, §6
- **Related specs:**
  - AUTOSAR_AP_SWS_ExecutionManagement [6] — normative EM specification
  - AUTOSAR_AP_TPS_ManifestSpecification [5] — Execution Manifest and Machine Manifest model
  - AUTOSAR_AP_SWS_StateManagement [9] — FunctionGroup State interface
- **Implements:** N/A
- **ARXML:** ExecutionManifest, MachineManifest
