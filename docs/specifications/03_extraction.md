# ACMP Extraction Specification

## Status

Authoritative conceptual boundary. Candidate schemas, taxonomies, validation,
and scoring calibration remain future approved work.

## Mission

Extraction produces reviewable Knowledge Candidates from retained Source
Artifacts without claiming verification or altering source content.

## Knowledge Candidates

A Knowledge Candidate is a proposed unit of knowledge derived from one or more
identified source regions. Its identity remains distinct from Source Artifacts,
Verification Records, and Knowledge Objects. Rejection, supersession,
re-extraction, or exclusion does not erase its history.

## Classification

Extraction classifications are extensible and versioned. A classification
identifies the rule, taxonomy, model, or human review context that produced it
when known. Source-provided labels remain distinguishable from Extraction
classifications.

No final taxonomy is approved by this baseline. Missing and uncertain
classification context remains visible rather than being invented.

## Derived-Output Exclusion

Content may be excluded from a derived output only under an identified rule or
review decision. The exclusion records its scope, reason, rule or decision
context, and affected lineage. The preserved source remains unchanged.

Exclusion is not deletion, rejection, or proof that content lacks value. Human
authority and applicable policy continue to govern approval and selection.

## Extraction Provenance

Extraction records provenance created by its operations, including known input
artifacts and regions, transformations, versions, classification context,
exclusions, errors, truncation, and incomplete results. Missing or uncertain
lineage remains explicit.

Reference owns durable identifiers, resolvable citations, cross-object lineage,
and historical relationships. It may index or normalize Extraction provenance
but cannot silently replace it.

## Automated and AI-Assisted Extraction

Automated output is unverified. Confidence and classification assist routing
and review; they do not establish truth or human approval. Extraction must not
fill missing facts with plausible content or claim fidelity beyond evidence.

Extraction metadata may assist internal ACMP workflow routing and review. It
does not perform organizational knowledge routing or grant downstream
governance authority.

Named providers remain adapter concerns and are not Protocol dependencies
without individual approval.

## Handoff Boundary

Extraction ends with proposed candidates, versioned classification context,
traceable exclusions, limitations, and originating provenance. Verification
evaluates candidates; Knowledge manages eligible Knowledge Objects; Packaging
selects consumer outputs. Specific fields, states, transitions, validation, and
processing remain in later approved Extraction contracts and schemas.
