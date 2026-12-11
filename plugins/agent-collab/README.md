# agent-collab 8

`agent-collab` is one collaboration package with a routing-only public request
boundary and one co-packaged native runtime. Public callers choose logical work and can select an eligible model
from a targeted plan. The native runtime owns transport and launch. Provider final content is opaque to the runtime and is
interpreted by the calling agent with ordinary reasoning.

Package version: **8.0.2**

This package targets signed and notarized provider runtime `5.2.2` for macOS
arm64 and x86_64, with manifest schema 4, runtime protocol 5, native contract 4,
and wire schema 13. The descriptor admits 12 logical actions and eight logical
agents. The public coordinator is a bounded routing-only shim.
Provider-authored schema, verdict, findings, receipt, telemetry, and
terminal-wrapper fields are not content-availability gates. Every bounded
observed nonempty final or recovered partial remains available to the caller.

Worker guidance sets an inactivity bound, distinguishes it from expected task
duration, and defines the primary's validation handoff. Review guidance requires
exact method-level evidence for external API blockers. Runtime 5.0.12 adds
bounded optional hints for some native Agy startup failures while leaving
request status and content semantics unchanged. OpenCode 2 compatibility uses
plain ACP startup and checks model availability without creating a session or
sending a prompt. Runtime 5.1.0 adds Gemini architecture and code generation.
Claude supports conceptual architecture, document extraction, reasoning, and
intent. Target Claude explicitly to request it for these actions.

When both CLI generations are installed, put the OpenCode 2 executable first on the PATH of the host that launches the plugin. From that environment, `opencode --version` should report 2.x and `opencode models --standalone` should list the available models.

Release preparation requires a version-bound project-estimation handoff.
The cost estimator identifies unpriced models and unknown quotas explicitly.

This README records the package contract. Current publication, installation,
and host-session evidence belongs in the repository README and architecture
handbook; installation, readiness, and provider availability are separate
observations.

The 7.0.8 source raises a request's effort to the lowest class an action admits
and reports the adjustment; an unsupported explicitly named provider reports
a distinct, stable reason. It also repairs a small class of request-construction
mistakes before dispatch, including binding an unbound read-only repository
action to the caller's own repository or a named linked worktree of it. Each
repair is reported; a request naming only some other directory is rejected
before dispatch.

The 7.0.7 source preserves canonical native HOME and SSH context, bounded
recovery, and optional native model observations with their scope. Reviewer
selection compares every contributing author family; response-scoped evidence
is required for independent approval. Corrected read-only work is limited to
one correction total per original request, including descendants, and cannot
replay ambiguous mutations.

The 7.0.6 content update corrects reviewer-independence instructions: the caller
establishes the primary and artifact-author families, checks an eligible
reviewer before dispatch, and verifies observed lineage before accepting
independent evidence. Routing does not perform that check. Version 7.0.6 is
published; the dated status snapshot records verified installed bytes and
provider-free planning separately from fresh host-session loading or inference.

The 7.0.5 release restored migration-doctor reports for this descriptor
and retains bounded opaque native output when final-answer extraction finds no
text, including bytes observed during completion and cleanup. Native execution
status remains separate from retained content, which the caller interprets.
The dated status snapshot records host verification and the explicit Claude
subscription/live-qualification deferral for that release and the later
7.0.6 task's observed subscription-access denial.

General users should start with the public
[architecture handbook](../../docs/architecture/README.md) and
[lifecycle guide](../../docs/architecture/lifecycle-and-operations.md).

## Skills

The package ships 52 generated skills. Their `SKILL.md` files are the
authoritative invocation contracts; the
[capability map](../../docs/architecture/capabilities-and-workflows.md) groups
them by user outcome.

