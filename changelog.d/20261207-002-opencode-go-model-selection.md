### agent-collab 8.0.2

Fixed:

- OpenCode Go reviews run again. Signed provider runtime 5.2.2 selects, for each OpenCode lineage (Moonshot, Zhipu, Alibaba and DeepSeek), the newest model OpenCode Go serves; 8.0.0 stopped those requests before dispatch with `current_model_unavailable`. Each lineage's public catalog listing now supplies admission, ranking and readiness evidence, and dispatch checks the model that planning chose against the live session. The runtime no longer reads the model list OpenCode 2.x stopped writing, except under an explicit first-party-only policy. With aggregate metadata enabled, a cached catalog record that predates this release refreshes once on the first planning request.
- Concurrent OpenCode plans on a cold cache no longer report the model list as unavailable. OpenCode's own first start fails for all but one of several simultaneous launches; the runtime now starts the read-only model list again, at most three launches within one 15-second window, and only after a launch that exited with an error, printed nothing and was fully cleaned up. Inventory stops now carry a typed reason that appears in `model_selection.diagnostics`.

Changed:

- Carrier matrix: only the OpenCode carrier's model selection, inventory launch and readiness evidence changed. The Claude, Codex, Gemini and Grok carriers are rebuilt into the new signed bundles without behavior changes. The wire contract (schema 13, digest unchanged), runtime protocol 5, native contract 4 and manifest schema 4 are unchanged. Both macOS architecture bundles are rebuilt, signed and notarized.
- The project-estimation maintenance receipt is refreshed and bound to 8.0.2.
- Version 8.0.1 was merged to the source but never tagged or published; 8.0.2 is the first release carrying these fixes.
