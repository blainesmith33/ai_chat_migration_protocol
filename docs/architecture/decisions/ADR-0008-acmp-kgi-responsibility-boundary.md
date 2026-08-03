# ADR-0008: ACMP–KGI Responsibility Boundary

- Status: Accepted
- Date: 2026-08-01

## Context

The AI Chat Migration Protocol (ACMP) and Knowledge Governance Infrastructure
(KGI) address related parts of a broader knowledge lifecycle. Their shared use
of concepts such as preservation, verification, knowledge representation,
lineage, approval, routing, and lifecycle state creates a risk that similar
terms will be mistaken for identical responsibilities.

ACMP exists to preserve approved knowledge-bearing sources, derive portable and
inspectable knowledge representations, record migration-scoped verification and
human decisions, and produce requested consumer packages with sufficient
lineage and disclosed limitations.

KGI exists to govern knowledge that it accepts into its own environment,
including organizational authority, authorized downstream use, continuity,
routing, review, retrieval suitability, archival governance, and the lifecycle
of KGI-maintained representations.

A targeted responsibility audit found no authoritative ACMP requirement that
must be transferred to KGI. It also found no complete ACMP subsystem that
belongs in KGI. Similar responsibilities are independently necessary in both
systems when they apply to different objects, decisions, authorities, or
lifecycle scopes.

The audit nevertheless identified terminology that could blur the boundary.
In ACMP, terms including approval, eligibility, routing, supersession, and
Knowledge Object must be understood within ACMP's migration and consumer-handoff
scope. They must not imply organizational reliance, retrieval authorization, or
control over another system's retained representation.

The ACMP–KGI responsibility audit informed this decision but is not itself an
authoritative ACMP specification.

## Decision

### Separate and independently usable systems

ACMP and KGI remain separate projects with separate repositories, internal
objects, schemas, authorities, and lifecycle responsibilities.

ACMP must be usable without KGI. KGI must be able to accept approved inputs that
did not originate in ACMP.

Neither system supersedes the other. Similar capabilities do not by themselves
transfer ownership or establish shared authority.

### ACMP responsibility

ACMP owns responsibilities within the migration and consumer-handoff lifecycle,
including:

- custody and preservation of ACMP Source Artifacts while retained;
- ingestion and extraction of approved knowledge-bearing sources;
- creation and lifecycle management of ACMP Knowledge Candidates and portable,
  evidence-linked Knowledge Objects;
- verification of source fidelity, completeness, conflicts, uncertainty,
  limitations, and eligibility for an authorized ACMP output;
- recording human decisions made within ACMP's authority and scope;
- ACMP provenance, lineage, identifiers, citations, references, and historical
  relationships;
- creation of independently requested Consumer Packages;
- disclosure of verification state, conflicts, uncertainty, and limitations in
  ACMP outputs;
- reproducibility and handoff evidence for ACMP processing and packaging; and
- ACMP lifecycle records, including correction, versioning, supersession,
  retention, authorized deletion, and audit history for ACMP-managed objects.

An ACMP approval authorizes only the ACMP action and subject identified by its
recorded scope. ACMP verification or package eligibility does not authorize
organizational reliance, retrieval use, or acceptance into a downstream
governance system.

### KGI responsibility

KGI owns responsibilities that begin when KGI evaluates or accepts information
into its governed environment, including:

- governance acceptance of a KGI-maintained representation;
- organizational authority and authorized downstream use;
- suitability for organizational retrieval or reliance;
- governance-specific review, enrichment, and routing;
- continuity management;
- re-review, revocation, supersession, archival, retention, and deletion of
  KGI-managed representations; and
- KGI provenance, identifiers, governance history, and lifecycle records.

KGI decisions do not retroactively alter ACMP verification, source custody,
objects, or records. ACMP decisions do not determine KGI governance acceptance
or downstream authorization.

### Knowledge representations remain distinct

An ACMP Knowledge Object is a portable, evidence-linked representation produced
and managed within ACMP's lifecycle. It is not a permanent organizational truth
claim and does not become a KGI-governed representation merely because it is
packaged for or delivered to KGI.

