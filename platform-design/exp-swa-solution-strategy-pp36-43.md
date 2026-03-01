---
title: "Solution Strategy (cont.) — Plugin Variants, Offer/StopOffer, Deployment"
slug: "exp-swa-solution-strategy-pp36-43"
doc_source: "AUTOSAR_AP_EXP_SWArchitecture"
doc_version: "R25-11"
doc_type: "EXP"
page_range: "36-43"
section_ids: ["8"]
cluster: "PlatformDesign"
tags: ["Plugin", "Offer-StopOffer", "Manifest", "dynamic-library", "deployment", "incremental-deployment", "Execution-Manifest", "verification", "Demonstrator", "ara-com", "std-function", "skeleton"]
related: ["exp-swa-solution-strategy", "exp-swa-building-block-view-pp44-53"]
depends_on: []
implements: []
arxml_refs: []
uml_artifacts:
  - figure: "Figure 8.6 Excerpt of Meta-Model (Generated Plugin)"
    extraction_method: "pending_vision"
  - figure: "Figure 8.7 Example of Configuration in the Manifest (Generated Plugin)"
    extraction_method: "pending_vision"
  - figure: "Figure 8.8 Example of Plugin Class Structure (Generated Plugin)"
    extraction_method: "pending_vision"
  - figure: "Figure 8.9 Excerpt of Meta-Model (Dynamic Library)"
    extraction_method: "pending_vision"
  - figure: "Figure 8.10 Variants of the Offer/StopOffer Pattern"
    extraction_method: "pending_vision"
  - figure: "Figure 8.11 Variant 1 - Skeleton Approach (sequence)"
    extraction_method: "pending_vision"
  - figure: "Figure 8.12 Variant 2 - std::function (sequence)"
    extraction_method: "pending_vision"
status: "extracted"
extraction_date: "2026-02-28"
confidence: "high"
notes: ""
---

# Solution Strategy (cont.) — Plugin Variants, Offer/StopOffer, Deployment

## Purpose
This continuation of §8 covers the three Plugin configuration variants (Reference to Class, Generated Plugin Definition, Dynamic Library), the Offer/StopOffer design pattern in detail (both Skeleton and std::function variants with full API specification), the incremental deployment model, and the verification/validation approach using the AP Demonstrator.

## Scope & Boundaries
**Covers:** §8.5.5.3.7 Plugin configuration variants, §8.5.6 Offer/StopOffer pattern (purpose, applicability, class structure, behavior, consequences, examples), §8.6 Deployment model, §8.7 Verification and Validation.

**Does NOT cover:** The Platform Extension types introduction (Callout/Callback) — see [[exp-swa-solution-strategy]]. Building block internals — see [[exp-swa-building-block-view-pp44-53]].

## Key Concepts
| Term | Definition |
|------|------------|
| **Plugin (Reference to Class)** | Plugin configuration variant where the Manifest specifies the fully qualified C++ class name of the implementation. |
| **Generated Plugin Definition** | Plugin configuration variant where tooling generates a header file defining a class with a unique name derived from the Manifest shortName path; OEM implements the generated class. |
| **Dynamic Library** | Plugin configuration variant where the implementation is a shared library (`.so`/`.dll`) referenced from the Manifest; loaded at runtime without code generation. |
| **Offer/StopOffer** | A design pattern that decouples object construction from the ability to receive asynchronous callbacks; guards against race conditions during initialization. |
| **Skeleton Approach (Variant 1)** | Offer/StopOffer using inheritance from an abstract base class with pure virtual callback functions. |
| **std::function Approach (Variant 2)** | Offer/StopOffer using a concrete class with `RegisterCallback()` accepting a `std::function`. |
| **Incremental Deployment** | Deployment model where resources and communication paths are managed dynamically, enabling short iteration cycles and explorative development. |
| **Execution Manifest** | Configuration artifact that constrains dynamic behavior of applications at runtime (e.g., limits memory allocation patterns, service discovery). |
| **AP Demonstrator** | A dedicated implementation of the Adaptive Platform standard used to validate requirements and verify the abstract software design. |

