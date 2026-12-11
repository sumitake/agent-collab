---
name: qa-verify
version: 8.0.2
defaults:
  quality_profile: economical
  effort_class: minimal

description: Ask the reviewer to QA the output of a completed execution against the original request — did the work actually meet the spec, or are there ignored constraints, off-by-one errors, hallucinated fields, or silent partial successes. Use when the user says "did this actually do what I asked," "verify my work with the reviewer," "QA check this," "sanity-check the output," "did the execution meet the spec," "did we actually complete the task," or "validate the result." Also offer this proactively when the active primary has just finished a complex multi-step execution (data transformation, large refactor, batched file edits, multi-API workflow, deploy script) and is about to report success — a QA pass with caller-verified independence before claim-of-completion catches the silent-success-with-missing-constraint failure mode that visual inspection often misses.
---

## Unified runtime invocation

Resolve the **plugin root** from this loaded file: `SKILL.md` is at `<plugin-root>/skills/<skill-name>/SKILL.md`. Invoke only `python3 "<plugin-root>/coordinator.py"` and send one bounded JSON routing request on EOF-delimited stdin, without a PTY. Use the Python invocation example in the **Routing request** section in `<plugin-root>/README.md` and the co-packaged manifest's signed `wire_contract`; never invent fields or provider actions. Supply one caller-defined work unit per independently useful deliverable, with this skill's logical action and a bounded opaque payload. Use `depends_on` only for actual dependencies. Honor an operator-named provider with `explicit_target`. For an authorized independent review or governance task without an operator-named provider, also use that field to bind the caller-verified distinct reviewer selected by the caller or designated by the workflow. Carry the same target into planning and live dispatch; verify returned response-scoped native evidence before accepting independence. Otherwise use normal untargeted routing. Choose quality and effort for the workload; include context/output token estimates when known. The coordinator fills the installed wire digest and reads each working directory's current device/inode at dispatch. For a repository action, name the exact source directory as `native_restrictions.cwd`; if omitted, a read-only action is bound to the caller's repository or a linked worktree of it, never elsewhere. Read the result's `repairs` list. The runtime owns its timeout; do not wrap it in a shorter fixed timeout. Repository identity, source-head verification, disposable copies, patch capture, and cleanup remain caller-owned where applicable. For bounded delegation, explicitly set the supported top-level `deadline_ms`; omitting it uses the 24-hour default, or 30 minutes for maximum-effort work explicitly targeted at Gemini. Production actions use an admitted-progress inactivity lease, so this is not a hard total-duration limit: valid progress can renew it. Treat prose duration estimates as expectations, not runtime limits. The caller owns any decision to cancel and verifies the runtime's cleanup; preserve partial content and classify caller cancellation accurately. When a Gemini failure diagnostic reports `content_source` `raw_stdout`, the retained text is native records, not answer text. Never replay the consumed work unit or infer provider outage from cancellation. The shim runs standalone from the installed plugin and transports the routing client's bounded result without semantic interpretation. Never discover a provider executable, reconstruct a raw command, or replay, retry, or fail over a consumed work unit. Provider status, terminal records, receipts, telemetry, and other structured fields are optional diagnostics; none is a content-availability gate. Preserve every returned content record or recovered partial response and interpret it with ordinary model reasoning. Never synthesize approval, authority, or a receipt from process exit or missing diagnostics. Let the native runtime complete its own turns and tool recovery within the original invocation. Keep the OS account's canonical HOME and native configuration; do not create copied login profiles or replacement runtimes. Carry existing operator authorization across tool steps for the same action, source, provider, and scope; do not ask for it again merely because a diagnostic or tool boundary occurred. A planning-only request sets `dispatch_requested=false`; a live request sets it true and consumes at most one provider attempt per work unit.
Planning reports route eligibility, not model identity, live availability, or authentication. Report a caller/client failure at that layer; provider state remains unknown unless native evidence establishes it. Content availability and each work unit's `execution_status` are separate facts.
For each proposed hardening change, identify the requirement or credible failure it addresses and the failure paths it would introduce. Choose the simplest remedy that resolves the problem. Explain why you set aside speculative complexity.
When a completed or terminated read-only review or governance attempt definitively produced no substantive result and no uncertain external mutation, retain that failed attempt as evidence. The caller may then issue at most one new corrected request as a new work unit after fixing a demonstrated setup defect with already authorized context and tools, such as inlining an inaccessible external plan or using an already available interpreter. Keep the same source hash, provider, and known-distinct reviewer requirements, and the original identical authorized scope. The allowance is one correction total per original request across all descendant work units; a corrected work unit cannot issue another correction or reset the allowance. Retain the original-request identity and both attempts in the caller's trace. Do not copy login profiles or expand permissions. This is not a replay, retry, or failover of the consumed work unit, not a runtime automatic retry, and not a provider switch to evade findings. Do not use it to repair formatting or missing lineage, or when failure is unproven or a native mutation is ambiguous. If findings or usable partial content exist, interpret them instead. Native one-process completion remains separate.

