# ACMP Extraction Specification

## Status

Initial conceptual specification. Candidate schemas, taxonomies, and scoring
calibration are not yet finalized.

## Extraction Mission

Extraction identifies meaningful, reusable knowledge in preserved Source
Artifacts and expresses it as reviewable Knowledge Candidates without
claiming that the candidates are verified.

## Knowledge Candidates

A Knowledge Candidate is a proposed unit of knowledge derived from one or
more identified source regions. A candidate should be understandable enough
to review independently while retaining the context required to avoid
misrepresentation.

Candidate identity must remain distinct from a verified Knowledge Object.
Rejection or supersession does not erase the extraction record.

## Classification

Extraction may assign candidate types or topics to support routing and
review. Classification must be:

- versioned;
- extensible;
- traceable to the classifier or rule used;
- distinguishable from source-provided labels;
- revisable without changing the preserved source.

The initial documentation does not define a final classification taxonomy.

## Confidence Scoring

Confidence is a processing signal describing an extraction system's
assessment of its result. A score must identify its method or model context
and must not be interpreted as factual truth or human approval.

Thresholds may route candidates for review, but they must not silently bypass
human authority where approval is required.

## Lineage Tracking

Each candidate must retain lineage sufficient to identify:

- source artifact or artifacts;
- relevant source region or selection;
- extraction rule, prompt, model, or operator;
- extraction execution and version context;
- transformations applied to produce the candidate;
- related candidates when content was split, combined, or deduplicated.

Lineage is append-only evidence of derivation, not a substitute for the
preserved source.

## AI-Assisted Extraction Rules

AI-assisted extraction must:

1. operate through a provider abstraction;
2. use identified prompt and model versions;
3. receive only authorized source material;
4. return candidates in a reviewable normalized form;
5. record errors, refusals, truncation, and incomplete outputs;
6. separate generated wording from direct source excerpts;
7. avoid filling missing facts with plausible content;
8. remain subject to verification and human approval.

## Extraction Boundary

Extraction ends with proposed candidates, classifications, confidence
signals, and lineage. Evidence evaluation, approval, knowledge finalization,
and consumer packaging occur elsewhere.