If KGI accepts ACMP-produced information, KGI owns its separately identified
governed representation and its subsequent governance lifecycle. The ACMP
Knowledge Object and KGI representation remain distinct and may be linked by
future, separately approved cross-system lineage information.

Neither representation silently becomes the canonical object of the other
system.

### Optional downstream relationship

KGI may be supported as an optional downstream consumer of an ACMP Consumer
Package. This decision does not make KGI an ACMP dependency and does not require
ACMP outputs to pass through KGI.

Any KGI-specific adapter, package profile, interface, identity mapping,
acknowledgment mechanism, lifecycle feedback mechanism, or compatibility
contract requires a separate approved decision and specification.

Routing, transmission, or receipt alone does not transfer ownership, custody,
authority, or responsibility. Any such change must be explicit, authorized,
recorded, and limited to the identified objects and scope.

### Terminology boundary

Authoritative ACMP documentation must use or qualify overlapping terminology so
that:

- ACMP verification is not presented as KGI governance acceptance;
- ACMP approval is limited to a recorded migration-scoped decision;
- ACMP eligibility refers to inclusion in or production of an authorized ACMP
  output;
- ACMP routing refers to coordination or delivery within the ACMP lifecycle and
  does not imply organizational governance routing;
- ACMP supersession applies to ACMP-managed objects and records and does not
  govern a downstream system's representation;
- an ACMP Knowledge Object is not presented as permanently authoritative,
  approved for organizational reliance, or approved for retrieval; and
- post-handoff governance remains outside ACMP responsibility.

## Consequences

### Positive consequences

- ACMP remains reusable as a migration and packaging system for multiple
  consumers.
- KGI remains independently usable as a knowledge-governance system for inputs
  from multiple origins.
- Migration verification and downstream governance acceptance retain distinct
  authority, evidence, and decision records.
- Each system can evolve its internal schema and lifecycle without silently
  changing the other system.
- Similar preservation, verification, and lifecycle capabilities can remain in
  both systems when their subjects and purposes differ.
- A future integration can preserve traceable lineage without collapsing system
  identities or ownership.

### Costs and constraints

- Overlapping terms require explicit scope in both documentation and records.
- A future ACMP–KGI integration will require a separately versioned contract and
  explicit identity and lineage mappings.
- Information transferred between the systems may need separate verification,
  approval, retention, and deletion decisions in each system.
- Neither system may treat the other system's status, approval, identifier, or
  object as equivalent without an explicitly approved mapping.

## Non-decisions

This decision does not:

- define an ACMP–KGI interface or require one to be created;
- define serialized formats, schemas, fields, identifiers, status mappings, or
  compatibility rules;
- approve a KGI-specific Consumer Package or adapter;
- make KGI a required destination for ACMP output;
- grant either system authority over the other's objects or records;
- establish automatic acceptance, synchronization, routing, lifecycle updates,
  or deletion propagation;
- adopt KGI schemas, validators, extraction categories, artifact definitions, or
  implementation behavior into ACMP;
- transfer any complete ACMP subsystem or currently assigned ACMP responsibility
  to KGI;
- reopen ACMP decisions D1 through D12; or
- authorize implementation.

## Affected specifications

This decision requires narrow consistency review and, where necessary,
clarification in:

- System Architecture;
- Technical Architecture;
- Protocol;
- Verification;
- Knowledge Model;
- Packaging;
- Automation;
- Reference;
- Roadmap;
- `README.md`; and
- `docs/README.md`.

Ingestion and Extraction remain within ACMP. They require changes only if their
existing language implies KGI ownership, KGI dependency, organizational
governance authority, or post-handoff control.

No ACMP Data Schema Specification is created or implied by this decision.

## Decision authority and future review

This decision records the human owner's approved ACMP–KGI responsibility
boundary. Any future proposal to merge the projects, transfer responsibility,
make KGI an ACMP dependency, or establish an ACMP–KGI interface must be reviewed
and approved separately.

The boundary must be reconsidered only if authoritative evidence shows that the
systems' purposes or ownership responsibilities have materially changed. A
difference in terminology or the presence of similar capabilities is not by
itself sufficient to reopen the decision.
