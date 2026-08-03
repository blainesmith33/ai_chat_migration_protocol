# ACMP Packaging Specification

## Status

Authoritative conceptual boundary. This specification defines package semantics
only. It does not select serialized formats, database schemas,
provider-specific packages, or implementation technologies.

## Conceptual Inputs

Packaging may consume identified Source Artifacts, Knowledge Candidates,
Verification Records, eligible Knowledge Objects, Reference Records, selection
instructions, applicable human decisions, and known processing context.
Inclusion as an input does not imply selection or approval.

## Independently Requested Consumer-Package Outputs

Packaging may generate one or more independently requested Consumer Packages.
Each package stands on its own. Migration and RAG packages are possible package
types but are not required as a pair.

## Package Type and Intended Consumer

Each package identifies its package type and intended consumer. These
identifiers state the requested purpose and boundary; they do not make the
consumer authoritative or guarantee consumer compatibility.

## Selection Scope

Each package identifies the selection scope, including the applicable request,
selection rules or review decisions, included material, and traceable
exclusions. Selection does not modify preserved source or erase unselected
content.

## Lineage and Manifest Obligations

Each package includes or resolves a manifest that identifies the package,
selected inputs, relevant transformations and versions, verification activity,
human decisions, selection context, Reference links, and package-generation
context when known.

Packaging records provenance created by selection and assembly. Reference owns
durable identifiers, resolvable citations, cross-object lineage links, and
historical relationships. Neither capability may claim lineage beyond the
available evidence.

## Conflict, Uncertainty, and Limitation Disclosure

Known conflicts, uncertainty, missing lineage, exclusions, access constraints,
and compatibility limitations relevant to the package remain visible. A
package must not present unresolved conflict or missing evidence as settled or
complete.

## Verification and Human-Approval Boundaries

Packaging applies the verification and human-approval requirements governing
its selection scope. It does not create source authorization, convert automated
scores into approval, or bypass an absent human decision. Package generation
does not itself make content true or approved beyond the recorded scope.

## Reproducibility Expectations

A package identifies the known inputs, selection context, transformations,
versions, decisions, and limitations needed to evaluate whether its generation
can be reproduced. If exact reproduction is not possible, the reason remains
explicit rather than being hidden.

## Automation Coordination Boundary

Packaging is separate from Automation. Automation may coordinate a Packaging
request but cannot define package semantics or bypass selection, verification,
or human-approval requirements. Packaging records the resulting package and
selection context; Automation records its coordination activity.

## Handoff Responsibility

Packaging is responsible for an inspectable package and its manifest through
the recorded handoff boundary. The receiving consumer is responsible for
acknowledgment, import, runtime use, and downstream governance unless a later
approved contract states otherwise. Known handoff failures or limitations
remain traceable.

ACMP may record a receiver-reported acknowledgment, rejection, partial import,
or failure as handoff evidence. Recording that report does not decide the
receiver's governance acceptance or alter the receiver's retained
representation.
