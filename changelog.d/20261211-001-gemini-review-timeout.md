### agent-collab 8.0.3

Fixed:

- Maximum-effort Gemini reviews no longer depend on a guessed inactivity limit. When a dispatched request explicitly targets Gemini at maximum effort and sets no `deadline_ms` (or sets it to null), the coordinator applies a 30-minute inactivity default and lists it in `repairs`. The value comes from quiet gaps measured in 966 successful native Gemini conversations, the longest 1,130 seconds. An explicit value is always used as given, and other requests keep the existing default.
- A timed-out Gemini review whose retained output held only native status, tool and usage records is no longer indistinguishable from one with partial answer text. Signed provider runtime 5.2.3 adds `content_source` (`native_answer`, `raw_stdout` or `none`) to the Gemini failure observation; bytes, execution status and content labels are unchanged.

Changed:

- Carrier matrix: only the Gemini carrier's failure diagnostic changed. The Claude, Codex, Grok and OpenCode carriers are rebuilt into the new signed bundles without behavior changes. The wire contract (schema 13, digest unchanged), runtime protocol 5, native contract 4 and manifest schema 4 are unchanged. Both macOS architecture bundles are rebuilt, signed and notarized.
- The project-estimation maintenance receipt is bound to 8.0.3.

Addressed: #265
