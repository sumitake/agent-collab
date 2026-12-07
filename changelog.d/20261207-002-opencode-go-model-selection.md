### agent-collab 8.0.1

Fixed:

- OpenCode Go reviews run again. Signed provider runtime 5.2.1 selects, for each OpenCode lineage (Moonshot, Zhipu, Alibaba and DeepSeek), the newest model OpenCode Go serves; 8.0.0 stopped those requests before dispatch with `current_model_unavailable`. Each lineage's public catalog listing now supplies admission, ranking and readiness evidence, and dispatch checks the model that planning chose against the live session. The runtime no longer reads the model list OpenCode 2.x stopped writing, except under an explicit first-party-only policy. With aggregate metadata enabled, a cached catalog record that predates this release refreshes once on the first planning request.

Changed:

- Carrier matrix: only the OpenCode carrier's model selection and readiness evidence changed. The Claude, Codex, Gemini and Grok carriers are rebuilt into the new signed bundles without behavior changes. The wire contract (schema 13, digest unchanged), runtime protocol 5, native contract 4 and manifest schema 4 are unchanged. Both macOS architecture bundles are rebuilt, signed and notarized.
- The project-estimation maintenance receipt is refreshed and bound to 8.0.1.
