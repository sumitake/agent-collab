### agent-collab 7.2.0

- Show eligible models and selection evidence in targeted plans and automatically
  select a qualified model for dispatch. A pre-inference model-selection stop
  preserves the review correction allowance.
- Keep a previously validated catalog available at any age when validation
  fails. Surface its source, age, last validation time and failure to the
  caller and operator, including on successful work.
- The `red-team` skill now reviews security controls in supplied code and
  tests, with source-backed mitigations and safe regression assertions.

- Wire schema 13 adds a per-work-unit model choice for Gemini, Claude, Codex,
  Grok and the supported OpenCode lineages. Native catalogs determine which
  models a host can launch. Gemini code generation uses its Orchestrator role.
- A native ACP prompt rejection now preserves the failure and its single
  consumed attempt on OpenCode and Grok.

Addresses #250 and #251.