## Architecture
Plugins, the Offer/StopOffer pattern, and the incremental deployment model are cross-cutting concerns that appear in multiple Functional Clusters throughout the platform. The patterns described here provide the design vocabulary used consistently across the building block descriptions in §9.

## Requirements
Not specified in source.

## API / Interface

### Offer/StopOffer — Variant 1 (Skeleton Approach)

```cpp
// ServiceSkeleton (abstract base class — defined by AP)
ara::core::Result<void> Offer() final noexcept;
void StopOffer() final noexcept;
virtual void ServiceOperation() = 0;  // pure virtual — implemented by application

// ServiceImpl (application-provided)
void ServiceOperation() override;
// Destructor MUST call StopOffer()
```

### Offer/StopOffer — Variant 2 (std::function)

```cpp
// Service (concrete class — defined by AP)
void RegisterCallback(std::function<T()> function);
ara::core::Result<void> Offer() final noexcept;
void StopOffer() final noexcept;
```

### Offer() specification
```cpp
ara::core::Result<void> Offer() final noexcept;
// - Shall ignore repeated calls without intervening StopOffer
// - May report errors via Result (e.g., daemon not available)
// - Application is responsible for retry or termination on error
```

### StopOffer() specification
```cpp
void StopOffer() final noexcept;
// - Shall ignore repeated calls without intervening Offer
// - Does not return a Result (not expected to fail recoverably)
// - BLOCKS until any in-progress callback has completed
// - After return: safe to free resources required by the callback
```

## Behavior & Constraints

### 8.5.5.3.7 Plugin Configuration Variants

**Variant 1: Reference to Class**
- Meta-class `XYPluginConfiguration` has an `implementation: ClassNameString` attribute naming the fully qualified C++ class.
- Manifest entries specify multiple plugin configurations, each referencing a concrete class.
- Tooling generates registration code linking the class to its identifier (shortName).
- **Pros:** High flexibility in naming/namespace; immediate compiler/linker feedback for missing implementations.
- **Cons:** Implementation class names appear in the Manifest (couples toolchain to class names).

**Variant 2: Generated Plugin Definition**
- Meta-class `XYPluginConfiguration` has no implementation reference attribute.
- Tooling generates a header file per plugin configuration; class name is derived from the full qualified shortName path in the Manifest.
- OEM provides an implementation file for the generated class (similar to Callout pattern).
- Tooling also generates registration code.
- **Pros:** No implementation class references in Manifest; immediate compiler/linker feedback.
- **Cons:** No naming/namespace flexibility; implementations may not be directly reusable across projects.

**Variant 3: Dynamic Library**
- Meta-class `XYPluginConfiguration` references a `DynamicLibrary` (an `ARElement`).
- The `DynamicLibrary` is packaged as a separate file in the Software Package.
- The AP loads the library dynamically at runtime; no generated registration code required.
- Requires OS support for dynamic libraries.
- **Pros:** No code generation required; high naming/namespace flexibility.
- **Cons:** Missing/malformed implementation only detected at runtime; complicates safety analysis (code identity not statically provable); cannot be used with statically linked binaries.

### 8.5.6 Offer/StopOffer Pattern

**Purpose:** Controls when asynchronous callbacks may be invoked on an object. Decouples the object lifecycle from callback availability. Guards against race conditions where callbacks might fire before the object is fully initialized.

**Applicability:** Use when handling of asynchronous callbacks must be decoupled from callback registration or object lifetime.

**Variant 1 — Skeleton Approach:**
- Abstract base class (`ServiceSkeleton`) provides `Offer()` and `StopOffer()` (both `final`).
- Pure virtual function(s) define callback signature(s).
- Application provides concrete derived class implementing the callbacks.
- **Race condition risk:** Destructor must call `StopOffer()`. Object must not be moved while in offered state.
- Mitigation: Either disable move constructor/assignment, or introduce a Violation if move is called in offered state.

**Variant 2 — std::function:**
- Concrete class (`Service`) — marked `final`.
- `RegisterCallback(function)` registers a `std::function`.
- `Offer()` and `StopOffer()` control invocation enablement.

