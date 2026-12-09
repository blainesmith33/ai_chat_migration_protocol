# ACMP Protocol Specification

## Status

Authoritative conceptual Protocol baseline for version `0.1.0`. The semantic
contracts below are approved. Serialized schemas and conformance tests do not
yet exist and must not be inferred from this document.

## Protocol Role

Protocol is a specification domain, not a runtime processing component. It
defines normative contracts that Ingestion, Extraction, Verification,
Knowledge, Reference, Automation, and Packaging must follow.

Roadmap is a separate repository domain for sequencing and future work. A
Roadmap entry does not create a Protocol requirement or implementation
approval.

## Shared Object Contracts

Protocol recognizes these shared concepts:

- **Source Artifact:** externally authorized source content retained immutably
  with known acquisition context and limitations;
- **Knowledge Candidate:** proposed knowledge produced by Extraction;
- **Verification Record:** recorded evaluation activity, evidence, uncertainty,
  conflict, and human decisions about candidates;
- **Knowledge Object:** knowledge created or updated from eligible candidates;
- **Reference Record:** durable identity, resolvable citation, cross-object
  lineage, and historical relationship;
- **Workflow execution record:** coordination history produced by Automation;
- **Consumer Package:** one independently requested package for an identified
  type, consumer, and selection scope.

ACMP does not currently define a persistent “Verified Knowledge” object. The
term describes a conceptual verified state unless a later approved schema
decision establishes a separate object.

Eligibility means eligibility for the identified ACMP action or authorized
ACMP output. An eligible candidate may create or update a portable ACMP
Knowledge Object; it does not thereby become authorized for organizational
reliance, retrieval, or acceptance by a receiving governance system.

## Minimum Shared Metadata

When applicable and available, every shared object contract must identify:

- durable identity and object kind;
- applicable contract or semantic version;
- lifecycle status and historical relationships;
- originating inputs and operation context;
- human actor, authority, and decision scope where a decision exists;
- uncertainty, conflict, omissions, and known limitations;
- references needed to trace transformations and package selection.

Unavailable information remains explicitly unavailable. Protocol does not
permit invented values or claims of provenance beyond evidence. Shared fields and serialization obligations are defined in the approved prose Data Schema Specification; executable schemas remain pending.

## Identity and Lifecycle Rules

Retained Source Artifact content is immutable. Corrections and replacements
create linked artifacts or versions. Derived objects retain their own identity
and links to prior inputs or states. Supersession, rejection, exclusion, and
reprocessing preserve history rather than silently rewriting it.

Protocol lifecycle rules govern ACMP-managed objects and records. Correction,
versioning, rejection, exclusion, reprocessing, and supersession preserve
ACMP history but do not alter or govern a downstream system's retained
representation.

Deletion occurs only under an externally authorized retention policy. ACMP
retains only the deletion-event metadata that policy permits.

Reference owns durable identifiers, resolvable citations, cross-object lineage
links, and historical relationships. Originating subsystems retain ownership
of provenance created by their operations. Reference may index or normalize
that provenance but cannot silently replace it.

## Versioning and Compatibility

Contracts, classifications, transformations, verification activity, package
selection, and relevant rules must identify their versions when known.
Compatibility must be explicit: a consumer or subsystem must not assume that
differently versioned contracts are interchangeable. Detailed compatibility
rules belong to an approved shared schema or the affected subsystem
specification.

## Cross-Subsystem Invariants

1. Source authorization is external to ACMP and its available context is
   recorded.
2. Retained source content is immutable except for authorized policy deletion.
3. Known inputs, transformations, versions, verification, human decisions, and
   package-selection context remain traceable.
4. Missing or uncertain lineage is visible.
5. Classifications are extensible and versioned; exclusions do not alter source
   and remain traceable.
6. Verification Records document evaluation and human decisions; eligible
   candidates may create or update Knowledge Objects.
7. Human approval cannot be inferred from automation, model output, confidence,
   or evidence presence.
8. Packaging is separate from Automation and packages are independently
   requested.
9. Named integrations are adapter-based Roadmap candidates until individually
   approved.
10. Approved shared contracts and schemas precede dependent implementation.

## Protocol and Subsystem Specification Boundary

Protocol owns shared semantics, minimum metadata, identity, lifecycle,
versioning, compatibility, and cross-subsystem invariants. Each subsystem
specification owns its fields, states, transitions, validation, and processing.
Neither conceptual prose nor a draft schema is an approved normative schema.

## Inputs and Outputs

ACMP may accept any externally authorized knowledge-bearing source. It may
produce Source Artifacts, Knowledge Candidates, Verification Records,
Knowledge Objects, Reference Records, workflow execution records, Consumer
Packages, manifests, and audit context. Particular fields and formats are not
defined here.

## Human Authority and Limitations

Humans or applicable external governance determine source authorization and
approval scope. ACMP records decisions and assists evaluation; it does not
grant authority, establish universal truth, conceal conflicts, or govern the
consumer after handoff.

## Related Specifications

- [Ingestion](02_ingestion.md)
- [Extraction](03_extraction.md)
- [Verification](04_verification.md)
- [Knowledge Model](05_knowledge_model.md)
- [Automation](06_automation.md)
- [Reference](07_reference.md)
- [Roadmap](08_roadmap.md)
- [Packaging](packaging.md)
- [Shared Data Schema Specification](data_schema.md)
