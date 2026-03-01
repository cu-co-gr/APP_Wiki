---
title: "Update and Configuration Management"
slug: "exp-pd-update-config-management"
doc_source: "AUTOSAR_AP_EXP_PlatformDesign"
doc_version: "R25-11"
doc_type: "EXP"
page_range: "62-71"
section_ids: ["13", "13.1", "13.2", "13.3", "13.4"]
cluster: "PlatformDesign"
tags: ["UCM", "V-UCM", "OTA", "SoftwareCluster", "SoftwarePackage", "VehiclePackage", "BackendPackage", "ara::com", "PackageManagement", "semver", "ARXML", "authentication", "delta-package", "A-B-partition", "rollback", "ProcessSwPackage"]
related: ["exp-pd-state-management", "exp-pd-execution-management", "exp-pd-persistency", "exp-pd-diagnostics"]
depends_on: ["exp-pd-state-management", "exp-pd-execution-management"]
implements: []
arxml_refs: ["SoftwareCluster", "SoftwarePackageManifest", "VehiclePackageManifest"]
uml_artifacts: [{"figure": "Figure 13.1", "description": "Vehicle Update Architecture", "extraction_method": "pending_vision"}, {"figure": "Figure 13.2", "description": "Overview Software Package", "extraction_method": "pending_vision"}, {"figure": "Figure 13.3", "description": "Overview Backend Package", "extraction_method": "pending_vision"}, {"figure": "Figure 13.4", "description": "Overview Vehicle Package", "extraction_method": "pending_vision"}, {"figure": "Figure 13.5", "description": "Packaging steps", "extraction_method": "pending_vision"}, {"figure": "Figure 13.6", "description": "Packages distribution to vehicle", "extraction_method": "pending_vision"}, {"figure": "Figure 13.7", "description": "Packages distribution to vehicle (2)", "extraction_method": "pending_vision"}, {"figure": "Figure 13.8", "description": "Overview of Processing and Activation of Software Package state machine", "extraction_method": "pending_vision"}]
status: "extracted"
extraction_date: "2026-02-28"
confidence: "high"
notes: "Covers §13.1–13.4. §13.5–13.9 covered in exp-pd-update-config-management-2 (chunk_0014)."
---

# Update and Configuration Management

## Purpose
Update and Configuration Management (UCM) is an Adaptive Platform Service responsible for updating, installing, removing, and tracking the software on an Adaptive Machine. UCM enables Over-The-Air (OTA) software updates — a declared key goal of AP. V-UCM (Vehicle UCM) extends this to coordinate updates across multiple UCMs within a vehicle. UCM plays a role analogous to package managers such as dpkg or YUM in Linux, with additional mechanisms to ensure safe and secure automotive software updates.

## Scope & Boundaries
Covers the UCM overview (§13.1), update protocol and data transfer (§13.2), the three package types — Software Package, Backend Package, Vehicle Package (§13.3), and the UCM processing/activation state machine (§13.4). V-UCM campaign coordination and adaptive application interactions are covered in [[exp-pd-update-config-management-2]]. Does not cover calibration data or variant coding (those use cases are explicitly out of scope).

