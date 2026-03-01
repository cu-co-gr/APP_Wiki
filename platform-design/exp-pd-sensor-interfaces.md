---
title: "Sensor Interfaces"
slug: "exp-pd-sensor-interfaces"
doc_source: "AUTOSAR_AP_EXP_PlatformDesign"
doc_version: "R25-11"
doc_type: "EXP"
page_range: "103-104"
section_ids: ["24", "24.1", "24.2"]
cluster: "PlatformDesign"
tags: ["Sensor-Interfaces", "ISO-23150", "ara::com", "ADAS", "Camera", "Lidar", "Radar", "Ultrasonic", "sensor-fusion", "service-capability-vector", "service-versioning", "Vehicle-Services", "automated-driving"]
related: ["exp-pd-communication-management", "exp-pd-automotive-api-gateway", "exp-pd-architecture-overview"]
depends_on: ["exp-pd-communication-management"]
implements: []
arxml_refs: ["ServiceInterface"]
uml_artifacts: [{"figure": "Figure 24.1", "description": "Sensor Interfaces Architecture", "extraction_method": "pending_vision"}]
status: "extracted"
extraction_date: "2026-02-28"
confidence: "high"
notes: "Chapter 23 is not in the chunk list. chunk_0023 maps to §24."
---

# Sensor Interfaces

## Purpose
Sensor Interfaces provides standardised common interfaces for AUTOSAR Adaptive Applications that are compliant with ISO 23150 (Data communication between sensors and data fusion units for automated driving functions). By standardising the sensor data service interfaces exposed via `ara::com`, Sensor Interfaces enables interoperability between different sensor suppliers and platform vendors, improving efficiency in the development and validation of automated driving functions.

## Scope & Boundaries
Covers the Sensor Interfaces overview (§24.1) and configuration mechanisms (§24.2). Interfaces are designed per ISO 23150:2021 (to be updated with ISO 23150 evolution). Covers Camera, Lidar, Radar, and Ultrasonic sensor types plus supportive interfaces. Sensor Interfaces are non-platform services exposed to client applications via `ara::com` middleware. Does not cover the internal sensor implementation or hardware driver — those are sensor-supplier specific.

## Key Concepts
| Term | Definition |
|------|------------|
| **Sensor Interfaces** | AP Vehicle Service FC providing standardised ISO 23150-compliant service interfaces for ADAS sensors |
| **ISO 23150** | Data communication standard between sensors and data fusion units for automated driving |
| **Non-platform service** | A service that is not part of the AP platform itself but is standardised by AUTOSAR and exposed via ara::com |
| **Service capability vector** | A vector indicating which optional elements are provided by a service provider; fixed at design time |
| **Service versioning** | Mechanism covering different sensor configurations (optional elements, data representation); backward-compatible within the same profile |
| **Object-level interface** | ISO 23150 interface applicable across sensor types; provides perceived objects (moving, road, static) |
| **Sensor-specific interface** | Interface providing raw detection data specific to a sensor type (camera detections, lidar detections, etc.) |
| **Supportive interface** | Interface applicable across sensor types for health and performance reporting |
| **Profile** | A service configuration grouping (optionals, data representation); services with different versioning but the same profile are backward-compatible |

