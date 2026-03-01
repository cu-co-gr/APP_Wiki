---
title: "Identity and Access Management"
slug: "exp-pd-identity-access-management"
doc_source: "AUTOSAR_AP_EXP_PlatformDesign"
doc_version: "R25-11"
doc_type: "EXP"
page_range: "78-79"
section_ids: ["14"]
cluster: "PlatformDesign"
tags: ["IAM", "Identity-and-Access-Management", "PDP", "PEP", "Policy-Decision-Point", "Policy-Enforcement-Point", "privilege-separation", "access-control", "security", "ara::iam"]
related: ["exp-pd-architecture-overview", "exp-pd-state-management", "exp-pd-cryptography", "exp-pd-update-config-management-2"]
depends_on: []
implements: []
arxml_refs: []
uml_artifacts: [{"figure": "Figure 14.1", "description": "AUTOSAR IAM architecture diagram", "extraction_method": "pending_vision"}, {"figure": "Figure 14.2", "description": "IAM sequence diagram", "extraction_method": "pending_vision"}]
status: "extracted"
extraction_date: "2026-02-28"
confidence: "high"
notes: "Source is concise (2 pages); detailed IAM specification is in AUTOSAR_AP_EXP_IdentityAndAccessManagement [10]."
---

# Identity and Access Management

## Purpose
Identity and Access Management (IAM) provides a framework for access control for requests from Adaptive Applications to Service Interfaces, Functional Clusters of the Adaptive Platform Foundation, and modelled resources. IAM introduces privilege separation and protection against privilege escalation attacks, enabling integrators to verify and restrict access rights of Adaptive Applications at deployment time.

## Scope & Boundaries
Covers the IAM concept overview, the PDP/PEP model, and the high-level security purpose of IAM within AP (§14). Detailed IAM design is in AUTOSAR_AP_EXP_IdentityAndAccessManagement [10]. IAM is not limited to application-to-platform interactions; it also secures inter-FC access (e.g., access to State Management).

## Key Concepts
| Term | Definition |
|------|------------|
| **IAM** | Identity and Access Management — AP access control framework |
| **PDP** | Policy Decision Point — the logical entity that makes access control decisions; determines if an application is allowed to perform a requested action |
| **PEP** | Policy Enforcement Point — the logical entity that enforces access control decisions; communicates with PDP and grants or denies access to the resource |
| **Privilege separation** | Ensuring that each application runs with only the permissions it needs, limiting the impact of a compromise |
| **Privilege escalation** | An attack where a process gains more permissions than it is entitled to; IAM provides protection against this |
| **Subject** | The entity requesting access (typically an Adaptive Application or FC) |
| **Resource** | The entity being accessed (Service Interface, FC, modelled resource) |
| **Access Control Decision** | The outcome of PDP evaluation: allow or deny |

## Architecture
Figure 14.1 (pending vision extraction) shows the IAM architecture. IAM is implemented by two logical entities:

- **PDP (Policy Decision Point)**: Contains the access control decision logic. Evaluates whether a subject (application) is allowed to perform a specific action on a resource, based on configured policies.
- **PEP (Policy Enforcement Point)**: Enforces the PDP's decision. Located at the resource boundary; communicates with the PDP to receive the decision and acts on it (allows or blocks the request).

Figure 14.2 (pending vision extraction) shows the IAM interaction sequence: a subject requests access → PEP intercepts → PEP queries PDP → PDP evaluates policy → PDP returns decision → PEP enforces decision.

IAM is used across AP to secure critical FCs:
- [[exp-pd-state-management|State Management]] — access from other FCs and Applications must be secured by IAM
- [[exp-pd-update-config-management|UCM/V-UCM]] — client authentication delegated to IAM
- [[exp-pd-cryptography|Cryptography]] — key access constraints are reported by IAM

## Requirements
| Req ID | Requirement | Rationale |
|--------|-------------|-----------|
| — | IAM must provide privilege separation for Adaptive Applications | Limits blast radius of a compromised application; minimises trust requirements |
| — | IAM must protect against privilege escalation | Prevents a compromised application from gaining access to resources it is not entitled to |
| — | IAM must enable integrators to verify access rights at deployment time | Pre-deployment validation reduces runtime security surprises |
| — | IAM must provide access control for Service Interfaces, AP Foundation FCs, and modelled resources | Comprehensive coverage of the AP API surface |

## API / Interface
| Element | Kind | Description |
|---------|------|-------------|
| PDP | Logical entity | Evaluates access control policies; receives subject/resource/action from PEP |
| PEP | Logical entity | Located at resource boundary; enforces PDP decisions |
| IAM configuration | ARXML model / Manifest | Defines which subjects are allowed which actions on which resources; specified at deployment time |

## Behavior & Constraints
- The PDP and PEP work together as a pair per resource. The PEP intercepts incoming requests and forwards the access control query to the associated PDP.
- IAM policies are configured at **deployment time** by the integrator (not dynamically at runtime), which enables pre-deployment verification.
- IAM is a **framework**: it defines the PDP/PEP model but does not specify the internal policy language or the physical implementation (e.g., whether PDP is a separate process or a library).
- The trust relationship established by IAM is described as a "robust and well-defined trust relationship" between the AP and its applications.

## Rationale & Design Notes
IAM addresses a fundamental challenge in any multi-application platform: how to enforce least-privilege without requiring each FC to implement its own custom access control. By centralising policy decisions in a PDP and enforcing them at resource boundaries (PEP), IAM provides consistent, auditable access control across the entire AP surface.

The PDP/PEP model is drawn from established security standards (XACML, ABAC frameworks). Adapting it to the automotive context means:
- Policies must be expressible in AUTOSAR's model-driven workflow (ARXML)
- Enforcement must be efficient enough for real-time automotive software
- The model must support the static deployment-time configuration style that AP uses for safety qualification

Privilege escalation protection is particularly important for AP because AAs run in a shared OS environment (unlike CP's static configuration). An AA that is compromised could attempt to request services or call FC APIs that it was never intended to use. IAM's PEP at each resource boundary prevents this.

## Implementation Notes for C++
Not specified in source.

## Open Points / TBDs
Not specified in source.

## Cross-References
- **Source:** AUTOSAR_AP_EXP_PlatformDesign R25-11, §14
- **Related specs:**
  - AUTOSAR_AP_EXP_IdentityAndAccessManagement [10] — detailed IAM design
- **Implements:** N/A
- **ARXML:** N/A
