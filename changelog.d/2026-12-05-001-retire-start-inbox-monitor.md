### agent-collab 8.0.0

Removed:

- **Breaking:** removed the `start-inbox-monitor` skill. The file-based inter-agent inbox it armed a monitor for has been retired; coordination between agents now happens through GitHub pull request and issue comments (any agent email addresses are a host setup, not part of this package). The package now ships 52 generated skills. Hosts that still invoke `start-inbox-monitor` should drop that step; there is no replacement monitor.
- `scripts/merge-and-tag.py` no longer sends a post-merge inter-agent inbox notification; `--no-notify` is still accepted and does nothing.

Changed:

- The project-estimation maintenance receipt is refreshed and bound to 8.0.0. Pricing coverage is complete again: OpenAI GPT-5.6 Sol now uses its current official prices after the promotional rate ended, and the xAI source follows its documentation's move to `docs.grok.com`. The 2026-10-19 calibration is carried forward unchanged, and numeric quotas remain unknown.
