---
title: "Core Types"
slug: "exp-pd-core-types"
doc_source: "AUTOSAR_AP_EXP_PlatformDesign"
doc_version: "R25-11"
doc_type: "EXP"
page_range: "91-94"
section_ids: ["18", "18.1", "18.2", "18.3", "18.4"]
cluster: "PlatformDesign"
tags: ["Core-Types", "ara::core", "ara::core::ErrorCode", "ara::core::Result", "ara::core::Future", "ara::core::Promise", "ara::core::Initialize", "ara::core::Deinitialize", "error-handling", "exception-less", "ASIL", "ErrorDomain", "std::future", "std::error_code", "StringView", "Span", "Optional", "Variant", "Vector", "Map", "String"]
related: ["exp-pd-communication-management", "exp-pd-safety"]
depends_on: []
implements: []
arxml_refs: []
uml_artifacts: []
status: "extracted"
extraction_date: "2026-02-28"
confidence: "high"
notes: ""
---

# Core Types

## Purpose
Core Types defines common classes and functionality used by multiple Functional Clusters as part of their public interfaces. Its primary motivation is to provide common complex data types (error handling, advanced containers, asynchronous primitives) that are frequently needed in the ARA interface definition. Crucially, Core Types introduces an **exception-less error handling scheme** — essential for ASIL-certified C++ applications that cannot use C++ exceptions due to toolchain restrictions.

## Scope & Boundaries
Covers error handling types (§18.1: `ErrorCode`, `Result`, `Future`/`Promise`), advanced data types (§18.2: `Vector`, `Map`, `String`, `StringView`, `Span`, `Optional`, `Variant`), primitive data types (§18.3 — reference only), and global initialization/shutdown functions (§18.4: `ara::core::Initialize` / `Deinitialize`). Does not cover service-specific types — those are defined in each FC's own namespace.

## Key Concepts
| Term | Definition |
|------|------------|
| **Core Types** | Foundational C++ types and functions shared across all ARA Functional Cluster public interfaces |
| **`ara::core::ErrorCode`** | Represents a specific error condition; contains an enumeration value (type-erased to integral) + error domain reference + optional user message + vendor-defined supplementary value |
| **`ara::core::ErrorDomain`** | Context for a set of error codes; each FC defines one or more error domains |
| **`ara::core::Result<T>`** | A wrapper type that contains either a value of type T or an `ara::core::ErrorCode`; analogous to `std::expected` |
| **`ara::core::Future<T>`** | Asynchronous return type for async function calls; extends `std::future<T>` with `ara::core::Result` interoperability |
| **`ara::core::Promise<T>`** | Used by the server/provider side to set the result of an asynchronous call |
| **`ara::core::Initialize()`** | Initialises the AUTOSAR Runtime for Adaptive Applications; must be called inside `main()` after static init |
| **`ara::core::Deinitialize()`** | Destroys runtime resources; must be called inside `main()` before static destruction |
| **ErrorDomain "Core"** | Error domain defined by Core Types FC for core error conditions |
| **ErrorDomain "Future"** | Error domain defined by Core Types FC for Future-related error conditions |
| **`ValueOrThrow()`** | `Result` method that throws the error as a C++ exception if the Result contains an error; for non-ASIL contexts |
| **`GetResult()`** | `Future` method that returns a `Result<T>` (exception-less path) |

## Architecture
Core Types is an **Adaptive Platform Foundation** component (typically library-based) providing base types to all other FCs and to AAs. Every FC that defines public API methods returning values or errors must use `ara::core::Result` (for synchronous APIs) and `ara::core::Future` (for asynchronous APIs) as their return types. This ensures consistent, portable error handling across the entire ARA surface.

The global init/deinit functions (`Initialize` / `Deinitialize`) bootstrap and tear down the entire AUTOSAR Runtime, making them the entry and exit points for any Adaptive Application's interaction with ARA.