## Key Concepts
| Term | Definition |
|------|------------|
| **UCM** | Update and Configuration Management — AP service managing software lifecycle on one machine |
| **V-UCM** | Vehicle UCM — AUTOSAR standard UCM Client coordinating updates across multiple machines/UCMs in a vehicle |
| **SoftwareCluster (SWCL)** | Atomically updateable unit of software; each has a version reported by UCM |
| **Software Package** | The input unit for UCM; contains executables/data for one SWCL plus a Software Package Manifest |
| **Backend Package** | Vendor-independent package format for OEM backend interoperability; contains Software Package + ARXML Manifest |
| **Vehicle Package** | Assembled by OEM backend; contains multiple Software Package Manifests plus a Vehicle Package Manifest with campaign orchestration |
| **Software Package Manifest** | Metadata file describing a Software Package: name, version, dependencies, sizes, authentication tag |
| **Vehicle Package Manifest** | V-UCM metadata: campaign orchestration, UCM identifiers, vehicle driver notification requirements |
| **delta package** | Software Package containing only the changes from a previous version (incremental update) |
| **semver** | Semantic versioning (https://semver.org) with mandatory build number — used for SWCL versioning |
| **ProcessSwPackage** | UCM service method used to install, update, or uninstall a Software Package |
| **A/B partition** | Update scenario where the inactive partition (B) is updated while the active partition (A) runs; rollback re-activates A |
| **TransferData / TransferExit / TransferStart** | UCM data transfer methods; enable streaming packages without full local buffering |

## Architecture
Figure 13.1 (pending vision extraction) shows the overall Vehicle Update Architecture. Key actors:
- **OTA Client** (AA) — communicates with the backend; transfers Vehicle Packages to V-UCM
- **V-UCM** (AP Service) — coordinates distribution of Software Packages to individual UCMs across the vehicle
- **UCM** (AP Service) — manages software on one machine
- **State Management** — UCM uses SM's `UpdateRequest` interface to open/close update sessions and coordinate FunctionGroup transitions
- **Execution Management** — starts/stops processes during activation
- **Persistency** — deploys/removes persistent data during install/update/remove
- **Diagnostic Application / DoIP** — alternative entry point for tester-initiated updates

Data transfer is done over **ara::com**, enabling streaming without mandatory full local buffering.

## Requirements
| Req ID | Requirement | Rationale |
|--------|-------------|-----------|
| — | UCM must manage software at SoftwareCluster granularity | Enables independent deployment and versioning of application groups |
| — | UCM must support transfer and processing as separate phases | Allows receiving data from multiple clients concurrently; reduces buffering needs |
| — | Only one client can process a SoftwarePackage at a time | Keeps implementation simpler and more robust; V-UCM coordinates multi-client scenarios |
| — | UCM must support rollback (A/B partition or in-place) | Allows recovery if activation fails or post-activation verification fails |
| — | Software Package format must include authentication tag | Ensures integrity and authenticity before any processing |
| — | Software Package Manifest must use semver with mandatory build number | Unambiguous versioning for debugging and dependency tracking |

## API / Interface
| Element | Kind | Description |
|---------|------|-------------|
| `PackageManagement` | Service interface | Primary UCM interface; exposed via ara::com |
| `TransferStart()` | Method | Initiates a data transfer session |
| `TransferData()` | Method | Streams a chunk of Software Package data into UCM |
| `TransferExit()` | Method | Finalises a data transfer session |
| `ProcessSwPackage()` | Method | Triggers UCM to install/update/remove based on received package metadata |
| `Activate()` | Method | Activates all processed packages; triggers the activation phase |
| `Finish()` | Method | Confirms successful activation; UCM cleans up and returns to PREPARING |
| `Rollback()` (implied) | Method | Reverts processed packages to the previous version |
| `RevertProcessedSwPackages()` | Method | Reverts during PREPARING phase |
| `RegisterSoftwarePackage(URI)` | Method | V-UCM optionally registers a package by URI; UCM downloads by vendor-specific means |

## Behavior & Constraints

### Software Package Structure (§13.3.1)
A Software Package contains:
- **Updatable Package**: actual executables, OS/firmware updates, configuration/calibration data
- **Software Package Manifest**: metadata

Software Package Manifest fields include:
- **Package name** (fully qualified short-name)
- **Version** (semver with mandatory build number — `StrongRevisionLabelString`)
- **deltaPackageApplicableVersion** (version of SWCL this delta applies to)
- **Minimum supported UCM version**
- **Dependencies between SoftwareClusters**
- **uncompressedSoftwareClusterSize** / **compressedSoftwareClusterSize**
- **Vendor / Packager** IDs and authentication tags
- **Type approval** (optional — e.g., RXSWIN from UN ECE WP.29)
- **Release notes**, **License**, **Estimated duration of operation**
- **DiagnosticAddress** (for tester-initiated UDS updates)
- **Action type**: update | install | remove
- **Activation action**: nothing | reboot (Machine) | restartApplication

The Software Package **format** itself is **vendor-specific** (not standardised). Only the Software Package Manifest (for backend packages) must be ARXML for interoperability.

### Backend Package (§13.3.2)
- Contains a vendor-specific Software Package plus an ARXML Software Package Manifest.
- ARXML format is mandatory for the Manifest to enable OEM backend interoperability across suppliers.

### Vehicle Package (§13.3.3)
- Assembled by the OEM backend; contains multiple Software Package Manifests and a Vehicle Package Manifest.
- Vehicle Package Manifest (ARXML) includes:
  - Repository URI / diagnostic address (for history, tracking, security)
  - Minimum supported V-UCM version
  - Campaign orchestration: UCM identifiers, Software Package associations (sequence of transfer, processing, activation)
  - Vehicle driver notification requirements
- Vehicle Package Manifest must be ARXML for interoperability (e.g., garage use with diagnostic tester).

### Packaging Workflow (§13.3.4)
1. Integrator uses packager tool (from AP stack vendor) to create vendor-specific Software Package.
2. Software Package is embedded into a Backend Package with ARXML Software Package Manifest.
3. Both Software Package and Manifest are signed (authentication tag) for integrity in transit.
4. OEM backend assembles Vehicle Package from multiple Backend Packages, adding campaign orchestration via Vehicle Package Manifest.

### UCM Processing and Activation State Machine (§13.4)
Three phases (Figure 13.8, pending vision extraction):
1. **Preparation phase** (`kPreparing`): Software Packages are transferred and processed. Multiple packages can be processed sequentially. Only one `ProcessSwPackage` call active at a time.
2. **Activation phase** (`kActivating` → `kVerifying` → `kActivated`): The critical phase. UCM opens an UpdateSession at SM, calls `PrepareUpdate` for each affected FunctionGroup, requests machine reset or FunctionGroup restart via SM, and verifies correct restart. On success: `kActivated`. On failure: `kRollingBack` → `kRolledBack`.
3. **Cleaning-up phase** (`kCleaningUp`): Left-overs removed; UCM returns to `kPreparing` for next update cycle.

**Rollback:** If `Rollback()` is called (or activation fails), UCM switches to `kRollingBack`, calls `PrepareRollback` for each affected FunctionGroup/SWCL, triggers restart/reboot via SM to reactivate the old version (e.g., A partition in A/B scenario), then switches to `kRolledBack`.

**Processing while transferring:** UCM can optionally decompress and process received blocks as they arrive (e.g., placing files directly to target location) to avoid storing the full Software Package locally.

**Dependency check:** Before activation, UCM performs a dependency check to ensure the system with all processed packages is consistent. If dependencies are not fulfilled, UCM rejects activation and returns to `kPreparing`.

## Rationale & Design Notes
The separation of **transfer phase** from **processing phase** is essential for OTA update robustness: it allows data to be streamed from multiple clients concurrently without requiring a single full-package buffer. In bandwidth-constrained scenarios (e.g., cellular OTA), this is critical.

The A/B partition pattern is the industry-standard approach for robust OTA updates: the active system continues running on partition A while partition B is updated. If activation of B fails, A is simply reactivated. UCM's state machine is designed to support both A/B and in-place scenarios.

The ARXML mandate for Software Package Manifests and Vehicle Package Manifests (but not Software Packages themselves) is a deliberate interoperability trade-off: the internal package format can be vendor-optimised, while the metadata that flows between OEM backends, suppliers, and diagnostic tools uses a standardised, tool-neutral format.

## Implementation Notes for C++
Not specified in source.

## Open Points / TBDs
Not specified in source.

## Cross-References
- **Source:** AUTOSAR_AP_EXP_PlatformDesign R25-11, §13.1–13.4
- **Related specs:**
  - AUTOSAR_AP_SWS_UCM — normative UCM specification
  - AUTOSAR_AP_TPS_ManifestSpecification [5] — SoftwareCluster model, Software Package Manifest
  - AUTOSAR_AP_SWS_StateManagement [9] — UpdateRequest interface
  - https://semver.org — semantic versioning specification
- **Implements:** N/A
- **ARXML:** SoftwareCluster, SoftwarePackageManifest, VehiclePackageManifest
