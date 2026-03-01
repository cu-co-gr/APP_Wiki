---
title: "Methodology — Overview"
cluster: "Methodology"
type: overview
articles:
  - tr-meth-introduction
  - tr-meth-use-cases-pp15-24
  - tr-meth-use-cases-pp25-34
  - tr-meth-use-cases-pp35-44
  - tr-meth-use-cases-pp45-54
  - tr-meth-use-cases-pp55-64
  - tr-meth-use-cases-pp65-74
  - tr-meth-use-cases-pp75-82
  - tr-meth-methodology-library-pp83-92
  - tr-meth-methodology-library-pp93-102
  - tr-meth-methodology-library-pp103-112
  - tr-meth-methodology-library-pp113-122
  - tr-meth-methodology-library-pp123-132
  - tr-meth-methodology-library-pp133-139
---

# Methodology Cluster

## Cluster Purpose

The Methodology cluster describes the **development process** for building AUTOSAR Adaptive Platform systems. It covers the end-to-end workflow from high-level architecture down to software packaging and deployment, using the SPEM-based methodology model.

Unlike the Platform Design cluster (which describes the platform's internal architecture), this cluster describes what *users of the platform* — system architects, application developers, integrators — must do to create and deploy an AP-based system.

**Source document:** AUTOSAR_AP_TR_Methodology (TR, R25-11, 139 pages)

---

## Methodology Workflow

```mermaid
graph TD
    HLA[High Level Architecture] --> SYS[System Design]
    SYS --> SID[Service Interface Design]
    SYS --> APP[Application Design]
    APP --> ASW[Adaptive SW Implementation]
    ASW --> DC[Diagnostic Design]
    DC --> MD[Machine Design]
    MD --> MM[Machine Manifest]
    MM --> SCD[Software Cluster Design]
    SCD --> SCI[Software Cluster Integration]
    SCI --> PKG[Software Packaging]
```

---

## Articles — Introduction

| Article | Title | Pages | Confidence |
|---------|-------|-------|-----------|
| [[tr-meth-introduction]] | Introduction to the AUTOSAR Adaptive Platform Methodology | 11-14 | high |

---

## Articles — Use Cases (§2)

These articles cover the SPEM use cases that define what each methodology step involves.

| Article | Title | Pages | Confidence |
|---------|-------|-------|-----------|
| [[tr-meth-use-cases-pp15-24]] | Use Cases — High Level Architecture | 15-24 | high |
| [[tr-meth-use-cases-pp25-34]] | Use Cases — System Design | 25-34 | high |
| [[tr-meth-use-cases-pp35-44]] | Use Cases — Service Interface Design and Application Design | 35-44 | high |
| [[tr-meth-use-cases-pp45-54]] | Use Cases — Adaptive Software Implementation and Diagnostic Design | 45-54 | high |
| [[tr-meth-use-cases-pp55-64]] | Use Cases — Machine Design, Machine Manifest, and Software Cluster Design (Part 1) | 55-64 | high |
| [[tr-meth-use-cases-pp65-74]] | Use Cases — Software Cluster Design (Part 2) and Software Cluster Integration (Part 1) | 65-74 | high |
| [[tr-meth-use-cases-pp75-82]] | Use Cases — Software Cluster Integration (Part 2) and Software Packaging | 75-82 | high |

---

## Articles — Methodology Library (§3)

The Methodology Library defines the reusable work products, tasks, and roles referenced by the use cases.

| Article | Title | Pages | Confidence |
|---------|-------|-------|-----------|
| [[tr-meth-methodology-library-pp83-92]] | Methodology Library — High Level Architecture and System Design | 83-92 | high |
| [[tr-meth-methodology-library-pp93-102]] | Methodology Library — Application Design and Adaptive SW Implementation | 93-102 | high |
| [[tr-meth-methodology-library-pp103-112]] | Methodology Library — Diagnostic Design, Machine Design, and Machine Manifest | 103-112 | high |
| [[tr-meth-methodology-library-pp113-122]] | Methodology Library — Service Interface Design and Software Cluster Design | 113-122 | high |
| [[tr-meth-methodology-library-pp123-132]] | Methodology Library — Software Cluster Integration | 123-132 | high |
| [[tr-meth-methodology-library-pp133-139]] | Methodology Library — Software Packaging, Class Tables, and Change History | 133-139 | high |

---

## Key Methodology Concepts

| Concept | Definition |
|---------|-----------|
| **Functional Cluster** | A logular group of related AP functionality (e.g., Execution Management, Communication Management) |
| **Machine** | The logical entity that runs the Adaptive Platform OS and one or more Adaptive Applications |
| **Manifest** | Machine-readable configuration data used to deploy and configure AP software |
| **Software Cluster** | A deployable unit containing executables, manifests, and resources for one or more applications |
| **Work Product** | An artifact produced or consumed by a methodology task (e.g., Machine Design Description) |
| **Task** | An atomic activity in the SPEM methodology model |
| **Use Case** | A sequence of tasks that achieves a methodology goal (e.g., "Design a Service Interface") |
| **SPEM** | Software & Systems Process Engineering Meta-Model — the UML profile used for the methodology model |

---

## Related Clusters

- [[platform-design/_overview]] — Architecture rationale and building block descriptions
- `foundation/` (planned) — Normative SWS specifications that the methodology references