## Architecture
Figure 24.1 (pending vision extraction) shows the Sensor Interfaces architecture. Sensor Interfaces are classified in the **Vehicle Services** group of Functional Clusters (alongside Automotive API Gateway). Sensor data is produced by a non-platform service (the sensor supplier's service), exposed to client Adaptive Applications via the `ara::com` middleware.

The interfaces are mapped to `ara::com` events — each ISO 23150 interface becomes an `ara::com` event on the service interface.

## Requirements
| Req ID | Requirement | Rationale |
|--------|-------------|-----------|
| — | Sensor Interfaces must be compliant with ISO 23150 | ISO 23150 is the industry standard for sensor data communication in automated driving; compliance enables interoperability |
| — | Sensor Interfaces must enable interoperability between different players | Standardised interfaces allow OEMs to swap sensor suppliers without rewriting fusion algorithms |
| — | Optional elements in ISO interfaces must be fixed at design time | Runtime changes to optional presence would require dynamic schema negotiation; static fixing simplifies validation |
| — | Service capability vector must indicate which optional elements a provider supports | Consumers must know which optional elements are available before subscribing |
| — | Service versioning must be backward-compatible within the same profile | Consumers may ignore optional elements they do not need; forward evolution of services must not break existing consumers |

## API / Interface
| Element | Kind | Description |
|---------|------|-------------|
| Object-level interfaces | `ara::com` events | Applicable to Camera, Lidar, Radar, Ultrasonic: potentially moving object service, road object service, static object service |
| Camera-specific interfaces | `ara::com` events | Camera features service, camera detections service |
| Lidar-specific interfaces | `ara::com` events | Lidar detections service |
| Radar-specific interfaces | `ara::com` events | Radar detections service |
| Ultrasonic-specific interfaces | `ara::com` events | Ultrasonic features service, ultrasonic detection service |
| Supportive interfaces | `ara::com` events | Applicable to all sensor types: sensor performance service, sensor health information service |
| Service capability vector | Field in service interface | Indicates which optional elements the provider supports; checked by consumers at initialisation |

## Behavior & Constraints

### Supported Sensor Interface Types (§24.1)

**Object-level interfaces** (applicable to Camera, Lidar, Radar, Ultrasonic):
- Potentially moving object service
- Road object service
- Static object service

**Camera-specific interfaces:**
- Camera features service
- Camera detections service

**Lidar-specific interfaces:**
- Lidar detections service

**Radar-specific interfaces:**
- Radar detections service

**Ultrasonic-specific interfaces:**
- Ultrasonic features service
- Ultrasonic detection service

**Supportive interfaces** (applicable to all sensor types):
- Sensor performance service
- Sensor health information service

Interfaces are currently designed per **ISO 23150:2021** and will be updated as ISO 23150 evolves.

### Configuration Mechanisms (§24.2)
Two configuration mechanisms address the handling of optional elements:

**1. Service Capability Vector:**
- Indicates which optional ISO 23150 interface elements are provided by the service provider
- Optional elements indicated by the capability vector are **always sent** during the service's runtime (no dynamic changes)
- The **service consumer must check the capability vector at initialisation** time and only subscribe if the vector includes all optional elements the consumer requires

**2. Service Versioning:**
- Covers different configurations: which optional elements are present, additional data representations, etc.
- Services with different versioning but the **same profile** must be **backward-compatible** (per requirement)
- Service consumers **may ignore** optional elements they do not require
- The same service with a higher version (within the same profile) must not break lower-version consumers

### Design-Time Fixity
The presence or absence of optional elements in a sensor service is **known and fixed at design time** by both service providers and service users. The presence of optional elements **must not change during runtime**. This constraint simplifies validation, certification, and worst-case timing analysis for ADAS systems.

### Use Cases Enabled
Sensor Interfaces support the following application use cases:
- Sensor Supplier Interface — supplier-agnostic sensor data delivery
- Standardised Sensor API — uniform data access for different sensor types
- Sensor Fusion Algorithm — algorithm receives standardised input regardless of sensor brand
- Sensor Fusion Integration — integrating multiple sensor types in a fusion pipeline
- Sensor Implementation Testing — testing a sensor implementation against standard interfaces
- Sensor Simulation — simulation tools can provide standardised sensor data to fusion algorithms
- Sensor Data Record and Replay — recording and replaying standardised sensor streams for test and development

## Rationale & Design Notes
The choice to base Sensor Interfaces on ISO 23150 rather than a proprietary AUTOSAR-specific format reflects the AP's strategy of leveraging existing standards (§3.3.4). ISO 23150 is developed specifically for automated driving sensor data communication and is maintained in alignment with automotive industry needs; AUTOSAR benefits from this domain expertise without reinventing a sensor data model.

The two-level configuration mechanism (capability vector + service versioning) solves a fundamental challenge in sensor standardisation: sensors from different manufacturers and generations have different feature sets. Rather than forcing all optional features to be either always present or always absent, the capability vector allows the consumer to discover at initialisation what the provider supports. Service versioning allows the profile to evolve over ISO 23150 revisions without breaking existing consumers.

Mapping ISO 23150 interfaces directly to `ara::com` events (rather than methods or fields) reflects the streaming, periodic nature of sensor data: sensors continuously produce measurements at a defined rate, which is the canonical use case for `ara::com` events.

## Implementation Notes for C++
Not specified in source.

## Open Points / TBDs
- Interfaces will be updated continuously with the evolution of ISO 23150.

## Cross-References
- **Source:** AUTOSAR_AP_EXP_PlatformDesign R25-11, §24
- **Related specs:**
  - ISO 23150:2021 — Data communication between sensors and data fusion unit for automated driving functions
  - AUTOSAR_AP_SWS_CommunicationManagement [15] — ara::com used for sensor service interfaces
  - AUTOSAR_AP_SWS_SensorInterfaces — normative Sensor Interfaces specification
- **Implements:** N/A
- **ARXML:** ServiceInterface (VSS-like ARXML models per ISO 23150 signal)
