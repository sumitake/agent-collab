---
name: architect
version: {{ skill_version }}
description: Request read-only architecture consultation for codebase analysis, system design, implementation planning, decomposition, or long-horizon strategy. Use when the user says "ask the architect," "have Grok design this," "architecture consultation," "plan this implementation," or "/{{ package_name }}:architect." Also offer this before a substantial multi-system implementation where an additional architecture pass can reduce rework.
---

# Architecture consultation

Use `architecture.repository` for repository-aware analysis and
`architecture.conceptual` only for genuinely conceptual consultation. A
repository consultation runs from a caller-controlled checkout at the exact
expected source head. The caller records and rechecks that identity; path or
telemetry output from the provider is diagnostic only. A response whose source
identity cannot be positively established remains useful advisory content but
is not repository authority.

Resolve the plugin root, read `<plugin-root>/README.md`, and submit one bounded
work unit through the routing runtime. Set `explicit_target` only when the user
explicitly names one. Do not construct provider commands or transport actions.
Use `quality_profile="frontier"` and `effort_class="maximum"` for substantial
architecture work. A targeted plan exposes eligible models, the recommendation
and its basis in the decision's `model_selection`. Check `unmet_preconditions`
before dispatch. Gemini selects automatically when it has a unique qualified
choice. Include any stale-catalog warning with the advice shown to the operator,
even when the consultation succeeds.

Ask for the recommended architecture, invariants and threat boundaries,
dependency-ordered implementation units, verification plan, and unresolved
assumptions. Preserve every nonempty raw or recovered response and interpret it
with ordinary model reasoning; provider formatting and optional diagnostics do
not gate the advice. The primary owns edits, tests, integration, commits,
merge/release/deploy, and secrets.

## Delivery estimate checkpoint

When producing a formal implementation design or plan, after scope, completion
boundary, phases, dependencies, and gates are concrete and before final
presentation, invoke `project-estimation` once for the artifact scope. Attach
its compact `Delivery estimate` as `design_provisional` or
`implementation_plan`; attach typed `estimate_unavailable` if no defensible
range exists. A typed cost such as `unavailable_no_token_prior` must remain
visible; it must not become zero or a workflow failure. On an unsupported host,
use explicit invocation and state that
the automatic checkpoint is unavailable rather than claiming it ran.