# QA verify — verification of a completed execution

A second-opinion is a review of a *plan*. A code-review is a critique of a *code artifact*. **qa-verify is verification of a completed *execution* against the original request.** The point is to catch the gap between "the script ran" and "the script accomplished what was actually asked for" — missed constraints, off-by-one results, hallucinated output fields, silent partial successes that look complete at a glance.

Treat reviewer independence as unverified until the caller establishes the observed families and sources under the verifier-independence contract below. Role names and an opposing position do not establish a different model family.

## When to use

Use this skill when one or more of the following are true:

- **The user explicitly asks for it** — "did this actually do what I asked," "verify my work with the reviewer," "QA check this," "sanity-check the output," "did the execution meet the spec," "did we actually complete the task," "validate the result," "QA pass."
- **A complex multi-step execution just finished** — data pipeline run, schema migration, large refactor, batched file edits, multi-API workflow, automated deployment, parameter sweep, bulk transformation — and the output is non-trivial to inspect by eye.
- **the active primary is about to report success** on something hard-to-reverse and visual inspection would not catch a silent partial-success. (Examples: 47 of 50 records migrated successfully but 3 silently dropped; a refactor passes tests but changed a constant from `1000` to `100`; a deploy script ran without errors but rolled out only 2 of 3 replicas.)
- **The task had explicit numerical or structural constraints** — "transform all rows matching X," "produce exactly N rows," "include columns A B C D," "ignore comments starting with `//`" — that can be checked against the output deterministically by a careful reader.

## When to skip

Skip this skill when:

- **The success is visually obvious to the user.** A two-line script that prints `Hello, World!` doesn't need QA verification.
- **There is no defined "did it meet the spec" criterion.** Open-ended creative work (a draft email, a brainstorm output) has no pass/fail; use `second-opinion` for general critique instead.
- **The task was so trivial that QA-pass-cost > defect-risk-cost.** Don't burn a verifier call on a renamed variable.
- **The execution produced its own test suite that already covers the constraint.** A migration that ran a `SELECT COUNT(*)` post-check and asserted equality with the input row count has self-verified that constraint; piling on a verifier pass adds noise.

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

See this skill's Unified runtime invocation and Public repository governance
for the one bounded caller fresh-review allowance. It is a new work unit after
a completed or terminated attempt with no substantive result, not a replay of
the consumed work unit.

## Procedure

### 1. Gather the three pieces of evidence

A QA pass needs all three:

- **The original request** — exactly what the user asked for, with all constraints. Paraphrasing here defeats the QA; the verifier must see the actual ask.
- **The work product** — the code, query, script, or process that was run. Without this, the verifier cannot see whether the implementation could plausibly meet the constraints.
- **The output / result trace** — the actual output, log, summary statistics, file diff, or whatever artifact the execution produced. If the work touched multiple files or systems, include a comprehensive trace; partial evidence produces partial QA.

If any of the three is missing, gather it before invoking. A QA pass on incomplete evidence is worse than no QA pass — the false-pass signals "all clear" when the verifier never saw the relevant gap.

### 2. Instruct the verifier as a strict QA inspector

Before dispatch, select a reviewer with known lineage distinct from the observed primary. Submit the sealed QA role through
`python3 "<plugin-root>/coordinator.py"` with `quality_profile='economical'` and `effort_class='minimal'` (the skill default; raise the closed quality and effort profiles only for subtle correctness constraints).
After the response, verify the observed reviewer lineage before treating it as
independent governance evidence.

Use this prompt template for QA content. Provider formatting is not an output
contract; the caller reasons over the complete raw response:

```
You are a strict QA inspector. Verify the Final Output against the Original Request below. Look for hallucinations, off-by-one errors, ignored constraints, silent partial successes, and any gap between what was asked and what was delivered.

Use `APPROVE` only when no material constraint is missed,
`REQUEST_CHANGES` when a real failed constraint is found, and
`NEEDS_DISCUSSION` when the available evidence cannot resolve the question.
Put each failed constraint and its evidence in a descriptor-owned finding.

--- ORIGINAL REQUEST ---
[paste the user's actual request, with all constraints]

--- WORK PRODUCT ---
[paste the code / query / script / process that was run]

--- FINAL OUTPUT ---
[paste the actual output / log / result trace / summary]
```