```text
agent-readiness              agent-runtime-status       ai-writing-auditor
architect                    architecture-review        autonomy-readiness
brainstorm                   chain                      chain-configurator
code-review                  compose-skills             context
data-engineer                debate                     decision-map
delegate                     dev-delegate               elixir-engineer
eval-engineer                go-engineer                governance-review
hallucination-investigator   incident-responder         intent-check
knowledge-compile            kubernetes-specialist      learning-loop
llm-architect                logic-check                merge-resolve
migration-doctor             mlops-engineer             orchestrate
postgres-engineer            project-estimation         project-knowledge
prompt-regression-tester     prototype                  qa-verify
red-team                     route                      rust-engineer
second-opinion               simulate-user              sql-engineer
sre-engineer                 teamwork                   terraform-engineer
ui-to-code                   untrusted-audit            visual-review
worker
```

## Routing request

Send one EOF-delimited JSON object on stdin to:

```text
python3 "<plugin-root>/coordinator.py"
```

The shim reads one bounded object, loads the plugin-relative runtime client,
passes the object through once, and writes one canonical JSON result. It adds
no provider command, semantic schema, verdict parser, retry, replay, fallback,
receipt, or authority claim.

Before that single pass, the shim repairs request-construction mistakes that
would otherwise fail before any provider starts, and lists each repair in the
result's `repairs` field. It fills the installed wire digest, `request_id`,
`depends_on`, `max_parallel`, and omitted quality/effort (`standard`); reads
common aliases (`action`, `prompt`, `target_agent`, `timeout_ms`, `cwd`) and
synonyms (`high` effort is `maximum`); resolves a unique action prefix such as
`review`; clamps an over-limit deadline; and accepts one Markdown-fenced JSON
object. A read-only repository action without a working directory is bound to
the caller's repository, or to one linked worktree of it that the payload
names. Payload text never selects any other directory: if it names files
outside the caller's repository, or the caller is not in a repository, the
request is rejected before dispatch and asks for `native_restrictions.cwd`. A
supplied directory's device and inode are read at dispatch. Code-generation
actions are never bound to a caller repository, and a named target is
normalized but never dropped or replaced. Unknown fields are ignored and
reported. The signed runtime separately raises effort that is below an
action's descriptor floor to the lowest admitted class before launch. Caller-owned bounded fresh-review, when permitted
for read-only review or governance, is a separate routing request documented in
Public repository governance and those generated skills; the shim still passes
each request through once.

The client uses the OS account's canonical `HOME`, keeps native configuration
locations and SSH session markers, and places only request artifacts in its
temporary directory. It does not copy login profiles or manage provider
credentials. When a native CLI works in a terminal but a managed call fails,
compare the host and native session before treating the result as provider
unavailability. Existing task authorization persists across tool steps within
its approved scope.

The request shape is signed in `runtime-manifest.json`. This Python example
constructs a repository review from current values. Save it as `caller.py` and
run `python3 caller.py <plugin-root> <review-repository> <prompt-file>`:

```python
import json
from pathlib import Path
import subprocess
import sys
import uuid

plugin = Path(sys.argv[1]).resolve(strict=True)
repository = Path(sys.argv[2]).resolve(strict=True)
prompt = Path(sys.argv[3]).read_text(encoding="utf-8")
manifest = json.loads((plugin / "runtime-manifest.json").read_text())
identity = repository.stat()
request = {
    "wire_contract_sha256": manifest["wire_contract_sha256"],
    "request_id": str(uuid.uuid4()),
    "quality_profile": "frontier",
    "effort_class": "maximum",
    "max_parallel": 1,
    "dispatch_requested": True,
    "work_units": [{
        "id": "review",
        "capability": "review.repository",
        "depends_on": [],
        "payload": prompt,
        "native_restrictions": {
            "cwd": str(repository),
            "cwd_device": identity.st_dev,
            "cwd_inode": identity.st_ino,
        },
    }],
}
completed = subprocess.run(
    [sys.executable, str(plugin / "coordinator.py")],
    input=json.dumps(request, ensure_ascii=False, allow_nan=False).encode("utf-8"),
    stdout=subprocess.PIPE,
    stderr=subprocess.PIPE,
)
sys.stdout.buffer.write(completed.stdout)
sys.stderr.buffer.write(completed.stderr)
raise SystemExit(completed.returncode)
```