**Sequence (Variant 1):**
1. Application calls `Offer()` → AP notifies of offer → AP enables service requests
2. Loop: client calls service → AP invokes `ServiceOperation()` on ServiceImpl
3. Application calls `StopOffer()` → AP disables service requests → AP notifies of stop

**Sequence (Variant 2):**
1. Application calls `RegisterCallback(function)`
2. Application calls `Offer()` → AP notifies → AP enables service requests
3. Loop: client requests service → AP calls `executeCallback()` → `operator()`
4. Application calls `StopOffer()` → AP disables requests → AP notifies

**Consequences:**
- More setup required (two separate calls: register callback + enable invocations).
- Variant 1 has small virtual function overhead.
- Both variants: events/notifications before registration or after unregistration are lost.

**Examples:**
- Generated skeleton for ara::com service interfaces
- SecurityAccess and many other APIs in Diagnostic Management
- RecoveryAction in Platform Health Management

### 8.6 Deployment
The AP supports **incremental deployment** — dynamic resource and communication management enabling short iteration cycles and explorative development. For production delivery, the Execution Manifest constrains dynamic behavior to support safety qualification.

Examples of reduced behavioral dynamics for production:
- Pre-determination of the service discovery process
- Restriction of dynamic memory allocation to the startup phase only
- Fair scheduling policy in addition to priority-based scheduling
- Fixed allocation of processes to CPU cores
- Access to pre-existing files in the file system only
- Constraints for AP API usage by applications
- Execution of authenticated code only

### 8.7 Verification and Validation
The AUTOSAR Adaptive Platform uses a dedicated implementation — the **AP Demonstrator** — to validate requirements and verify the abstract software design imposed by the individual software specifications.

## Rationale & Design Notes
The three Plugin variants reflect different deployment and safety contexts:
- **Reference to Class** and **Generated Plugin** are suitable for safety-critical production use because the full set of possible implementations is known at build time — enabling static analysis and safety certification.
- **Dynamic Library** is suitable for development/non-safety use cases where flexibility outweighs the safety certification cost. The explicit warning about safety complications reflects the AP's commitment to safety-conscious design choices.

The Offer/StopOffer pattern addresses a subtle but critical race condition in concurrent C++ programming: if a callback is enabled during construction (before the derived class is fully initialized), an incoming asynchronous call could invoke a pure virtual function or access uninitialized state. The pattern's two-step lifecycle (construct → register → Offer → use → StopOffer → destroy) eliminates this hazard at the cost of extra setup.

The `StopOffer()` blocking behavior is a key safety property: it guarantees that after `StopOffer()` returns, no callback is executing or will execute. This makes resource cleanup safe without needing additional synchronization in the application destructor.

The incremental deployment model with production-time restriction of dynamic behavior is a pragmatic bridge between agile development needs and automotive safety requirements. The Execution Manifest serves as the knob that tightens constraints from development-time flexibility to production-time determinism.

## Implementation Notes for C++
- `Offer()` should be `final noexcept` to prevent override and guarantee no-throw behavior for the control path.
- `StopOffer()` should be `final noexcept`; blocking until in-progress callbacks complete is mandatory.
- For Variant 1 (Skeleton): disable move constructor and move assignment operator, OR assert/violation if move is called while in offered state.
- For Variant 2 (std::function): the `Service` class should be `final` to prevent inheritance-based surprises.
- Plugin registration via Manifest is strongly recommended over programmatic registration for safety analysis tractability.
- For Dynamic Library plugins: the library must export a concrete class with known method names (no vtable-only ABI).

## Open Points / TBDs
Not specified in source.

## Cross-References
- **Source:** AUTOSAR_AP_EXP_SWArchitecture R25-11, §8.5.5.3.7–§8.7 (pp. 36–43)
- **Related specs:** AUTOSAR_AP_TPS_ManifestSpecification, AUTOSAR_AP_SWS_CommunicationManagement, AUTOSAR_AP_SWS_Diagnostics
- **Implements:**
- **ARXML:**