**Make the inspector earn an approval.** When filling in the ORIGINAL REQUEST
constraints, phrase each one at evidence level, not presence level: require the
inspector to produce what it checked (a recomputed count, a traced value, a
`file:line`, a re-read artifact) rather than confirm that a section or field
exists — a presence-level constraint lets the inspector pass work it never
actually inspected. Name the likely shortcuts explicitly (e.g., "do not verify
the row count from the summary line; recount from the output rows"), and state
what is out of scope so the inspector does not thrash on style nits or
pre-existing issues. A clean approval against presence-level constraints is weak
evidence; weigh it accordingly in step 3.

Read the complete nonempty raw response and deduce the best-supported QA verdict
with ordinary reasoning. Preserve partial or mixed prose; never fabricate a
receipt or replay the request for formatting.

### 3. Adjudicate the QA result

The verdict is not the deliverable; the adjudication is.

**On `REQUEST_CHANGES`:**

- Investigate each failed constraint. Open the relevant code or output and confirm the verifier's claim. A verifier can hallucinate even when the prompt is tightly constrained.
- If the failed constraint is real, inform the user clearly: **the QA pass failed, here are the missed constraints, here is the proposed fix.** Do not minimize.
- If the failed constraint is hallucinated, report that explicitly: "the reviewer flagged X, but X is not in fact missing — the {field/line/path} is present at {location}." Do not automatically issue a second provider request. A later caller-authorized request is a new attempt. If the caller authorizes one, include the clarification in that new request. Otherwise, move on.

**On `APPROVE`:**

- Report "no issues flagged on independent review" — **not** "verified correct." A clean QA pass is one signal, not a guarantee; an independent reviewer can also miss bugs the executor missed. Overstating a PASS as "correctness verified" trains the user to trust the QA layer more than it deserves.

**On `NEEDS_DISCUSSION`:**

- Surface the unresolved or terminal result and recommend manual inspection of
  the relevant constraints. Do not pretend a verdict happened.

## Examples across domains

QA verification applies wherever a task has a defined "did it meet the spec" criterion. A representative sample:

| Domain | Execution being verified | What a typical FAIL surfaces |
|---|---|---|
| Data engineering | A pipeline run that transformed 50,000 input rows into a target schema | Silent drop of N rows due to a null in an unexpected column; off-by-one in a date-range filter; aggregate-function mismatch (SUM where MEAN was specified) |
| Database engineering | A schema migration that added a column with backfill | Backfill missed rows that matched a NULL condition the migration script didn't anticipate; new column constraint not enforced on pre-existing rows |
| Backend / web | A bulk-update API call across 200 customer records | 197 records updated, 3 silently failed with a swallowed exception; updates applied with wrong currency for non-USD customers |
| Financial reporting | A quarterly variance-report regeneration | Missing one segment that was added in the source data mid-quarter; rounding-error accumulation in the running totals |
| Clinical research | An adverse-event extraction across 500 patient records | Missed events recorded only in free-text notes; classification miscategorized two events under a similar but distinct MedDRA code |
| Operations | An on-call runbook execution (rotate certificates across 12 hosts) | 11 hosts rotated successfully, host #12 silently skipped due to a hostname pattern mismatch in the script's regex |
| ML / data science | A feature-store backfill computing a new aggregate over historical data | Backfill produced values for 90% of users; the other 10% used an older code path that doesn't emit the new feature |
| Compliance | A consent-record audit that flagged users for re-consent | Missed users whose consent record had a timezone-offset format the audit query didn't normalize |
| Product / growth | An A/B test variant rollout to 5% of traffic | Variant rolled out to 5% of *sessions* but only 3% of *users* due to a multi-device de-dup oversight |
| Systems engineering | A coordinated configuration push across 30 edge nodes | 29 nodes updated; node #30 silently failed because its disk was full — the push script reported success because the file write succeeded into the OS write cache |

The descriptor-owned review verdict applies to all of these uniformly; what shifts is the categories of "ignored constraint" the verifier should be on the lookout for, framed in step 2's instruction.

## Anti-patterns

- **Sending only the final output without the original constraints.** The verifier cannot QA against a spec it has never seen. The triple-evidence requirement (request + work product + output) is non-negotiable.
- **Using this for simple tasks where success is visually obvious.** Wastes a verifier call and adds noise to the audit log.
- **Overstating an approval as "verified correct."** It means "no issues flagged on this independent review." Independent reviewers also miss bugs. Phrasing matters; precision protects the user from over-trusting the layer.
- **Claiming independent QA when the observed reviewer shares the executing author or primary family, or lineage is unknown.** Such findings remain advisory and cannot clear required independent verification.
- **Replaying for formatting.** Preserve the raw result; never ask a second
  provider attempt merely to obtain different formatting.
- **Treating a hallucinated FAIL as a real fail.** Verify each FAILED CONSTRAINT against the actual output before alarming the user. Hallucinations happen in QA too.
- **Using frontier/maximum reflexively.** Binary verification is usually the right job for economical/minimal; reserve frontier/maximum for constraints requiring subtle correctness reasoning (numerical stability, regulatory interpretation, or domain-specific edge cases).
- **Running QA on incomplete evidence** and reporting approval to the user. A QA pass on partial evidence signals "all clear" when the verifier never saw the relevant gap. Better to gather full evidence first and accept the latency.
- **Inferring "this is correct" from a clean approval.** Re-read the prior point. Words matter; the user will calibrate their downstream trust on yours.