**Host sandbox composition.** A native provider's command sandbox may not
initialize beneath the caller's macOS sandbox, even when file reads work. Once
that host constraint is established, use the host's approved per-command
execution for the normal coordinator so the provider can apply its own sandbox.
Preserve native sandboxing, permission decisions, and ordinary capabilities.
This is a caller invocation requirement, not a provider failure or permission
bypass. If host approval is unavailable, stop the dependent work. Do not change
global permissions, disable the native sandbox, or automatically retry a
consumed attempt under a different execution mode. Verify native shell
capability with a fresh authorized task; a successful file read alone is
insufficient.

`subprocess.run(input=...)` closes stdin after the JSON and uses pipes rather
than a PTY. It preserves the full response without shell interpolation or an
outer timeout. Adapt the logical action and workload to the task; omit native
cwd restrictions for document-only work. For code generation, pass a disposable
copy rather than the canonical repository and retain the patch before cleanup.
Honor an operator-named provider with `explicit_target`. For an authorized
independent review or governance task without an operator-named provider, use
that same field to bind the caller-verified reviewer distinct from the primary. Carry the same target into planning and
live dispatch; untargeted planning does not bind a later live request. Target
unavailability is reported without silent substitution or replay. Ordinary
advisory calls otherwise use normal economic routing. Configuration may
identify a candidate; target binding does not prove independence. Verify
returned response-scoped native evidence before accepting independent approval.
Missing evidence keeps useful advisory content and does not imply a provider
outage.

Required common fields
are `wire_contract_sha256`, `request_id`, `quality_profile`, `effort_class`,
`max_parallel`, `dispatch_requested`, and one or more `work_units`.
`deadline_ms`, `budget_limit`, and `latency_value` are optional bounded routing
inputs. A work unit requires `id`, descriptor-admitted `capability`, and
`depends_on`, and exactly one of `payload` or `payload_ref`. Live dispatch
requires a materialized `payload`. A work unit can include `explicit_target`,
`native_restrictions` and size estimates. A named target can also take `model`
as an opaque catalog ID or exact label from its plan.

For example, set `dispatch_requested` to `false` and include this work unit
to plan a Gemini repository architecture review from a checkout:

```json
{"id":"design","capability":"architecture.repository","explicit_target":"gemini","depends_on":[],"payload":"Review the module boundaries and identify one maintainability risk."}
```

Read the targeted planning decision's `model_selection` for eligible native
IDs and labels, the recommendation and the public fields that support it. If a
selection is missing, ambiguous or unavailable, the decision reports its
`unmet_preconditions`. Planning and live dispatch use the same selection rule.
The runtime rechecks native availability at dispatch. A model-selection stop
marked `provider_attempted: false` consumes zero provider attempts. Correcting
the selection preserves the caller's bounded fresh-review allowance.

A targeted Gemini architecture or governance request can omit `gemini_model`.
Use `model` with `explicit_target` to choose explicitly. Existing callers can
still use `gemini_model` on Gemini work units that accept it. The runtime
checks explicit and host-recorded choices against the role
and generation required for the task. General and frontend Gemini code
generation use the Orchestrator role and a disposable checkout.

For review, architecture and governance, the selector considers the newest
eligible generation of the requested capability class, using published model
metadata and the host's native inventory. A current preview can qualify.
Set `require_stable` to stop when the current generation has no eligible
stable model. The optional public aggregate can supply missing metadata on
subscription-only hosts. Set `AGENT_COLLAB_MODEL_METADATA_FIRST_PARTY_ONLY=1`
to use only the provider's own evidence. The decision records the source
of its recommendation. Independent review still requires model evidence from the
returned response.

To enable authenticated first-party catalog lookups, have the host's approved
secret manager supply the appropriate optional binding in the coordinator's
environment. The signed catalog reader uses it for model metadata only.
Keep credential values in the host's secret manager.

- `AGENT_COLLAB_MODEL_METADATA_GOOGLE_API_KEY`
- `AGENT_COLLAB_MODEL_METADATA_ANTHROPIC_API_KEY`
- `AGENT_COLLAB_MODEL_METADATA_OPENAI_API_KEY`
- `AGENT_COLLAB_MODEL_METADATA_XAI_API_KEY`