## Requirements
| Req ID | Requirement | Rationale |
|--------|-------------|-----------|
| — | Core Types must provide error handling without C++ exceptions | ASIL-certified C++ compilers often do not support exceptions; safety-critical apps cannot use them |
| — | `ara::core::Result` error type must be fixed to `ara::core::ErrorCode` | Prevents heterogeneous error types from leaking across FC boundaries |
| — | Advanced data types (Vector, Map, String, etc.) must define their own memory allocation behaviour | `std::` types have memory allocation behaviour unsuitable for automotive (e.g., may throw) |
| — | `ara::core::Initialize()` must be called before any ARA API is used | ARA data structures and threads must be initialised before use |
| — | `ara::core::Deinitialize()` must be called before static destruction begins | Prevents use-after-free of ARA resources |

## API / Interface
| Element | Kind | Description |
|---------|------|-------------|
| `ara::core::ErrorCode` | C++ class | Error value: enumeration (type-erased) + ErrorDomain reference + optional user message + vendor supplementary value |
| `ara::core::Result<T, E=ErrorCode>` | C++ class template | Value-or-error wrapper; `HasValue()`, `Value()`, `Error()`, `ValueOrThrow()` |
| `ara::core::Future<T>` | C++ class template | Async result; `get()` (throws), `GetResult()` (returns Result, exception-less) — both block until available |
| `ara::core::Promise<T>` | C++ class template | Provider-side companion to Future; used to set the value or error |
| `ara::core::Vector<T>` | C++ alias | `std::vector`-like with automotive memory allocation behaviour |
| `ara::core::Map<K,V>` | C++ alias | `std::map`-like with automotive memory allocation behaviour |
| `ara::core::String` | C++ alias | `std::string`-like with automotive memory allocation behaviour |
| `ara::core::StringView` | C++ alias | Non-owning string view (from C++17 or newer standard) |
| `ara::core::Span<T>` | C++ alias | Non-owning contiguous sequence view (from C++20 or GSL) |
| `ara::core::Optional<T>` | C++ alias | Optional value (from C++17) |
| `ara::core::Variant<Ts...>` | C++ alias | Type-safe union (from C++17) |
| `ara::core::Initialize()` | Free function | Initialises ARA runtime; must be called in `main()` after static init completes |
| `ara::core::Deinitialize()` | Free function | Destroys ARA runtime; must be called in `main()` before static destruction starts |

## Behavior & Constraints

### ErrorCode (§18.1.2)
- Always contains: an **enumeration value** (type-erased to an integral type) + a **reference to an error domain**
- The enumeration value describes the specific error type
- The error domain reference defines the context in which that error is applicable
- Optional additional members: **user-defined message string**, **vendor-defined supplementary value**
- Each FC defines its own error domains. Core Types itself defines: **"Core"** and **"Future"** error domains

### Result<T> (§18.1.3)
- A `Result` contains either a **value** (type T) or an **error** (`ErrorCode`)
- The error type is defaulted to `ErrorCode` and is the only allowed error type (enforced at compile time)
- Typical declaration: `ara::core::Result<int>` — contains int or ErrorCode
- `HasValue()` — queries whether the Result holds a value
- `Value()` — returns the value; **caller must ensure `HasValue()` is true** (otherwise: undefined behaviour)
- `Error()` — returns the error; **caller must ensure `HasValue()` is false**
- `ValueOrThrow()` — returns value if present; throws the corresponding exception type if error present (only for non-ASIL contexts)
- None of `HasValue()`, `Value()`, `Error()` throw exceptions — safe for ASIL environments

### Future<T> and Promise<T> (§18.1.4)
- Closely modelled on `std::future<T>` but extended for `ara::core::Result` interoperability
- Two extraction methods:
  1. `get()` — returns the value or throws an exception if the Future contains an error (not for ASIL)
  2. `GetResult()` — returns a `ara::core::Result<T>` containing value or error (exception-less; for ASIL)
