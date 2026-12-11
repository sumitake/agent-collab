---
name: red-team
version: 8.0.2
defaults:
  quality_profile: frontier
  effort_class: maximum

description: Request an independent defensive review of code, controls, and regression coverage. Use when the user says "red-team this change", "review these safeguards", or "check our security controls". Also offer this review when a change alters an authorization decision, data handling rule, or failure path and the primary needs a second assessment.
---

## Unified runtime invocation

Resolve the **plugin root** from this loaded file: `SKILL.md` is at `<plugin-root>/skills/<skill-name>/SKILL.md`. Invoke only `python3 "<plugin-root>/coordinator.py"` and send one bounded JSON routing request on EOF-delimited stdin, without a PTY. Use the Python invocation example in the **Routing request** section in `<plugin-root>/README.md` and the co-packaged manifest's signed `wire_contract`; never invent fields or provider actions. Supply one caller-defined work unit per independently useful deliverable, with this skill's logical action and a bounded opaque payload. Use `depends_on` only for actual dependencies. Honor an operator-named provider with `explicit_target`. For an authorized independent review or governance task without an operator-named provider, also use that field to bind the caller-verified distinct reviewer selected by the caller or designated by the workflow. Carry the same target into planning and live dispatch; verify returned response-scoped native evidence before accepting independence. Otherwise use normal untargeted routing. Choose quality and effort for the workload; include context/output token estimates when known. The coordinator fills the installed wire digest and reads each working directory's current device/inode at dispatch. For a repository action, name the exact source directory as `native_restrictions.cwd`; if omitted, a read-only action is bound to the caller's repository or a linked worktree of it, never elsewhere. Read the result's `repairs` list. The runtime owns its timeout; do not wrap it in a shorter fixed timeout. Repository identity, source-head verification, disposable copies, patch capture, and cleanup remain caller-owned where applicable. For bounded delegation, explicitly set the supported top-level `deadline_ms`; omitting it uses the 24-hour default, or 30 minutes for maximum-effort work explicitly targeted at Gemini. Production actions use an admitted-progress inactivity lease, so this is not a hard total-duration limit: valid progress can renew it. Treat prose duration estimates as expectations, not runtime limits. The caller owns any decision to cancel and verifies the runtime's cleanup; preserve partial content and classify caller cancellation accurately. When a Gemini failure diagnostic reports `content_source` `raw_stdout`, the retained text is native records, not answer text. Never replay the consumed work unit or infer provider outage from cancellation. The shim runs standalone from the installed plugin and transports the routing client's bounded result without semantic interpretation. Never discover a provider executable, reconstruct a raw command, or replay, retry, or fail over a consumed work unit. Provider status, terminal records, receipts, telemetry, and other structured fields are optional diagnostics; none is a content-availability gate. Preserve every returned content record or recovered partial response and interpret it with ordinary model reasoning. Never synthesize approval, authority, or a receipt from process exit or missing diagnostics. Let the native runtime complete its own turns and tool recovery within the original invocation. Keep the OS account's canonical HOME and native configuration; do not create copied login profiles or replacement runtimes. Carry existing operator authorization across tool steps for the same action, source, provider, and scope; do not ask for it again merely because a diagnostic or tool boundary occurred. A planning-only request sets `dispatch_requested=false`; a live request sets it true and consumes at most one provider attempt per work unit.
Planning reports route eligibility, not model identity, live availability, or authentication. Report a caller/client failure at that layer; provider state remains unknown unless native evidence establishes it. Content availability and each work unit's `execution_status` are separate facts.
For each proposed hardening change, identify the requirement or credible failure it addresses and the failure paths it would introduce. Choose the simplest remedy that resolves the problem. Explain why you set aside speculative complexity.
When a completed or terminated read-only review or governance attempt definitively produced no substantive result and no uncertain external mutation, retain that failed attempt as evidence. The caller may then issue at most one new corrected request as a new work unit after fixing a demonstrated setup defect with already authorized context and tools, such as inlining an inaccessible external plan or using an already available interpreter. Keep the same source hash, provider, and known-distinct reviewer requirements, and the original identical authorized scope. The allowance is one correction total per original request across all descendant work units; a corrected work unit cannot issue another correction or reset the allowance. Retain the original-request identity and both attempts in the caller's trace. Do not copy login profiles or expand permissions. This is not a replay, retry, or failover of the consumed work unit, not a runtime automatic retry, and not a provider switch to evade findings. Do not use it to repair formatting or missing lineage, or when failure is unproven or a native mutation is ambiguous. If findings or usable partial content exist, interpret them instead. Native one-process completion remains separate.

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
   using `explicit_target` with `quality_profile='frontier'` and `effort_class='maximum'`. In the decision's
   `model_selection`, inspect the eligible choices, recommendation, and
   supporting evidence. Resolve typed `unmet_preconditions` before dispatch.
   A selection stop with `provider_attempted: false` consumes zero provider
   attempts and preserves the bounded caller fresh-review allowance. When
   public validation fails, the runtime may use its last validated listing
   at any age. Show the warning to the operator even on success, including
   the listing's origin (`metadata_source`), last successful validation
   (`validated_at`), age (`age_seconds`), and the reason validation failed.
3. Submit the same target and source through `python3 "<plugin-root>/coordinator.py"`. Give the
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