To save a choice for a role, use `~/.agent-collab/model-selection.json` on the
host. Key each selection by logical agent and the part of the capability before
the dot. An explicit work-unit choice takes precedence. This example sets a host preference.

```json
{"require_stable":true,"selections":{"gemini":{"architecture":"<catalog ID or exact label>"}}}
```

By default the runtime applies supported model selections. To compare a
recommendation with a native default, add `"record_only":["codex","claude","grok"]`
to the host settings, listing only the agents you want to compare. For ordinary
work, comparison leaves the launch model and effort unset. Protected work
stops before sending a prompt if the default is unknown or differs from the
selection. On a match, Codex and Grok verify the native thread or session
before the prompt. Protected Claude comparison reports
`record_only_default_unverifiable` because its print entry point cannot verify
the model before a turn.

**If catalog validation fails, the last successfully validated listing can be
used at any age.** The decision's `model_selection.warning` explains the
refresh failure. Within `model_selection`, `source` identifies how the model
was chosen and `metadata_source` identifies the catalog that supplied its
metadata. `validated_at` and `age_seconds` describe that catalog's last
successful validation. A failed refresh preserves that timestamp. The terminal record collects these warnings in
`model_selection_warnings`, and the coordinator prints them to stderr.
Callers must show the warning to the operator alongside the selected model
and outcome, including when dispatch succeeds. The listing may have missed a
newer release. A first lookup with no usable history reports missing evidence.

Use one work unit per independently useful deliverable and `depends_on` only
for actual ordering. Choose quality and effort for the work, and supply
`context_size_estimate` / `output_size_estimate` in tokens when known.
Omitting `deadline_ms` uses the runtime's default bound. The coordinator
instead applies a 30-minute inactivity default when a dispatched,
maximum-effort request explicitly targets Gemini, because Gemini can reason
quietly for minutes between progress events: across 966 successful native
Gemini conversations the longest model step was 1,130 seconds. `deadline_ms`
covers the whole envelope, so other units in the same request share it. An
explicit value is always used as given. When a Gemini run fails or times out,
its `agy_failure_observation` diagnostic names the retained output's
`content_source`: `native_answer`, `raw_stdout` (native status, tool and usage
records, not answer text) or `none`. Production provider
work uses `admitted_progress_inactivity` for every listed logical action, so
admitted progress renews the inactivity lease and active work is not killed by
a strict elapsed timer. The client uses the full caller-selected interval to
receive output. The native runtime's shorter interval leaves time to deliver
its terminal record. Homogeneous `total_deadline` requests remain supported
only as an explicit descriptor-compatibility mode; mixed timeout-mode envelopes
are rejected before launch because one process cannot combine lifecycle
contracts. Startup and cleanup remain bounded, and partial output is retained
when a process later times out. Do not place a shorter fixed deadline around
the caller: it would terminate healthy progressing work.

Set `dispatch_requested=false` for a planning-only routing decision and `true`
for live dispatch. One selected work unit is never automatically replayed,
retried, or failed over after provider access.
Planning reports route eligibility, not model identity, live availability, or
authentication.

The 12 logical actions are:

```text
architecture.conceptual
architecture.repository
codegen.repository
context.documents.extract
context.documents.intent
context.documents.reason
context.repository.extract
context.repository.reason
frontend_codegen.repository
frontend_review.repository
governance.repository
review.repository
```

## Direct runtime boundary

The package source targets one schema-4 manifest with wire schema 13, runtime
protocol 5, native contract 4, and provider runtime `5.2.2`. The final manifest binds the
canonical wire digest and one signed/notarized standalone bundle for each
supported macOS architecture (`arm64` and `x86_64`).

The public client verifies fixed plugin-relative paths, exact bundle membership
and digests, thin architecture, minimum macOS, hardened Developer ID identity,
team, and secure timestamp before launch. The release gate verifies
notarization. Each request runs in a new process group with bounded stdin,
stdout, stderr, deadline, TERM/KILL/reap, and private temporary-directory
cleanup. There is no daemon, broker, socket, installed runtime copy, provider
fallback, or automatic whole-request replay.