- Both `get()` and `GetResult()` **block** until the value or error is made available by the asynchronous function
- Used as the return type for **asynchronous service method calls** in `ara::com` proxies

### Advanced Data Types (§18.2)
- Types already in C++11 standard (e.g., `std::vector`) are re-defined in `ara::core` because `std::` memory allocation behaviour is often unsuitable for automotive purposes (e.g., may throw `std::bad_alloc`).
- The `ara::core` versions define their own memory allocation behaviour appropriate for embedded automotive use.
- Types from C++17/C++20 or proposed for future standards (`StringView`, `Span`, `Optional`, `Variant`) are included in `ara::core` because they are needed for Manifest support or are deemed very useful in the ARA API.

### Global Initialization and Shutdown (§18.4)
- `ara::core::Initialize()`: **Must be called inside `main()`**, in a place where static memory initialisation has already completed. No ARA interaction is possible before this call (with very few exceptions for the init/deinit functions themselves).
- After `Initialize()`: some FCs may require additional configuration before their APIs can be used (e.g., setting an Application ID for Logging, starting `FindService` in `ara::com`). Such calls must be made **after** `Initialize()`.
- `ara::core::Deinitialize()`: **Must be called inside `main()`**, before static destruction begins. After this call, no ARA interaction is possible (with very few exceptions).
- Calls to ARA APIs after `Deinitialize()` but before static destruction: **implementation-defined behaviour**.
- Calls to ARA APIs after static destruction: **undefined behaviour**.

## Rationale & Design Notes
The exception-less error handling scheme (`Result` + `ErrorCode`) is driven by a concrete safety engineering constraint: ASIL-certified C++ compilers (used to compile safety-critical software) typically do not support C++ exceptions because the toolchain cannot guarantee WCET (Worst Case Execution Time) bounds when exceptions are active, and exception tables add binary size overhead that is difficult to certify. By defining `Result` and `Future::GetResult()` as the exception-less paths, AP ensures ASIL applications have a first-class, idiomatic C++ error handling mechanism.

The design of `ErrorCode` is similar to `std::error_code` but differs in important ways: the error domain is an object reference (not just a category pointer), and the supplementary vendor value allows platform-specific diagnostic information to be attached without polluting the standardised error namespace.

Re-defining container types (`Vector`, `Map`, `String`) in `ara::core` rather than using `std::` directly is a well-established pattern in safety-critical C++ (similar to AUTOSAR CP's `ara::core` and to ETL — Embedded Template Library). It ensures that AP code does not silently inherit memory allocation behaviour that could throw exceptions or allocate from the wrong heap in a safety context.

## Implementation Notes for C++
- Always check `HasValue()` before calling `Value()` on a `Result`; calling `Value()` on an error Result is undefined behaviour.
- For ASIL code: use `GetResult()` on `Future`, not `get()`. Use `Value()` / `Error()` on `Result`, not `ValueOrThrow()`.
- `Initialize()` must be the **first ARA call** in `main()` (after static initialisation). `Deinitialize()` must be the **last ARA call** in `main()` (before returning or calling `std::exit()`).
- FC-specific post-init steps (e.g., Log app ID, FindService) must be done **after** `Initialize()`.

## Open Points / TBDs
- Primitive data types document [7] (AUTOSAR_AP_SWS_PlatformTypes) may be merged with Core Types in a future release.

## Cross-References
- **Source:** AUTOSAR_AP_EXP_PlatformDesign R25-11, §18
- **Related specs:**
  - AUTOSAR_AP_SWS_PlatformTypes [7] — primitive types (may be merged into Core Types)
  - AUTOSAR_AP_SWS_CoreTypes — normative Core Types specification (SWS_CORE_*)
  - AUTOSAR_AP_SWS_CommunicationManagement [15] — uses ara::core::Future for async method calls
- **Implements:** N/A
- **ARXML:** N/A
