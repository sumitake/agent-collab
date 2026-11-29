---
name: red-team
version: {{ skill_version }}
{{ red_team_defaults_block }}
description: Request an independent defensive review of code, controls, and regression coverage. Use when the user says "red-team this change", "review these safeguards", or "check our security controls". Also offer this review when a change alters an authorization decision, data handling rule, or failure path and the primary needs a second assessment.
---

# Defensive security review

Read the supplied code and tests to assess whether a safeguard provides its
promised protection. The caller verifies reviewer independence before counting
the assessment as governance evidence.

## When to use

Use this review when the expected protection can be stated and the matching
source or diff is available. For example, a change to a record-update policy
can be reviewed alongside its permission check and the tests for a read-only
user. If the source is incomplete, identify the missing evidence.

<!-- verifier-independence:start -->
## Verifier independence (functional contract)

Independence is caller-verified governance evidence, not a routing guarantee.
Selecting a candidate and accepting independent approval are different stages.

Before dispatch, record the observed lineage and source for the active primary. Prior contributors remain eligible for a fresh independent review. Record and verify artifact-author lineage for provenance. Use currently known native configuration
or response-scoped observations for potential family selection only.
Provider-free planning inspects eligible actions and routes; it does not prove
model identity. Select a reviewer only when its currently known lineage is
distinct from the primary. Honor an operator-named provider; do not silently replace it.
For an authorized independent review or governance task without an operator-named
provider, bind the verified reviewer selected by the caller or designated by the
workflow using `explicit_target`. Carry that same target into planning and live
dispatch; untargeted planning does not bind a later live request. If the target
becomes unavailable, report it without silent substitution or replay.
If no known-distinct eligible reviewer is established, do not dispatch
as independent governance; explain the missing capability or evidence before
an expensive dispatch. Do not classify an untried provider unavailable, loop
operator waivers, or invent a required identity probe or schema service before
every review. An authorized advisory review may still proceed.
An OpenCode name is transport information, not lineage. Use only a
descriptor-admitted review or governance action; never substitute document
intent for review.

After the response returns, record the observed reviewer lineage and source.
Configuration-scoped observations remain configuration; they never prove the
model that produced the returned response. Independent approval requires
response-scoped native evidence correlated to that returned response, with
known primary and reviewer lineages, and a reviewer
distinct from the primary. A route,
provider name, status, receipt, self-assertion, or configuration observation
alone does not prove lineage. Preserve unknown lineage as unknown. Do not replay a
consumed review to repair missing lineage, formatting, or adverse findings;
retain useful advisory content without looping waivers or clearing required
independent approval.
<!-- verifier-independence:end -->

## Procedure

1. Agree on the control and the source to review. Record the revision or
   identify the supplied snapshot. Include the control requirement, relevant
   implementation, and existing tests. Scope the work to a read-only review
   of these artifacts.
2. Plan one `review.repository` work unit for the caller-verified reviewer
   using `explicit_target` {{ red_team_call_params }}. In the decision's
   `model_selection`, inspect the eligible choices, recommendation, and
   supporting evidence. Resolve typed `unmet_preconditions` before dispatch.
   A selection stop with `provider_attempted: false` consumes zero provider
   attempts and preserves the bounded caller fresh-review allowance. When
   public validation fails, the runtime may use its last validated listing
   at any age. Show the warning to the operator even on success, including
   the listing's origin (`metadata_source`), last successful validation
   (`validated_at`), age (`age_seconds`), and the reason validation failed.
3. Submit the same target and source through `{{ mcp_tool_ask }}`. Give the
   reviewer these instructions:

   > Perform a read-only review of the supplied source and tests. Trace the
   > control from the normal entry point to the protected operation. Identify
   > where the code enforces the requirement and which tests cover it. For
   > each gap, cite the source, describe its impact, and propose the smallest
   > mitigation and a safe regression assertion using local fixtures. Keep
   > the review within the supplied artifacts.

4. The primary checks each finding against the revision. Report the file and
   line, observed behavior, consequence, and proposed fix. Distinguish a
   missing test from a demonstrated defect. For example, if the read-only
   permission check is present but lacks coverage, recommend a fixture test
   asserting the ordinary denial result and an unchanged record. Qualify
   speculative hardening as such. Preserve the raw response and verify
   response-scoped reviewer lineage before recording independent approval.
   Report what remains unverified when the evidence supports only an advisory
   result.