The client preserves configured native CLI login, configuration, and catalog
locations so the packaged caller can use the same local profile as the normal
CLI. It continues to exclude credential values and inline provider
configuration, does not enable API-key fallback, and does not establish that a
profile is authenticated or available.

The runtime returns newline-delimited routing records. Content records carry an
explicit final or bounded recovered deltas. Terminal planning and provider
diagnostics may also be present. The public client preserves every decoded
object and excludes only malformed bytes, reporting that exclusion separately.
A nonzero process exit, missing terminal record, absent receipt, or malformed
diagnostic does not discard already observed content.

## Results and authority

The public result has a bounded status, decoded `result` records, manifest and
artifact digests, optional provenance, and a diagnostic error string. Status
describes transport execution; it never judges provider prose.
`client_error` identifies a failure in local invocation or transport. It does
not establish provider availability or authentication, and a failure after
dispatch may have consumed the attempt. Preserve native evidence and each
work unit's `execution_status` separately from retained content. Do not turn
a local setup, caller, or protocol error into a provider-wide health verdict.

The runtime does not require or interpret JSON inside provider content, verdict
fields, aliases, keywords, confidence, findings shape, prose style, terminal
wrappers, tool names, model/CLI/version fingerprints, receipts, telemetry, or
diagnostic consistency. It never emits `invalid_final` solely because of
content shape or uncertainty.

The calling agent preserves the full raw response and uses ordinary reasoning
to deduce the best-supported operative result. It never synthesizes approval,
authority, a receipt, patch bytes, or cleanup from process exit. For repository
work the caller owns the canonical checkout or disposable copy, exact-head
readback, path and effect verification, patch capture where applicable, and
cleanup. Positively proven harmful effects or source failures remain separate
operational findings; they do not erase provider content.

## Context and private patches

Document context places bounded document text in the work unit's opaque
payload. Repository context and review run from a caller-controlled checkout
whose identity the caller records and rechecks.

For `codegen.repository` and `frontend_codegen.repository`, the caller creates
a disposable repository copy, supplies that directory as the native cwd,
captures a binary-safe diff after the attempt, verifies the source head and
changed paths, and removes the copy. The provider never receives the caller's
writable checkout, and the runtime does not fabricate a patch artifact.

## Status and migration

Run the provider-free doctor:

```text
python3 "<plugin-root>/migration_doctor.py" --json
```

It reports installed and cached legacy observations plus manifest state without
invoking a provider or mutating the host. No daemon installation or runtime
setup step exists.

## Local project tools

Two skills bundle deterministic, offline CLIs:

```text
python3 "<plugin-root>/knowledge_tool.py" --help
python3 "<plugin-root>/learning_ledger.py" --help
```

Both write only within the user-chosen root, make no network calls, and launch
no provider process.

## Project estimation

`project_estimation.py` is a deterministic, stdlib-only helper for the
`project-estimation` skill. Its governed bootstrap data is descriptive and
independent of provider routing. Full semantics are in the
[project-estimation architecture](../../docs/architecture/project-estimation.md).

## Distribution boundary

The public repository contains policy, skills, client behavior, schemas, and
release checks. Native provider implementation, build credentials, signing,
and notarization remain private. Public releases import only final signed
standalone bundles, the generated manifest, and required license evidence.
Never hand-edit a runtime binary or generated manifest.

## Engineering-process skills and license

`decision-map`, `prototype`, and `architecture-review` include material derived
from the MIT-licensed `mattpocock/skills` repository. `code-review`,
`orchestrate`, and `teamwork` preserve the separately documented MIT-derived
portions. Exact provenance is recorded in
[docs/third-party-skill-provenance.md](../../docs/third-party-skill-provenance.md).

## License

This package uses the unmodified [PolyForm Strict License 1.0.0](LICENSE), with
the documented MIT-derived portions remaining MIT-licensed. Commercial use of
the PolyForm-licensed material requires separate written approval administered
by Osumi Consulting LLC. See [NOTICE](NOTICE) and
[COMMERCIAL-LICENSING.md](COMMERCIAL-LICENSING.md).
