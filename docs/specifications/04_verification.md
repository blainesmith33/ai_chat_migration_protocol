# ACMP Verification Specification

## Status

Authoritative conceptual boundary. Final fields, state names, transitions,
validation rules, and reviewer permissions remain future approved work.

## Mission

Verification evaluates Knowledge Candidates against available source material,
evidence, conflicts, uncertainty, and human judgment. It records activity and
decisions without claiming certainty beyond evidence.

## Verification Records

A Verification Record documents evaluation and human decisions concerning one
or more Knowledge Candidates. It records known inputs, evidence references,
activity and versions, conflicts, uncertainty, limitations, decision authority,
scope, and historical relationships when available.

Evidence presence, automated scoring, or a completed workflow does not itself
constitute approval.

## Knowledge Semantics

ACMP does not currently define a separate persistent “Verified Knowledge”
object. “Verified Knowledge” is a conceptual verified state unless a later
approved schema decision establishes a distinct object.

An eligible candidate may create or update a Knowledge Object. The relevant
Verification Record remains distinct and traceable; eligibility does not erase
the candidate, evidence, uncertainty, or decision history.

## Human Decision Boundary

Only an authorized human may record a human approval decision for its stated
scope. Automation may collect evidence, identify conflict, recommend routing,
or present a decision interface. It may not impersonate a reviewer or convert
confidence into approval.

Applicable external governance may require additional review. ACMP records the
known authority and limitation context but does not create that authority.

## Conflict and Uncertainty

Conflicting candidates or evidence remain visible with their known provenance,
context, decision, rationale, scope, and date. Missing evidence and unresolved
uncertainty remain explicit. A later decision may supersede an earlier outcome
without silently rewriting history.

## Provenance and Reference

Verification records provenance created by its evaluation and decision
operations. Reference owns durable identifiers, resolvable citations,
cross-object lineage, and historical relationships; it may index or normalize
Verification provenance but cannot silently replace it.

## Handoff Boundary

Verification ends with recorded evaluation and human decision context.
Knowledge determines creation or update behavior for eligible Knowledge
Objects. Packaging applies its own selection and approval boundaries. Detailed
states, transitions, validation, and processing remain in future approved
Verification contracts and schemas.
