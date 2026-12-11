### Fixed

- Maximum-effort Gemini reviews no longer depend on a guessed inactivity limit. When a dispatched request explicitly targets Gemini at maximum effort and sets no `deadline_ms`, the coordinator applies a 30-minute inactivity default and lists it in `repairs`. The value comes from quiet gaps measured in 966 successful native Gemini conversations, the longest 1,130 seconds. An explicit value is always used as given, and other requests keep the existing default.
- A timed-out Gemini review whose retained output held only native status, tool and usage records is no longer indistinguishable from one with partial answer text. The failure diagnostic now names `content_source` (`native_answer`, `raw_stdout` or `none`); bytes, execution status and content labels are unchanged. Requires provider runtime 5.2.3, shipped in the same release.

Addressed: #265
