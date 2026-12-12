# Status and evidence

< [Architecture handbook index](README.md)

This page prevents five different facts from being collapsed into one word:
repository version, signed tag, GitHub release, installed package, and active
runtime. Each has a different evidence source.

## Evidence planes

| Plane | What it can prove | What it cannot prove |
| --- | --- | --- |
| Repository source | Current files, manifests, generated skills, tests, and repository-only artifacts at a named commit. | That a package was published, installed, selected, or usable on a host. |
| Signed tag | A signed annotated reference and the exact commit it identifies. | That a GitHub release exists, its assets are correct, or a host installed it. |
| GitHub release | Published release metadata and attached evidence for one tag. | That every marketplace or host has updated, or that a route is ready. |
| Package installation | The package/version selected by one host's plugin manager. | That a native route passed readiness or that another host has the same version. |
| Runtime readiness | Provider-free evidence that the selected package and managed boundary are callable for the reported contracts. | A guarantee that provider authentication, quota, or a future request will succeed. |
| Invocation result | The typed outcome of one bounded request. | General availability, permission to retry with wider authority, or merge approval. |

## Current snapshot — v8.0.3

The signed annotated v8.0.3 tag object `5e5d50916a82973c6355b8fd1754b5f50d3f44a3` identifies public commit `e068fa3219899ef6844b271f90bc303a5c419fe7`.
GitHub published the release at 2026-12-11T23:58:29Z. The archive matched its
checksum file and an independent rebuild from the signed tag, byte for byte.
[`v8.0.3` release](https://github.com/sumitake/agent-collab/releases/tag/v8.0.3)
· [Release review](https://github.com/sumitake/agent-collab/pull/267)
· [Changelog](https://github.com/sumitake/agent-collab/pull/268)

| Asset | SHA-256 |
| --- | --- |
| `agent-collab-v8.0.3.spdx.json` | `ba51a290d318c847eb090375249bd1c2259ab99882b53d03eee9c9a4a519a560` |
| `agent-collab.v8.0.3.plugin` | `569b586ecf998435b63a8ccde976da05e6ed37b4b041b5459a9ca6102708a699` |
| `agent-collab.v8.0.3.plugin.sha256` | `1a0a8e1315f6f8518963bff745486cc7b17aac757668cc5d90c6c49352dc2dc9` |

8.0.3 fixes Gemini reviews that depended on a guessed inactivity limit
([#265](https://github.com/sumitake/agent-collab/issues/265)). When a
dispatched, maximum-effort request explicitly targets Gemini and sets no
`deadline_ms`, the coordinator applies a 30-minute inactivity default and lists
it in `repairs`. Signed runtime 5.2.3 adds `content_source` (`native_answer`,
`raw_stdout` or `none`) to the Gemini failure observation, so a timeout whose
retained output is native records is no longer read as partial answer text.
Wire schema 13, protocol 5, native contract 4 and manifest schema 4 are
unchanged, and `verify_runtime_release.py` confirmed the signed, notarized
bundles for both macOS architectures before tagging. The project-estimation
receipt is refreshed and bound to 8.0.3. All 277 public unit tests and 461
script tests passed.

**Qualification before publication.** From the staged package, Claude
extraction, Gemini architecture (whose request listed the new 30-minute
repair), Grok architecture and OpenCode Alibaba review returned their fixture
values on Apple Silicon. The Intel bundle passed its native CI smoke and one
Grok architecture canary under Rosetta. Codex review stopped before dispatch
with `current_model_unavailable`, and OpenCode Moonshot, Zhipu and DeepSeek
returned OpenCode internal error -32603; both conditions reproduced on the
installed 8.0.2 at the same time, and neither carrier changed in this release.

**Activation.** All 183 released files matched the Claude Code, Codex,
Antigravity and Grok installations on Apple Silicon. Claude Code picked up
8.0.3 through marketplace auto-update; Codex upgraded its marketplace and added
the plugin. Antigravity was installed from the verified package directory.
Grok was uninstalled with its data kept and installed again at the signed tag;
its registry records `v8.0.3` and the tagged commit. The native Intel host was
not reachable from the maintainer's network during this activation.

| Check | Result |
| --- | --- |
| Provider-free doctor | Every installation reported routing ready for 12 actions, the available native runtime and no legacy packages. |
| Packaged Grok qualifier | Qualified from the installed Claude Code package, with both fixture reads verified and cleanup confirmed. |
| Native execution | Claude extraction, Gemini architecture and Grok architecture returned their fixture values with cleanup confirmed. The Gemini request listed the 30-minute repair. |
| Not qualified this cycle | Codex review (`current_model_unavailable` before dispatch) and OpenCode review on all four lineages (internal error -32603 after dispatch). Both reproduced on 8.0.2 and are provider-side. |

These installation, readiness and invocation results were observed on the
maintainer's machines and are kept in maintainer-held records that this
repository does not publish. They are maintainer attestations in the package
installation, runtime readiness and invocation result
[evidence planes](#evidence-planes). Anyone can independently verify the
signed tag, the release assets and their rebuild from the tag.

### v8.0.3 closeout determinations

| Surface | Determination |
| --- | --- |
| Root README and release evidence | Updated to the published 8.0.3 release, its assets, installations and checks. |
| Handbook index, lifecycle, capabilities, repository and release, project estimation | Updated release references and the estimator receipt date. |
| Claude participation, migration guide | Verified current at 8.0.3 (runtime 5.2.3 named in the release). |
| Package README, generated skills, signed bundles and compiled changelog | Verified at the signed tag. |

## Historical snapshot — v8.0.2

The signed annotated v8.0.2 tag object `0495066ee6dce91d8b16560cc1be72c1cbc8e7e7` identifies public commit `b3fa4023cb64c62b965ddde1f49b93fa5d2ccb33`.
GitHub published the release at 2026-12-08T04:09:35Z. The archive matched its
checksum file, an independent rebuild from the signed tag, and the package
used for staged qualification, byte for byte.
[`v8.0.2` release](https://github.com/sumitake/agent-collab/releases/tag/v8.0.2)
· [Release review](https://github.com/sumitake/agent-collab/pull/262)
· [Changelog](https://github.com/sumitake/agent-collab/pull/263)

| Asset | SHA-256 |
| --- | --- |
| `agent-collab-v8.0.2.spdx.json` | `fa293cf12775a4e35d5aa5187648b073838c5ecb4a4c5c9968f8b82694263527` |
| `agent-collab.v8.0.2.plugin` | `7bf094959d36ddba3b8f699b2e3b2c03fa1e9855cc988b738575894721102806` |
| `agent-collab.v8.0.2.plugin.sha256` | `3a40b58cc3321844acbc2191305d0471bd7a8b03b5d49bf6c94a37e6dac6faf8` |

8.0.2 brings OpenCode Go reviews back. Signed runtime 5.2.2 selects the newest
model OpenCode Go serves in the requested quality class for each lineage (Moonshot, Zhipu, Alibaba and
DeepSeek), where 8.0.0 stopped with `current_model_unavailable`. It also
relaunches the read-only model list, at most three times in one 15-second
window, when OpenCode's own first start fails for concurrent plans on cold
state. Wire schema 13, protocol 5, native contract 4 and manifest schema 4 are
unchanged, and `verify_runtime_release.py` confirmed the signed, notarized
bundles for both macOS architectures before tagging. Version 8.0.1 was merged
to the source but never tagged or published. The project-estimation receipt
is refreshed and bound to 8.0.2. All 275 public unit tests and 461 script
tests passed.

**Qualification before publication.** From the staged package, four
concurrent OpenCode reviews (one per lineage) returned their fixture values on
Apple Silicon and on native Intel, as did Codex review on both and Grok and
Gemini architecture and Claude extraction on Apple Silicon. With fresh OpenCode
state, four concurrent plans per round lost no model list in 12 plans on each
architecture; the previous signed runtime lost it in 4 of 8.

**Activation.** All 183 released files matched the Claude Code, Codex,
Antigravity and Grok installations on Apple Silicon and Codex on native Intel.
Claude Code picked up 8.0.2 through marketplace auto-update; Codex on both
architectures upgraded its marketplace and added the plugin. Antigravity was
installed from the verified package directory. Grok was uninstalled with its
data kept and installed again at the signed tag; its registry records `v8.0.2`
and the tagged commit. Package managers add their own metadata alongside
released files, such as the marketplace fragment, which matches its blob at
the tag.

| Check | Result |
| --- | --- |
| Provider-free doctor | Every installation reported routing ready for 12 actions, the available native runtime and no legacy packages. |
| Packaged Grok qualifier | Qualified from each Apple Silicon installation, with both fixture reads verified and cleanup confirmed. |
| OpenCode | One attempt per lineage from the installed packages, run concurrently on Apple Silicon and on native Intel: Moonshot `kimi-k3.1-pro`, Zhipu `glm-5.4`, Alibaba `qwen3.7-plus` and DeepSeek `deepseek-v4-pro` returned their fixture values with cleanup confirmed. |
| Other native execution | Codex review on both architectures, and Grok architecture, Gemini architecture and Claude extraction on Apple Silicon, returned their fixture values with cleanup confirmed. |

These installation, readiness and invocation results were observed on the
maintainer's machines and are kept in maintainer-held records that this
repository does not publish. They are maintainer attestations in the package
installation, runtime readiness and invocation result
[evidence planes](#evidence-planes). Anyone can independently verify the
signed tag, the release assets and their rebuild from the tag.

### v8.0.2 closeout determinations

| Surface | Determination |
| --- | --- |
| Root README and release evidence | Updated to the published 8.0.2 release, its assets, installations and checks. |
| Handbook index, lifecycle, capabilities, repository and release, project estimation | Updated release references and the estimator receipt date. |
| Claude participation, migration guide | Verified current at 8.0.2 (runtime 5.2.2 named in the release). |
| Package README, generated skills, signed bundles and compiled changelog | Verified at the signed tag. |

## Historical snapshot — v8.0.0

The signed annotated v8.0.0 tag object `a1e6a6c70d4e782fa821c6fe0ae24eac41872685` identifies public commit `369498954a7000b8056f42da86aa808996312089`.
GitHub published the release at 2026-12-05T19:01:34Z. The archive matched its
checksum file and an independent rebuild from the signed tag byte for byte.
[`v8.0.0` release](https://github.com/sumitake/agent-collab/releases/tag/v8.0.0)
· [Release review](https://github.com/sumitake/agent-collab/pull/256)

| Asset | SHA-256 |
| --- | --- |
| `agent-collab-v8.0.0.spdx.json` | `17187365379ff83763af637fd800c99888da6aec2abc93acbbff06a13f3e3e32` |
| `agent-collab.v8.0.0.plugin` | `aaef8fa0673240943ff3d5e59ec36a01ed16e4f34a462ce4d4c3c424c6a69479` |
| `agent-collab.v8.0.0.plugin.sha256` | `c7029644e2eae6db9b12ec94242a23ff73cfbd6e0fb05cebc2310b572ab40d9c` |

8.0.0 is a breaking release: the `start-inbox-monitor` skill is removed
because the file-based inter-agent inbox it monitored has been retired, so the
package ships 52 skills. Runtime 5.2.0 is unchanged: the published runtime
manifest is identical to v7.2.0's, and `verify_runtime_release.py` confirmed
the signed, notarized bundles for both macOS architectures before tagging.
The project-estimation receipt is refreshed and bound to 8.0.0, with complete
pricing coverage and the 2026-10-19 calibration carried forward. All 275
public unit tests and 461 script tests passed.

**Publication.** The first release-workflow run stopped at the
reachable-history safety gate because a stale pre-rewrite branch had been
pushed back to the repository. The branch was removed, a fresh clone of the
repository passed the gate, and the re-run of the same immutable tag
published the release. No credential-format material was found in that
branch.

**Activation.** All 183 released files matched the Claude Code, Codex,
Antigravity and Grok installations on Apple Silicon and Codex on native Intel.
Claude Code and Codex picked up 8.0.0 through marketplace auto-update.
Antigravity was installed from the verified package directory. Grok held a
7.2.0 pin, so it was uninstalled with its data kept and installed again at the
signed tag; its registry records `v8.0.0` and the tagged commit. Package
managers add their own metadata alongside released files, such as the
marketplace fragment, which matches its blob at the tag.

| Check | Result |
| --- | --- |
| Provider-free doctor | Every installation reported routing ready for 12 actions, the available native runtime and no legacy packages. |
| Packaged Grok qualifier | Qualified from each Apple Silicon installation, with both fixture reads verified and cleanup confirmed. |
| Native execution | One attempt each from the installed packages: Codex review, Grok architecture, Gemini architecture and Claude extraction on Apple Silicon, and Codex review on native Intel, returned their fixture values with cleanup confirmed. |
| OpenCode | Not exercised. Both OpenCode lineages stopped before dispatch with `current_model_unavailable` on both architectures: model selection found no eligible current model, although the OpenCode CLI lists the newest Moonshot model. No provider attempt was made. The runtime is byte-identical to 7.2.0, so this reflects current model metadata rather than the 8.0.0 package. |

The resolved runtime identities matched the 7.2.0 artifacts for each
architecture. These installation, readiness and invocation results were
observed on the maintainer's machines and are kept in maintainer-held records
that this repository does not publish. They are maintainer attestations in the
package installation, runtime readiness and invocation result
[evidence planes](#evidence-planes). Anyone can independently verify the
signed tag, the release assets and their rebuild from the tag.

### v8.0.0 closeout determinations

| Surface | Determination |
| --- | --- |
| Root README and release evidence | Updated: interim and pending-activation language replaced with the verified installations and checks. |
| Handbook index, capabilities, lifecycle, project estimation, repository and release, migration guide | Verified current at 8.0.0. |
| Claude participation | Verified current; the installed Claude extraction returned its fixture value. |
| Package README, generated skills, signed bundles and compiled changelog | Verified at the signed tag. |

## Historical snapshot — v7.2.0

The signed annotated v7.2.0 tag object `a691d2197d2433f637665aefb86b88248638a8c1` identifies public commit `b3515f51352fb52c7305a98a005071aa6cacde79`.
GitHub published the release at 2026-11-29T06:44:32Z. The archive, checksum
and SPDX document matched an independent rebuild from the tag. The downloaded
archive also matched the package used for staged qualification.
[`v7.2.0` release](https://github.com/sumitake/agent-collab/releases/tag/v7.2.0)
· [Distribution review](https://github.com/sumitake/agent-collab/pull/252)

| Asset | SHA-256 |
| --- | --- |
| `agent-collab-v7.2.0.spdx.json` | `04eab8a4279daaf59196a7f32b62b2221e9cf8c176031e3d7b58f2f033987dcc` |
| `agent-collab.v7.2.0.plugin` | `a1549faa37ff8db3bd426f23024aebd64fd65b24bb516c29525c20c073d2eec7` |
| `agent-collab.v7.2.0.plugin.sha256` | `ada4b3270efb42cec1234dc6cbb92756d9ce5d7042ec85adeb9ccee771a12b69` |

Runtime 5.2.0 ships signed and notarized for both macOS architectures with
wire schema 13. Targeted plans expose eligible models before inference.
An offline regression used a 400-day-old validated record and retained its
original timestamp and warning. All 288 public unit tests and 461 script tests passed.
[Model selection](https://github.com/sumitake/agent-collab/issues/250)
· [Native prompt rejection](https://github.com/sumitake/agent-collab/issues/251)

**Activation.** All 184 released files matched Claude Code, Codex, Antigravity
and Grok on Apple Silicon and Codex on native Intel. A fresh Codex host
loaded 53 enabled skills, including the defensive red-team procedure.
The installed migration doctor reported 12 logical actions. The packaged
Grok qualification read both fixtures and confirmed cleanup with zero real model calls.

Fresh installed requests passed for Gemini architecture, governance and an
Orchestrator repository edit, Claude economical extraction, Codex and
OpenCode repository review, and Grok architecture. The OpenCode Go fixture
also passed on native Intel after installation and under Rosetta before
publication. For installed Orchestrator, the coordinator reported session
configuration. The caller matched the final answer to the native generation
record and independently verified the edit. Claude frontier architecture reached
its quota in staging.

### v7.2.0 closeout determinations

| Surface | Determination |
| --- | --- |
| Root README, handbook index and release evidence | Updated with signed assets, installations and observed execution. |
| Capabilities, lifecycle and Claude participation | Updated selection evidence, prompt failure accounting and the scoped Claude observations. |
| Repository and release, project estimation | Updated the release reference and estimator receipt date. |
| System context and governance | Verified current for routing authority, caller adjudication and contributor eligibility. |
| Package README, generated skills, signed bundles and compiled changelog | Verified at the signed tag. |

## Historical snapshot — v7.1.1

The signed annotated v7.1.1 tag object `9b17b061bfcabf44223170a38922f5978201a85c` identifies public commit `0042d4bb9731e9feed6416ea4465cc3617d13a12`.
GitHub published the release at 2026-11-27T21:45:14Z. All three downloaded
assets matched an independent build from that commit. The published package
also matched the archive tested before publication.
[`v7.1.1` release](https://github.com/sumitake/agent-collab/releases/tag/v7.1.1)
· [Release workflow](https://github.com/sumitake/agent-collab/actions/runs/46071995924)

| Published asset | SHA-256 |
| --- | --- |
| `agent-collab-v7.1.1.spdx.json` | `40e9f6117ea57d7d98a66865507a5e8d9546013157d005772d4d779267238529` |
| `agent-collab.v7.1.1.plugin` | `5fd79279e834cb0eabf2f14851831d1b474f1a05c6b79ba9d6352a5385bdc1b1` |
| `agent-collab.v7.1.1.plugin.sha256` | `637a85fcee2315f732e443f5e3430a14270d371cdacb449d7d057a7e5ae8b2f2` |

The client now uses the full inactivity interval to collect a native final
record, including after progress renews the interval. The two cases that
lost the native timeout on 7.1.0 passed with the fix. A silent process still
timed out with one invocation. The candidate passed 742 tests and contains
the same two notarized runtime 5.1.0 bundles as the previous release.
[Issue #246](https://github.com/sumitake/agent-collab/issues/246)
· [Reviewed fix](https://github.com/sumitake/agent-collab/pull/247)
· [Compiled changelog](https://github.com/sumitake/agent-collab/pull/248)

**Activation.** All 184 released files matched in four Apple Silicon
installations (Claude Code, Codex, Antigravity and Grok) and in Codex on
native Intel. The 14 routing-client tests passed against the installed client
on both architectures. Fresh Gemini repository reviews on Apple Silicon and
OpenCode repository architecture requests on native Intel returned their
fixture values from both staged and installed packages. The installed
provider-free check reported 12 available actions. Existing conversations
can retain a previously loaded skill catalog.

### v7.1.1 closeout determinations

| Surface | Determination |
| --- | --- |
| Root README, handbook index and release evidence | Updated with the signed release, archive and observed installations. |
| Lifecycle and operations | Updated the interpretation of a delivered timeout and an empty timeout. |
| Project estimation, capabilities and release procedure | Updated the version-bound maintenance reference and receipt date. |
| Package README, generated skills and compiled changelog | Verified at the signed tag. |
| System context, governance and Claude participation | Verified current. The dated 7.1.0 Claude qualification applies to the native bundle carried forward. |

## Historical snapshot — v7.1.0

The signed annotated v7.1.0 tag object `c10c6416260e8a556dc2480153eb7deb412bcd98` identifies public commit `214d490e744e8079d93590c93f2ca10ad19f0639`.
The release was published on 2026-11-25 at 04:09:24 UTC. An independent
rebuild from that commit matched all three downloaded assets byte for byte.
[`v7.1.0` release](https://github.com/sumitake/agent-collab/releases/tag/v7.1.0)
· [Release workflow](https://github.com/sumitake/agent-collab/actions/runs/45544463797)

| Asset | Verified SHA-256 |
| --- | --- |
| `agent-collab.v7.1.0.plugin` | `7fbb93d1dc9a6de88982ed814cd0fbc459f1dde5ce80a36498660479b6d6dca5` |
| `agent-collab.v7.1.0.plugin.sha256` | `73c8cdf13ce36b9b6718ff2cdd4b3796f6673ce07948b33c0397afcf26adaea6` |
| `agent-collab-v7.1.0.spdx.json` | `314fcb40a66bb5c0b1009a67d997c63b855c34f78caa1a66c312638f409e6dcb` |

**Signed runtime.** Runtime 5.1.0 ships for macOS ARM64 and Intel with
manifest schema 4, protocol 5, native contract 4 and wire schema 12. The
descriptor covers 12 logical actions. Gemini's frontier and Orchestrator
roles resolve against Agy's current catalog at invocation. The installed
reference documents the logical actions and OpenCode 2 host selection.
[Distribution PR](https://github.com/sumitake/agent-collab/pull/243)
· [Compiled changelog](https://github.com/sumitake/agent-collab/pull/244)

**Staged execution.** Claude and its comparison providers passed nine
matched cases each across three quality levels. Gemini completed 13 cases
covering conceptual and repository architecture, general and frontend
patch generation, and governance. The caller checked the repository reads,
patches and governance response against the fixtures. Signed Intel OpenCode
execution also passed under translation and on native hardware.

**Installed execution.** All 184 release members matched four ARM installations
(Claude Code, Codex, Antigravity and Grok) and the native Intel Codex installation.
Fresh checks returned the expected fixture and dependency for Codex and Grok
repository architecture, Gemini governance and repository review, and native
Intel OpenCode Go architecture. Cleanup and package preservation were verified.
The first installed Claude extraction encountered its native five-hour usage
limit. The matched Claude qualification and subsequent installed observations
are recorded on [issue #162](https://github.com/sumitake/agent-collab/issues/162).
Existing desktop conversations were left running. Their skill catalogs can
refresh when the host reloads.

### v7.1.0 closeout determinations

| Surface | Determination |
| --- | --- |
| Root README, handbook index, lifecycle, repository and release | **Updated** to identify the published version and signed runtime. |
| Status and evidence, Claude participation | **Updated** with signed qualification, installation and bounded invocation results. |
| Project estimation | **Updated** for the 2026-11-25 version-bound receipt, bootstrap calibration and pricing coverage. Numeric quotas remain unknown. |
| Capabilities and workflows | **Updated** the maintenance reference and verified the released action table. |
| System context and governance | **Verified current** against the caller authority and host boundaries. |
| Package README, generated changelog | **Verified current at the signed tag** against the staged contract and compiled release notes. |
| Earlier snapshots and source audit | **Historical** observations retain their dates and release identities. |

## Historical snapshot — v7.0.9

The [`v7.0.9` release](https://github.com/sumitake/agent-collab/releases/tag/v7.0.9)
was published on 2026-10-23 at 06:48:00 UTC. The signed annotated v7.0.9 tag object `b591102eba6f2100c607f38395d1f4e9d14bb612` identifies public commit `404ba2b31421a44749a60f59e3d44f3f867318a6`. The
[exact release workflow](https://github.com/sumitake/agent-collab/actions/runs/39913391573)
succeeded. Independently downloaded assets match the exact-commit canonical
archive, checksum and SPDX metadata; the archive is also byte-identical to the
package qualified before publication.

| Published asset | Verified SHA-256 |
| --- | --- |
| `agent-collab.v7.0.9.plugin` | `87960564a2121d1a51f5215c1b094a3c982c245af6ef9f35b99605e34a432da4` |
| `agent-collab-v7.0.9.spdx.json` | `41bc6a7ab54e87008b103172869ce9a07b67590624a54c74b7c7e3c4ea2cbe4e` |
| `agent-collab.v7.0.9.plugin.sha256` | `3a4c8d5dc30c74d576844a78365159498316f6d23dee5b6cd9e231a8c91f8844` |

| Observation | Status | Interpretation |
| --- | --- | --- |
| Package 7.0.9 contains signed and notarized runtime 5.0.12 for ARM64 and Intel. Manifest schema 4, protocol 5, native contract 4 and wire schema 12 remain unchanged. | verified release identity | OpenCode 2 compatibility and its current metadata-readiness profile are shipped. Readiness proves metadata capability; authentication and inference require live evidence. Optional Agy startup hints do not change status or returned content. |
| Released inventory is 12 logical actions, eight logical agents, two architecture artifacts and 53 generated skills. | verified current inventory | Historical transport/source-pair counts remain historical. |
| All 184 released files match Claude, Codex, Antigravity/Agy and Grok installations on the observed ARM host, and the native Codex-managed installation on an Intel host. All five checks preserve these file contents. | verified installed bytes | Source marketplace metadata and host-generated extras are separately accounted for; no literal whole-tree or filesystem-mode identity is claimed. Grok selects the signed v7.0.9 tag. |
| Provider-free migration and 15-unit routing plans pass from all four ARM roots. The packaged Grok qualifier returns qualified with zero model calls; Intel routing planning also passes. | verified package readiness | This evidence is separate from provider authentication and inference. |
| The pre-publication matrix's 14 ARM cases and one native Intel OpenCode Go case returned substantive correct content and confirmed cleanup. Additional signed Intel execution under Rosetta also succeeded. | accepted staged scope | The ARM harness's final source-purity check originally exited unsuccessfully because of an extra untracked historical manifest. The extra was preserved and adjudicated as outside the fixed load closure; all tracked source and selected runtime bytes were unchanged. The failed wrapper is retained as failed, and no native request was replayed to repair it. |
| Fresh installed checks passed for Claude document intent, Google repository extraction, Codex/Grok repository architecture, and native Intel OpenCode Go repository architecture. | bounded installed native execution verified | Each of five new requests returned its exact fresh fixture value; repository cases also described the dependency correctly. Native cleanup, disposable-fixture removal and all 184 immutable package files were verified. Earlier failed ARM Go or legacy attempts remain unqualified; no credential repair or copy is claimed. |
| The Intel OpenCode Go check uses native OpenCode 2.1.3 and the existing native profile. | verified native Intel compatibility | The observed model name is initial-session configuration, not response-correlated independent governance approval. |
| Claude's sole admitted action is document intent; the fresh installed result succeeds with one observed attempt and zero replays. Current publisher/capability readiness also succeeds without model calls. | installed intent qualified | No other Claude action is admitted. Cleanup is confirmed. The caller requested no tools; the returned telemetry does not independently inventory tool/MCP activity. The retained legacy adapter's stronger tool controls are not attributed to the current carrier. |
| No running desktop session was restarted. | existing-session catalog reload unverified | Installed-path execution does not establish that a conversation already loaded the new skill catalog. |
| Maintenance evidence is freshly receipt-bound to 7.0.9, dated 2026-10-19. | verified bootstrap maintenance | Configured pricing records are covered; unknown models remain unpriced and numeric quotas remain unknown. Bootstrap coverage warnings and the required operator notification remain explicit. |

[PR #235](https://github.com/sumitake/agent-collab/pull/235) contains the
source, qualification and independent exact-head review evidence.
[PR #238](https://github.com/sumitake/agent-collab/pull/238) compiled the
canonical changelog before tagging. The additional automated security review
was excluded from the release wait under the operator's explicit instruction;
its unfinished result is not represented as a clean review. Required CI and
the completed independent exact-head review passed, and both PRs merged
through the ordinary protected path. The changelog-only PR required no new
model review under the documented Tier 1 compiler exception.

### v7.0.9 closeout determinations

| Surface | Determination | Evidence basis |
| --- | --- | --- |
| Root README | **updated** | Published 7.0.9/runtime 5.0.12, exactly one current showcase and bounded installation/qualification facts replace staged wording. |
| Package README | **verified current at the signed tag** | Immutable release-time snapshot; all 184 released package files remain unchanged after publication. |
| Handbook index | **updated** | Current release, runtime and maintenance references identify 7.0.9. |
| System context | **verified current** | Public/private ownership, single-package boundary and caller-owned integration remain unchanged. |
| Capabilities and workflows | **updated** | Published maintenance reference is current; 53 skills, admitted actions and authority limits match the release. |
| Governance and authority | **verified current** | Caller-owned family independence and response-correlated approval remain required where applicable; configuration-only identity does not become approval. |
| Lifecycle and operations | **updated** | Maintenance version is current; supported native installation, pinned Grok replacement and existing-session reload boundaries match observed behavior. |
| Repository and release architecture | **updated** | Published version-bound maintenance is current; release, installed bytes and invocation evidence remain separate. |
| Project estimation | **updated** | Fresh 2026-10-19 receipt is bound to 7.0.9; bootstrap warnings and unknown quotas remain visible. |
| Claude participation | **updated** | Fresh installed document-intent success and current publisher/capability metadata are recorded without widening admission. |
| Status and evidence | **updated** | This exact release and five installed confirmations are current; earlier snapshots and failed attempts remain historical. |
| Generated changelog | **verified current at the signed tag** | Canonical compiled section agrees with the published notes and assets, including previously merged untagged documentation fragments. This closeout adds a new fragment without rewriting generated history. |

## Historical snapshot — v7.0.8

The [`v7.0.8` release](https://github.com/sumitake/agent-collab/releases/tag/v7.0.8) was published on
2026-09-24 at 07:59:58 UTC.
The signed annotated v7.0.8 tag object `40a2185360f9b180d1bcb333b4e8e8ea83212415` identifies public commit `c9035d9c5e5d6e7771d00f740b5178e8f8dadbb9`.
The [exact release workflow](https://github.com/sumitake/agent-collab/actions/runs/35972414711)
succeeded. The released archive was independently rebuilt from the exact
tagged commit in a separate clone and found byte-identical to the downloaded
asset, in addition to the checksum match.

| Published asset | Verified SHA-256 |
| --- | --- |
| `agent-collab.v7.0.8.plugin` | `6590230d69218a6a537988db520af905684cc14b4fd64c0a44e16bbf965fd4b3` |
| `agent-collab-v7.0.8.spdx.json` | `7d8cc8797459d441be159248dde16ca06c8b596455299c0a68c635611e6b810b` |
| `agent-collab.v7.0.8.plugin.sha256` | (contains the archive digest above) |

| Observation | Status | Interpretation |
| --- | --- | --- |
| Package 7.0.8 carries signed and notarized runtime 5.0.9 for macOS ARM64 and Intel. Manifest schema 4, protocol 5, native contract 4 and wire schema 12 remain unchanged. | verified release identity | A request whose effort is below an action's descriptor floor is now raised to the lowest admitted class before route selection instead of failing closed, reported in the optional terminal field `routing_adjustments`. Request-validation and carrier-launch errors carry a constant `detail`; an unsupported explicit target reports `target_agent_unsupported`. The wire digest is unchanged because the terminal record already permitted additional properties. The coordinator also repairs a small class of request-construction mistakes before dispatch (binding an unbound read-only repository action to the caller's own repository, or a linked worktree of it that the request names) and reports each repair in a `repairs` field; a request naming only another directory is rejected before dispatch. |
| The released manifest lists 12 logical actions, eight logical agents and two architecture artifacts; the package has 53 generated skills. | verified current inventory | Historical transport-action/source-pair counts remain historical. |
| All 184 released files match all four primary host installations (Claude, Codex, Antigravity/Agy and Grok). Source `marketplace-fragment.json` also remains unchanged at its exact release-tag Git blob. | verified installed file contents | Installed source-manager marketplace metadata matches the exact release source. Agy-generated host metadata (`plugin.json`) is separately identified. Installed filesystem modes follow the documented client checks; no literal identical-tree claim is made for host-added files. |
| Provider-free planning passed from all four installed roots. The provider-free packaged Grok qualifier returned `qualified` with zero model calls. | verified package readiness and mechanical qualification | These checks do not prove authentication, inference or provider service availability. |
| Before publication, the full staged qualification matrix (12 actions, 5 carriers, maximum effort) returned `qualified: true` with every case content-correct and cleaned up, including a genuine live Claude `context.documents.intent` canary. After install, Codex and Antigravity each returned one qualified `review.repository` canary. | bounded native execution verified for the named cases | Claude's and Grok's `review.repository` first attempts, run under concurrent host load, timed out with zero output; neither attempt's provider-dispatch status is known. Per the runtime's no-replay contract, a distinct qualification is authorized only after a verified correction (not performed here), so a later request cannot resolve that ambiguity or count as qualification evidence -- installed `review.repository` is recorded as unmet for those two hosts this cycle. A separately-run, explicitly-targeted installed Claude `context.documents.intent` canary -- a distinct, unambiguous first attempt -- succeeded. Successful staged evidence is not a substitute for the installed canary. |
| Claude package installation succeeded; managed inference (`context.documents.intent`, Claude's sole admitted action) was qualified both in the staged matrix and by a separately-run, explicitly-targeted installed canary. | installed; inference qualified in staging and installed | The installed canary returned `selected_logical_agent: claude`, `native_model_identity.model: claude-opus-5-5`, `execution_status: ok`, confirmed cleanup, and a correct fixture-marker answer. No other Claude action is admitted. |
| No existing desktop session was restarted for the update. | fresh-session skill loading unverified | Package installation and execution from its installed path do not establish the skill catalog already loaded by a running conversation. |
| Maintenance is bound to 7.0.8 with a freshly-generated (not carried-forward) receipt dated 2026-09-24. | verified fresh bootstrap maintenance | Calibration state remains `bootstrap`, not `promoted`. All four configured pricing providers resolved; exact numeric quota contracts remain unavailable for all four, and the receipt-bound operator notification fired accordingly. Unknown quotas remain unknown. |

The evidence supports publication and the recorded installations, with the explicit limits above. This record does not claim all-carrier qualification beyond what is listed or authorize replay of any consumed attempt. Later repository documentation does not rewrite the tagged release artifact. [PR #222](https://github.com/sumitake/agent-collab/pull/222) contains the distribution's review and validation evidence. [PR #223](https://github.com/sumitake/agent-collab/pull/223) compiled the canonical changelog before the signed release. The closeout adds its own fragment without changing that signed history.

### v7.0.8 closeout determinations

| Surface | Determination | Evidence basis |
| --- | --- | --- |
| Root README | **updated** | Published 7.0.8/runtime 5.0.9, one current showcase, and scoped installed qualification match the release evidence. Current postpublication facts belong here and in the handbook. |
| Package README | **verified current at the signed tag** | The package README remains the immutable release-time snapshot. Later repository documentation does not rewrite the tagged release artifact. All 184 released package files plus source `marketplace-fragment.json` remain unchanged. |
| Handbook index | **updated** | Current release and maintenance links identify 7.0.8. |
| System context | **verified current** | Package ownership, public/private boundaries, caller integration and all-author identity checks match the released source. |
| Capabilities and workflows | **verified current** | Maintenance version is current; the 53-skill map, authority limits and caller-owned independence procedure remain valid. |
| Governance and authority | **verified current** | Candidate selection remains separate from response-correlated approval; every contributing author family is excluded where independence is required. No policy change is part of this closeout. |
| Lifecycle and operations | **verified current** | Maintenance version is current. Existing Grok pinned uninstall `--keep-data` and tagged reinstall guidance already covers the observed replacement; no new installation machinery or procedure is added. |
| Repository and release architecture | **updated** | Shipped native artifacts and the version-bound maintenance receipt are current; source, publication, installation and qualification remain separate. |
| Project estimation | **updated** | The 7.0.8 handoff is a freshly-generated receipt with exact pricing/quota coverage recorded; no new promoted calibration is claimed. |
| Claude participation | **updated** | The current package installation is recorded, along with the new positive `context.documents.intent` qualification evidence from the staged matrix. |
| Status and evidence | **updated** | Exact assets and scoped staged/installed outcomes are recorded above; earlier release snapshots remain historical. |
| Generated changelog | **verified current at the signed tag** | PR #223 compiled the canonical changelog before the immutable tag. This closeout adds a fragment and leaves the signed history unchanged. |

## Historical snapshot — v7.0.7

The [`v7.0.7` release](https://github.com/sumitake/agent-collab/releases/tag/v7.0.7) was published on
2026-09-16 at 07:11:29 UTC.
The signed annotated v7.0.7 tag object `2fc377286b6a2d5869c1e62ad95fecf607d262ce` identifies public commit `645f74c04c2f8374006c5ba2183ba398e30ad683`.
The [exact release workflow](https://github.com/sumitake/agent-collab/actions/runs/35067054765)
succeeded. Both verification hosts compared the downloaded assets with the
canonical archive, checksum and SPDX metadata for that commit.

| Published asset | Verified SHA-256 |
| --- | --- |
| `agent-collab.v7.0.7.plugin` | `ecd4cab1cdb51f72c5e6a88c5757c62c7cf9222957106d06a805e7249729d05e` |
| `agent-collab-v7.0.7.spdx.json` | `216f5ea2f1062509844db3a2730928c3a23a09e26938ebb2b210b48c7585a9da` |
| `agent-collab.v7.0.7.plugin.sha256` | `e6c643c4733028b867711674b1453b347d13a9fa3528a8e13dd902909d138a1e` |

| Observation | Status | Interpretation |
| --- | --- | --- |
| Package 7.0.7 carries signed and notarized runtime 5.0.8 for macOS ARM64 and Intel. Manifest schema 4, protocol 5, native contract 4 and wire schema 12 remain unchanged. | verified release identity | The manifest binds both 45-member native bundles. Publication does not establish provider availability. |
| The released manifest lists 12 logical actions, eight logical agents and two architecture artifacts; the package has 53 generated skills. | verified current inventory | Historical transport-action/source-pair counts remain historical. |
| All 184 released files match the four observed ARM installations (Claude, Codex, Antigravity/Agy and Grok), and the observed Intel Codex installation. Source `marketplace-fragment.json` also remains unchanged. | verified installed file contents | Installed source-manager marketplace metadata matches the exact release source. Agy-generated host metadata is separately identified. Installed filesystem modes follow the documented client checks; no literal identical-tree claim is made for host-added files. |
| Provider-free planning passed from the ARM Codex, Gemini and Grok installations. Intel Codex readiness and planning passed. Installed Grok mechanical qualifiers verified both fixture reads and cleanup with zero model calls. | verified package readiness and mechanical qualification | These checks do not prove authentication, inference or provider service availability. |
| Staged ARM Gemini/Grok and staged Intel Codex canaries passed before publication. Fresh installed ARM Codex/Grok and Intel Codex canaries returned their unique fixture markers. | bounded native execution verified for the named cases | Each installed case used one new request, with source/package bytes unchanged, zero replay and confirmed native and fixture cleanup. Successful staged evidence is not a new installed canary. |
| The installed ARM Gemini attempt returned a native service-unavailable 503 at eligibility checking, with zero model turns and no answer. Native dispatch reported `provider_error` and exit 1; the outer response preserved the diagnostic. | installed Gemini qualification unmet | One consumed attempt; cleanup confirmed; no replay or silent provider substitution. The byte-verified installation is retained with this service-availability gap. No artifact defect or Gemini approval is inferred. |
| Claude package installation succeeded; managed inference remains explicitly excepted under the operator's absence/authentication decision. | installed; inference not qualified | No omitted Claude profile is activated and no Claude inference success is claimed. Historical subscription-denial evidence remains below. |
| No existing desktop session was restarted for the update. | fresh-session skill loading unverified | Package installation and execution from its installed path do not establish the skill catalog already loaded by a running conversation. |
| Maintenance is bound to 7.0.7 and retains verified last-good calibration dated 2026-08-25. | verified bootstrap maintenance | It is descriptive bootstrap evidence, not newly promoted calibration. Unknown quotas remain unknown. |

The evidence supports publication and the recorded installations, with the explicit limits above. Installed Gemini acceptance remains pending service recovery; this record does not claim all-carrier qualification or authorize replay of the consumed attempt. Later repository documentation does not rewrite the tagged release artifact. [PR #215](https://github.com/sumitake/agent-collab/pull/215) contains the distribution's review and validation evidence. [PR #216](https://github.com/sumitake/agent-collab/pull/216) compiled the canonical changelog at the signed release. The closeout adds its own fragment without changing that signed history.

### v7.0.7 closeout determinations

| Surface | Determination | Evidence basis |
| --- | --- | --- |
| Root README | **updated** | Published 7.0.7/runtime 5.0.8, one current showcase, and scoped installed qualification match the release evidence. Current postpublication facts belong here and in the handbook. |
| Package README | **verified current at the signed tag** | The package README remains the immutable release-time snapshot. Later repository documentation does not rewrite the tagged release artifact. All 184 released package files plus source `marketplace-fragment.json` remain unchanged. |
| Handbook index | **updated** | Current release and maintenance links identify 7.0.7. |
| System context | **verified current** | Package ownership, public/private boundaries, caller integration and all-author identity checks match the released source. |
| Capabilities and workflows | **updated** | Maintenance version is current; the 53-skill map, authority limits and caller-owned independence procedure remain valid. |
| Governance and authority | **verified current** | Candidate selection remains separate from response-correlated approval; every contributing author family is excluded where independence is required. No policy change is part of this closeout. |
| Lifecycle and operations | **updated** | Maintenance version is current. Existing Grok pinned uninstall `--keep-data` and tagged reinstall guidance already covers the observed replacement; no new installation machinery or procedure is added. Canonical native HOME/SSH context and caller sandbox guidance match the observed procedures. |
| Repository and release architecture | **updated** | Shipped native artifacts and the version-bound maintenance receipt are current; source, publication, installation and qualification remain separate. |
| Project estimation | **updated** | The 7.0.7 handoff retains last-good bootstrap evidence and truthful unknown quotas; no new promoted calibration is claimed. |
| Claude participation | **updated** | The current package installation is recorded separately from excepted inference; earlier subscription observations remain historical. |
| Status and evidence | **updated** | Exact assets and scoped staged/installed outcomes are recorded above; earlier release snapshots remain historical. |
| Generated changelog | **verified current at the signed tag** | PR #216 compiled the canonical changelog before the immutable tag. This closeout adds a fragment and leaves the signed history unchanged. |

## Historical snapshot — v7.0.6

The [`v7.0.6` release](https://github.com/sumitake/agent-collab/releases/tag/v7.0.6) was published on
2026-09-08 at 13:54:44 UTC.
The signed annotated v7.0.6 tag object `849599dd73911635bc19bb58ed7a0c32a46d79b6` identifies public commit `fc8d66b3978dc1f2a177e9447b45915bb3486f84`.
The [exact release workflow](https://github.com/sumitake/agent-collab/actions/runs/34234609927)
succeeded; the release command compared all three published assets with its
locally built canonical archive, checksum and SPDX evidence.

| Published asset | Verified SHA-256 |
| --- | --- |
| `agent-collab.v7.0.6.plugin` | `b7928573b1e2e38af10baeadb97fdeb3fbab3b883e56be9cdbd3e7b12b3c4e4c` |
| `agent-collab-v7.0.6.spdx.json` | `862607efcc0e33ed4c116e9e2b0b54eb65e7baff60c2fc2869b153ada3bf4a72` |
| `agent-collab.v7.0.6.plugin.sha256` | `7d393dcec7042252a43a132c499e17469790066ab8dd36bad62f7872ef4be7a0` |

| Observation | Status | Interpretation |
| --- | --- | --- |
| Package 7.0.6 retains signed runtime 5.0.7, manifest schema 4, protocol 5, native contract 4 and wire schema 12. All 86 runtime/manifest files are unchanged from 7.0.5. | verified release identity | No runtime rebuild or new provider capability is claimed. Both shipped macOS architectures passed release signature/notarization verification. |
| The released manifest lists 12 logical actions, eight logical agents and two macOS architecture artifacts; the released package contains 53 generated skills. | verified current inventory | Legacy transport-action/source-pair counts in older snapshots describe those older protocols, not this routing-only interface. |
| All released files match the observed supported local installations. | verified installed bytes | Supported managers performed the updates; no released file was excluded from comparison. Host-created metadata is outside the release inventory. |
| Each observed installation returned provider-free planning decisions for all advertised intents with no dispatch results. JSON and text migration doctor reported READY, with no inventory errors or active legacy packages. Gemini was selected for repository-review planning. | verified planning from one control session | These checks used each installation from one current session. They do not prove fresh desktop-session loading, authentication or model inference on each host. |
| Ordinary Gemini code review can proceed with same-family or unverified advisory labels when no eligible independent reviewer is available. Independent approval remains a caller-verified requirement where applicable. | released skill behavior | [PR #204](https://github.com/sumitake/agent-collab/pull/204) corrects the full generated instruction path. Gemini repository review was already admitted in 7.0.5; this is a caller-guidance correction. |
| The source task obtained fresh Gemini repository-review and exact-commit governance results, with observed Google lineage and retained raw findings. | bounded prepublication execution evidence | These calls exercised the unchanged installed runtime before the content release; they are not new post-install carrier qualifications or permission to replay earlier attempts. |
| Caller sandbox composition guidance preserves native permissions and normal capabilities. | released operational guidance | The demonstrated nested-sandbox problem is a caller invocation constraint, not a provider failure. |
| One fresh Claude document-intent attempt returned an organization subscription-access denial; [#162](https://github.com/sumitake/agent-collab/issues/162) remains unresolved. | blocked inference qualification | No omitted Claude profile was qualified, no consumed case was replayed, and no billing or credential change was made. |

The unchanged runtime retains its prior qualification history, recorded below.
This content release did not repeat that matrix. Existing host conversations
can retain an earlier skill catalog until a fresh session loads the update.

### v7.0.6 closeout determinations

| Surface | Determination | Evidence basis |
| --- | --- | --- |
| Root and package README | **updated** | One 7.0.6 showcase, published state, advisory-review behavior and installed-versus-loaded limits match the release evidence. |
| Architecture handbook | **updated** | Current-release references, review/intent/delegation explanations, Antigravity support, caller sandbox guidance and Claude access status align with released source. |
| Runtime and inventory | **verified current** | Runtime 5.0.7, schemas/protocol, 12 actions, eight agents, two architectures and 53 skills come from the released manifest/package. Older snapshot counts remain historical. |
| Project-estimation maintenance | **updated** | The verified receipt is bound to 7.0.6; the prior remains bootstrap/last-good and unknown quotas remain unknown. No promoted calibration is claimed. |
| Generated changelog | **verified current at the signed tag** | [PR #206](https://github.com/sumitake/agent-collab/pull/206) compiled the exact version section; the published notes contain it unchanged after the workflow's standard preamble. This closeout adds a fragment without editing signed history. |

## Historical snapshot — v7.0.5

The [`v7.0.5` release](https://github.com/sumitake/agent-collab/releases/tag/v7.0.5)
was published on 2026-09-08 UTC.
The signed annotated v7.0.5 tag object `b50a6333e5de709edf421d0cf08d604318c95977` identifies public commit `e2ff45467c1cf5ade7235f40ff6c822b7d9e5c87`. The exact-tag
[workflow 34180596517](https://github.com/sumitake/agent-collab/actions/runs/34180596517)
succeeded. The release cutter compared the downloaded assets to its locally
built commit-bound canonical archive, checksum, and SPDX evidence.

| Published asset | Verified SHA-256 |
| --- | --- |
| `agent-collab-v7.0.5.spdx.json` | `5e46ea2df5ca9c975bab9101382bbf9498d443de273630ee8a2bd630c24a0c1c` |
| `agent-collab.v7.0.5.plugin` | `c32159ab6bd61cd149839a95d033f8d2c2fc857192393acfc7dd63d4d24bbc4f` |
| `agent-collab.v7.0.5.plugin.sha256` | `7a9c22ec28a79235941034ce9e5d795eed9d64975b0ed7807e8bfdbee18f4008` |

| Observation | Status | Interpretation |
| --- | --- | --- |
| Package 7.0.5 carries runtime 5.0.7, manifest schema 4, runtime protocol 5, native contract 4, and wire schema 12. Manifest SHA-256 `a11571908933c48fc301838d1cdb5d5f71433924af5b4b8419fd7b658695f440` binds wire digest `a675807e0ff5f0544d7cc9d659914ce2dadac9be8efd0fb56635815e5c3e842a`. | verified release identity | ARM bundle `0d1897e08fc7ad13621681a60f9242d759adc04b4433eac93f53f196dd53d2f3` and Intel bundle `672dd9b2d4d69b34ffe3d8f99a5269b4ce38f43c940bf8627280fd0a0e3b86b0` were signed, notarized, and qualified before publication. |
| Claude, Codex, Antigravity/Agy, and Grok resolve package 7.0.5 through their supported plugin managers. All 178 released files match every installed root. Additional marketplace/import/in-use metadata is separately inventoried; no released file is omitted from comparison. | verified installed bytes | Grok pins the exact v7.0.5 tag/commit. Claude and Codex had already auto-updated from merged main before the explicit update/readback. |
| Both JSON and text migration-doctor reports succeed from all four roots, with runtime available, current wire digest, and 12 logical actions. Each root's fresh provider-free routing request returns 12 decisions. | verified resolution and planning | These checks execute the installed package boundary without model inference; planning does not establish authentication or live provider availability. |
| The installed packaged Grok qualifier returns schema 4 `qualified`, verifies both fixture reads, preserves opaque prose, and confirms source invariance and cleanup against the installed ARM artifact. | provider-free mechanical qualification | Its carrier is a deterministic fixture, not a live model. |
| Fresh installed Google/Agy repository extraction, Codex repository architecture, Grok repository architecture, and OpenCode/Zhipu repository architecture return correct fixture markers and dependency/output facts. Each actual native invocation reports ok/rc0 and confirmed cleanup; tracked fixture sources are unchanged and owned fixtures are archived/removed. | verified bounded native execution | Four actual model invocations, one per non-deferred carrier; no provider replay. Google's earlier unsupported action was rejected during planning with no dispatch, then corrected to the admitted extraction action. |
| All non-deferred staged outcomes were qualified: eight original successful rows plus six explicitly authorized corrected cases. Original incomplete rows remain retained as such. Native Intel CI smoke and signed Intel execution under Rosetta also succeeded. | qualified release scope | The initial matrix is not relabeled as a full pass. Concrete task payloads and inactive obsolete Agy selectors resolved the later checks; no coordinator/adapter hardening was added. |
| Claude subscription restoration and live document-intent qualification are explicitly operator-deferred to a later release. | deferred | Package installation and provider-free checks pass; no new Claude inference was attempted or counted as passing. Omitted Claude actions remain separate in [#162](https://github.com/sumitake/agent-collab/issues/162). |
| The source fixes' publication and installed readback conditions are satisfied for [#144](https://github.com/sumitake/agent-collab/issues/144), [#165](https://github.com/sumitake/agent-collab/issues/165), and [#194](https://github.com/sumitake/agent-collab/issues/194). | closed within recorded scope | Successful bounded cases do not prove universal provider availability or eliminate every native tool-choice failure. The earlier generic-prompt Grok recursion observation remains a documented limitation. |

The native checks start fresh processes from the installed roots. A running
host conversation can retain its earlier skill catalog until that host reloads;
this snapshot does not relabel an already-running conversation or claim that
Claude's deferred inference is active.

### v7.0.5 closeout determinations

| Surface | Determination | Evidence basis |
| --- | --- | --- |
| Root and package `README.md` | **updated** | Current publication is 7.0.5 / runtime 5.0.7; opaque output, normal invocation, and progress-inactivity descriptions agree with the signed contract. |
| Architecture handbook | **updated** | This snapshot binds release and host evidence. Lifecycle guidance uses manifest-bound planning rather than the retired readiness request; caller obligations are distinguished from runtime guarantees. |
| Independent-review policy | **verified current; description corrected** | Repository/skill requirements for an independent family remain unchanged. The current routing wire has no dynamic primary/artifact-lineage exclusion fields; the primary verifies independence and substantive review evidence. |
| Project-estimation maintenance | **updated** | The release carries a verified version-bound 7.0.5 receipt, an explicit last-good bootstrap, refreshed pricing, and unknown quota where numeric evidence is absent. It is not promoted calibration. |
| Generated release changelog | **verified current at the signed tag** | The versioned 7.0.5 section exactly matched its source fragment before tagging. This closeout adds a fragment and does not alter the immutable release or regenerate its history. |

## Historical snapshot — v7.0.3

The public [`v7.0.3` release](https://github.com/sumitake/agent-collab/releases/tag/v7.0.3)
is published and its immutable release workflow succeeded. Installation and
readiness remain host-specific evidence planes.

| Observation | Status | Interpretation |
| --- | --- | --- |
| The signed annotated v7.0.3 tag object `0eecfa51babc471b53ec517b96112dd10616d5de` identifies public commit `be57e89e7f8d4638bdd87e13b99fc1e5d08e0efc`; exact-tag workflow run `34070031974` succeeded and the GitHub Release was published on 2026-09-07 UTC. | published | The immutable release commit contains package 7.0.3 and provider runtime **5.0.5**. |
| The release contains `agent-collab.v7.0.3.plugin`, its checksum, and `agent-collab-v7.0.3.spdx.json`, with SHA-256 digests `15fec88ca6bab108c96ba8e6410cedff8acd2fe91cc90e7f508e0e6da2e62ee8`, `ae5bf1195974da669e0a594499836c2ff232781cc654c5b3ae8a62f2609c7bd4`, and `cd880d1a2d62a7d321fa7f764b16e5077a5eb73eaae7cdc1c790b0a9564f0c82`. | verified release evidence | Downloaded archive checksum verified; the published asset set is fixed. |
| Manifest SHA-256 `464fd39e2a2830b7ef992aa1716d7604c6818c0d735cac188a0a4e62d4bc2ae2` binds wire digest `a675807e0ff5f0544d7cc9d659914ce2dadac9be8efd0fb56635815e5c3e842a` and arm64/x86_64 bundle digests `ffbb8f1ddeea95fb97c16ad972b62b54bbd7ddc577e0818bebf75c436780d755` / `dc6901023adf68dbcbe6a6618d1658b2f3cbe451736183f2857c1ebc2ce6c4d0`. | verified release evidence | Manifest schema 4, runtime protocol 5, native contract 4, and wire schema 12 bind the paired release. |
| Claude, Codex, Antigravity, and Grok each resolve package 7.0.3 through their supported plugin CLIs. All 178 released archive members matched every host-resolved package root; extras were host-generated (`.in_use`, `marketplace-fragment.json`, Antigravity `plugin.json`). | verified host installation | Grok registry pins `git_ref=v7.0.3` and commit `be57e89e…`. Installation does not prove future provider availability. |
| Provider-free readiness from the installed Claude 7.0.3 coordinator returned `ok` for 12/12 actions with zero model calls. The installed packaged Grok qualifier returned schema 4 `qualified`. | verified loaded runtime bytes | Zero-model readiness is not a semantic canary. |
| Installed canaries: Gemini extract, Grok review, and Moonshot extract quoted unique fixture tokens with native ok/rc0 and cleanup. Codex review returned native ok/rc0 with `content_kind=none` (not replayed). Claude remains an intentional unauthenticated unavailable-CLI case. | verified invocation result / environmental UNAVAILABLE | One bounded request each; no replay. Claude unavailability is not a signed-runtime defect. |

### v7.0.3 closeout determinations

| Surface | Determination | Evidence basis |
| --- | --- | --- |
| Root `README.md` | **updated** | Current published release is v7.0.3 / runtime 5.0.5. |
| `plugins/agent-collab/README.md` | **updated** | Package reference matches published 7.0.3 and runtime 5.0.5. |
| Public architecture handbook | **updated** | This snapshot records the exact tag, workflow, assets, four-host installation, readiness, and bounded canaries. |
| Generated `CHANGELOG.md` | **verified current** | Compiled on main by the mechanical changelog PR before the signed tag; this closeout does not rewrite generated release history. |

## v7.0.1 release closeout snapshot

The public [`v7.0.1` release](https://github.com/sumitake/agent-collab/releases/tag/v7.0.1)
is published and its immutable release workflow succeeded. It is retained as a
dated snapshot; see the current snapshot above for the latest published release.

| Observation | Status | Interpretation |
| --- | --- | --- |
| The signed annotated v7.0.1 tag object `18345057169251a202d334b1b12b1c13ef137b9f` identifies public commit `5443782e748920f97f0d9f327b9eb87aae3664ac`; exact-tag workflow run `33545065583` succeeded and the GitHub Release was published on 2026-09-01 UTC. | published | The immutable release commit contains package 7.0.1 and provider runtime **5.0.3**. |
| The release contains `agent-collab.v7.0.1.plugin`, its checksum, and `agent-collab-v7.0.1.spdx.json`, with GitHub SHA-256 digests `154f5278d18599eb282abb657b82e9635cfc7af8fdddd223b636fa590d181ccc`, `2d494d71fb0c2177ccadaf9b74ac2ff64f243e7e218843a013c374281d605e5d`, and `740ea324f80b614ec4d747394fc3ac468064adef6ff2951220d391cd3dcb38cd`. | verified release evidence | The published asset set is fixed and independently digest-addressed. |
| Manifest SHA-256 `8d5ce34bd6bef513bd4a93f0774d3f6c2779f3f2f7dac07b292c6b08ff14f799` binds wire digest `05aaa8a128f69502bb8bd4a38a5eda0716268ac95524e41cc07ba091b8162be8` and arm64/x86_64 bundle digests `81817dc9a738edf28e66df92ac031e0505307baea27ced3bf69109e6d73e4214` / `9672776deb62c7ef0ca2f8f75069955ceb312794c8812a301390e7efe8931158`. | verified release evidence | Manifest schema 4, runtime protocol 4, native contract 4, and wire schema 10 bind the paired release. |

## v7.0.0 release closeout snapshot

The public [`v7.0.0` release](https://github.com/sumitake/agent-collab/releases/tag/v7.0.0)
is published and its release evidence is verified. This is a dated snapshot:
its publication remains historical, while installation and readiness are host-specific
evidence planes.

| Observation | Status | Interpretation |
| --- | --- | --- |
| The signed annotated v7.0.0 tag object `e9bdba19191a8b48571d13517faae96a99e4a872` identifies public commit `fb4723c696663efd9c725be8f62c521a720aa15e`; exact-tag workflow run `33152601182` succeeded and GitHub Release `378330262` was published on 2026-08-28 UTC. | published | The immutable release commit contains package 7.0.0 and provider runtime **5.0.0**. |
| The release contains `agent-collab.v7.0.0.plugin`, its checksum, and `agent-collab-v7.0.0.spdx.json`, with GitHub SHA-256 digests `eb1b2aa3eb8fa916bc6ae4e422127c15cc8da81c1a31c202f9bbeffc2c3aa9ac`, `4a82fc421d701d64bb522466cab5b3624d6fe298c410240a8f25f9052ca92381`, and `0401776c60951ee1c508bf94522bf7493c322149e51327b993bc5b00dc3286f1`. | verified release evidence | The published asset set is fixed and independently digest-addressed. |
| The package manifest SHA-256 is `2bf858764510fddfa86f491f677ad1a80d05b854a33d77a9a3230d0cb399fddf`; it binds wire digest `9ec0c1d0c943a9ba9025dbb554847abea45d5c2dcac893a69ac09539d265a85f` and arm64/x86_64 bundle digests `00d6647f161bc66069fd8f2091791585693e9a350c2e678b8ff09634a167d2b3` / `b4bb0ddca2f5cf5ca59ebf2c6d31e9a77de8468e38b06c2b6e2cf66d6b1eeef3`. | verified release evidence | Manifest schema 4, runtime protocol 4, native contract 4, and wire schema 8 bind both supported Darwin architectures to one public contract. |
| The released descriptor and public contract tests agree on 12 logical actions, 15 transport actions, and 19 valid action/source pairs. | verified release evidence | The exact-head repository binding, typed failure/recovery contract, TTY rejection, request-private Grok state, narrow read-only Claude document-intent route, and removal of automatic failure-evidence capture are part of the v7 public contract. |
| One post-restart Codex installation reports the v7.0.0 package, matches all 170 published archive members, and returns provider-free readiness `ok` for all 12 logical actions with zero model calls. | verified host installation | This proves one host's post-restart package bytes and readiness boundary only. It does not establish all-host installation, semantic-canary success, provider authentication, or future provider availability. |

### v7.0.0 closeout determinations

| Surface | Determination | Evidence basis |
| --- | --- | --- |
| Root `README.md` | **updated** | Current-source and publication language now identifies v7.0.0 and bounds installation evidence to the observed Codex installation. |
| `plugins/agent-collab/README.md` | **updated** | The package reference matches runtime 5.0.0, protocol/native contract 4, wire schema 8, and 12/15/19 cardinalities. |
| Public architecture handbook | **updated** | Current-status, lifecycle, authority, project-estimation, and release-closeout pages were reconciled against the immutable tag, manifest, assets, and public contract tests. |
| Generated `CHANGELOG.md` | **verified current** | The immutable v7.0.0 release entry was compiled by the release flow; this post-tag clarification uses a new fragment and does not rewrite generated release history. |

## v6.2.4 release closeout snapshot

The following public and host evidence was reconciled on 2026-08-25. It is a
dated snapshot, not a permanent “latest version” badge.

| Observation | Status | Interpretation |
| --- | --- | --- |
| The locally and GitHub-verified signed annotated [`v6.2.4` tag](https://github.com/sumitake/agent-collab/releases/tag/v6.2.4) identifies public commit `282b1c88abf0cc4613b99d93d69b5def2cee6d8f`. | published | The immutable source contains package 6.2.4 and provider runtime **4.2.1**, built from signed workspace source `6d30aab274f6f977a0e8eed01c734c027743cd93` for macOS arm64 and x86_64. Runtime protocol 4, native contract 4, and wire schema 7 remain unchanged; the wire digest is `774067d0a2a640b2eac27cace99f6cf812649169e03aab2ec8fcf77a2c3fe2a9`. |
| The exact-tag [`Build release archive` run](https://github.com/sumitake/agent-collab/actions/runs/32916415411) completed successfully and the release is published, non-draft, and non-prerelease. | published | The release cutter verified clean freshly fetched `main`, the signed tag target, deterministic archive/evidence, both Developer ID hardened/timestamped/notarized runtime bundles, the exact workflow, and the downloaded public assets before returning success. |
| The release contains exactly `agent-collab.v6.2.4.plugin`, `agent-collab.v6.2.4.plugin.sha256`, and `agent-collab-v6.2.4.spdx.json`. Their SHA-256 values are `4eb2de1726497f4818d311c9c261aaa1bfa7054edc0b2f97bc1ccca759bb5b98`, `29295738c19015c9037e518354c04900aff3a61e21362c32bfb32790f75d8edf`, and `6c49d13d6a39db4f207cea7b0f8c41cb9fe0c102be2eb64c38d2d4a992c7281c`. | verified release evidence | The downloaded archive matched its checksum and GitHub digest; the SBOM matched its GitHub digest. The extracted manifest SHA-256 is `688ae21fa5fd60412def402fd30c1a56a6807435114bd92537f60c89c05138ca`; its arm64 and x86_64 bundle digests are `556f89a5dc77453fa4f7d96b2def716bc6613eb3afa783ed16fb48668a15f155` and `ad6e276846ea8af2fb6de9ea28ab5413768698900ecf4d51847da180585fc991`. |
| Claude, Codex, Antigravity, and Grok each report or resolve package version 6.2.4 through their supported host plugin state. All 170 released members matched every host-resolved package root byte-for-byte; only manager/runtime-generated extra files were outside that comparison. | verified host installation | Claude and Codex report the package enabled; Antigravity's imported manifest reports 6.2.4; Grok's pinned registry binds `v6.2.4` and commit `282b1c88…`. Installation evidence is host-specific and does not by itself prove a future provider call. |
| Provider-free readiness executed from all four host-resolved roots and returned top-level `ok`, 12 logical actions, 62 of 62 candidates ready, manifest `688ae21f…`, wire `774067d0…`, and zero model calls. The same installed coordinator returned `ok` under an explicitly observed x86_64 Rosetta process. | verified loaded runtime bytes | The native arm64 bundle selected and executed independently from every installed tree; the co-packaged x86_64 bundle also loaded and resolved the same signed manifest. The current Codex CLI 0.149.1 executable remained admitted automatically without a governance or functionality downgrade. |
| Pre-publication qualification completed one arm64 Gemini and one arm64 Grok invocation, plus one signed x86_64 Grok Rosetta invocation. | release qualified | The bounded attempts returned content-correct results with one provider process/invocation and cleanup confirmed; the repaired Gemini repository route did not encounter the prior Git-tool denial, and the supervised Grok route did not reproduce the cancellation failure. They were not replayed after installation and do not promise future provider availability. |
| Claude 2.1.246 passed exact-executable, routing, manifest, and loaded-byte qualification for its sole `context.documents.intent` route. Its one inference canary returned typed `provider_error` with no artifact because the CLI is intentionally unauthenticated on this host. | environmental `UNAVAILABLE`; operator-waived | Per the explicit operator waiver, the missing local authentication is non-blocking release-environment evidence, not a runtime regression. The request was not retried, Claude was not re-authenticated, and no coordinator/runtime check was weakened. Provider-free readiness later confirmed the configured native route with zero model calls. |
| Publication closes the PTY canonical-buffer failure tracked in [#148](https://github.com/sumitake/agent-collab/issues/148). | released fix | The shipped coordinator also restores terminal state before default termination signals and preserves typed incomplete-frame results when restoration is impossible. Review-route reliability [#144](https://github.com/sumitake/agent-collab/issues/144), repeatable Intel evidence-extraction documentation [#157](https://github.com/sumitake/agent-collab/issues/157), public-governance protocol wording [#169](https://github.com/sumitake/agent-collab/issues/169), and the separately governed atomic dual-architecture staging runbook clarification remain explicit follow-ups. |
| The generated `CHANGELOG.md` contains the compiled 6.2.4 coordinator/runtime entry and the prior 6.2.3 documentation closeout. | verified current | Generated release history agrees with the signed tag and published assets; this post-release closeout leaves generated history and the immutable tag unchanged. |

### v6.2.4 closeout determinations

| Surface | Determination | Evidence |
| --- | --- | --- |
| `docs/architecture/` | **updated current** | This snapshot records the exact tag, workflow, assets, runtime identities, four-host installation/readiness, dual-architecture execution, bounded provider qualification, the Claude environmental waiver, and explicit residuals. Project-estimation status identifies the refreshed receipt-bound 6.2.4 evidence while retaining v6.2.0 as its historical introduction. |
| Root `README.md` | **updated** | Pre-publication language was replaced with the verified v6.2.4 publication and observed four-host package state. |
| `plugins/agent-collab/README.md` | **updated** | The package reference identifies 6.2.4 as both current source and current published release while keeping installation, readiness, and provider availability separate. |
| Lifecycle/runbook | **verified current** | Host-specific install/update commands, fresh-session guidance, provider-free doctor/readiness checks, build-time CLI qualification, and fail-closed notarization preflight remain executor-neutral and correct for this release. |
| Generated `CHANGELOG.md` | **verified current** | The release flow compiled the 6.2.4 entry; this post-release closeout leaves generated history and signed tags unchanged. |

## Historical v6.2.3 release closeout snapshot

The following public and host evidence was reconciled on 2026-08-25. It is a
dated snapshot, not a permanent “latest version” badge.

| Observation | Status | Interpretation |
| --- | --- | --- |
| The verified signed annotated [`v6.2.3` tag](https://github.com/sumitake/agent-collab/releases/tag/v6.2.3) identifies public commit `bbbfa8c989e9c8b01c33e0f636891c474e9443a1`. | published | The immutable source contains package 6.2.3 and signed/notarized provider runtime **4.2.1** for macOS arm64 and x86_64. Runtime protocol 4, native contract 4, and wire schema 7 remain unchanged; the wire digest is `0c2cba3ab79f0217b1ae4de83ec9723412e46809b98b4f11f8997a8599125a51`. |
| The exact-tag [`release.yml` run](https://github.com/sumitake/agent-collab/actions/runs/32802795398) completed successfully and the release is published, non-draft, and non-prerelease. | published | The release cutter verified clean latest `main`, the signed tag target, deterministic archive/evidence, both Developer ID hardened/timestamped/notarized runtime bundles, the exact workflow, and the downloaded public assets before returning success. |
| The release contains exactly `agent-collab.v6.2.3.plugin`, `agent-collab.v6.2.3.plugin.sha256`, and `agent-collab-v6.2.3.spdx.json`. Their SHA-256 values are `9b8263f9b889f0beedc4ccba62d20a25eded095ec932797c0bdc5928cb4381a8`, `c8b91a17515717fbc825003da97dbb4aafa1a1df28c891b10dbe41af29b42c67`, and `4fb7621d390aaef6501131333551a3ad51d3f966b298232c315763b77f5b9352`. | verified release evidence | The downloaded archive matched its checksum and GitHub digest; the SBOM matched its GitHub digest. The extracted manifest SHA-256 is `a50f9c82aca2af54d764e03a5f00f7c38cd139249146a2edade97d602bf44964`; its arm64 and x86_64 bundle digests are `023679b0a590a88b2e8eb80c6fe180a61793a37ad09ea75ef62b915697d5250c` and `54f1badd1f60466f2039b568e8cd51b293c71fbfdc576d93fb46531917fa8b72`. |
| Claude, Codex, Antigravity, and Grok each report or resolve package version 6.2.3 through their supported host plugin state. All 170 released members matched every host-resolved root byte-for-byte; only host-generated extra files were outside that comparison. | verified host installation | Claude and Codex report the package enabled; Antigravity's imported Claude and Codex manifests report 6.2.3; Grok's pinned registry binds `v6.2.3` and commit `bbbfa8c…`. Installation evidence is host-specific and does not by itself prove a future provider call. |
| Provider-free readiness executed from all four host-resolved roots and returned top-level `ok`, 12 logical actions, 61 of 61 candidates ready, manifest `a50f9c82…`, wire `0c2cba3a…`, cleanup confirmed, and zero model calls. | verified loaded runtime bytes | The native arm64 bundle selected and executed from each installed tree. The active Codex CLI 0.149.1 executable (`f0d8762236594359b60cfbe17f4c7e945a3ce8d1c91e74778838c968d250fb6c`) was admitted automatically under both released compatibility profiles; normal CLI currency imposed no governance or functionality downgrade. |
| Pre-publication qualification completed one Gemini repository read through the permission-capable route and one signed x86_64 Grok Rosetta canary through the supervised ACP route. | release qualified | Both attempts returned grounded artifacts with cleanup confirmed: the Gemini path did not hit the earlier `git rev-parse` denial, and the Grok path did not cancel. These bounded canaries were not replayed after installation and do not promise future provider availability. |
| Release publication closed [#154](https://github.com/sumitake/agent-collab/issues/154), [#155](https://github.com/sumitake/agent-collab/issues/155), [#156](https://github.com/sumitake/agent-collab/issues/156), and [#158](https://github.com/sumitake/agent-collab/issues/158). | released fixes | The broader coordinator-line PTY limit [#148](https://github.com/sumitake/agent-collab/issues/148) and repeatable Intel evidence-extraction documentation [#157](https://github.com/sumitake/agent-collab/issues/157) remain explicit follow-ups; neither was silently folded into this release. |
| The generated `CHANGELOG.md` contains the compiled 6.2.3 coordinator/runtime and maintenance entries. | verified current | Generated release history agrees with the signed tag and published assets; this post-release closeout leaves generated history and the immutable tag unchanged. |

### v6.2.3 closeout determinations

| Surface | Determination | Evidence |
| --- | --- | --- |
| `docs/architecture/` | **updated current** | This snapshot records the exact tag, workflow, assets, runtime identities, four-host installation/readiness, bounded Gemini/Grok qualification, and explicit residuals. Project-estimation status identifies the refreshed receipt-bound 6.2.3 evidence while retaining v6.2.0 as its historical introduction. |
| Root `README.md` | **updated** | Release-candidate and pending-activation language was replaced with the verified v6.2.3 publication and observed four-host readiness state. |
| `plugins/agent-collab/README.md` | **updated** | The package reference identifies 6.2.3 as both current source and current published release without collapsing installation into publication. |
| Lifecycle/runbook | **updated** | Provider CLI refresh is build-time and automatic for the published profile; a normal covered vendor auto-update is not treated as a governance or functionality downgrade. Host-specific update and verification commands remain executor-neutral. |
| Generated `CHANGELOG.md` | **verified current** | The release flow compiled the 6.2.3 entry; this post-release closeout leaves generated history and signed tags unchanged. |

## Historical v6.2.2 release closeout snapshot

The following public and host evidence was reconciled on 2026-08-24. It is a
dated snapshot, not a permanent “latest version” badge.

| Observation | Status | Interpretation |
| --- | --- | --- |
| The verified signed annotated [`v6.2.2` tag](https://github.com/sumitake/agent-collab/releases/tag/v6.2.2) identifies public commit `abe24eefe42734187ae781c5b83b7b36f8f634b8`. | published | The immutable source contains package 6.2.2 and signed/notarized provider runtime **4.2.0** for macOS arm64 and x86_64, imported from runtime source `6e4a9b84`. Runtime protocol 4 remains unchanged; wire schema advances 6 → 7 with digest `0c2cba3a…`. The immutable `v6.2.1` tag remains unchanged and has no GitHub Release. |
| The exact-tag [`release.yml` run](https://github.com/sumitake/agent-collab/actions/runs/32756279670) completed successfully and the release is published, non-draft, and non-prerelease. | published | The clean macOS job verified both Developer ID, hardened, timestamped, notarized bundles. The Ubuntu publication job provisioned pinned `uv`, validated the Draft 2020-12 manifest schema, rebound the commit-specific runtime evidence, and reran the required suites before publication. |
| The release contains exactly `agent-collab.v6.2.2.plugin`, `agent-collab.v6.2.2.plugin.sha256`, and `agent-collab-v6.2.2.spdx.json`. Their SHA-256 values are `d2d69e35ae1641ca04d3d8db2f17c6ef581722de952281496baba54bef11ca7e`, `4652e9daff37e43cbec29eb3bb5e3d75de8c4dffc46ea50d967c62b0f95bf590`, and `44b504cdf9b94c0b47ea2032f5bd0d23c67231e9422f8339cedd93169cb9f396`. | verified release evidence | The downloaded archive matched its checksum and GitHub digest; the SBOM matched its GitHub digest. The extracted manifest SHA-256 is `63f3fc257df1665912ad992d1abe0e470ff06d0013422d25a6d40fb3dc16a8b6`; its arm64 and x86_64 bundle digests are `e4fa16b1…` and `d6fba3e4…`. |
| Claude, Codex, Antigravity, and Grok each report or resolve package version 6.2.2 through their supported host plugin state. Every released archive member matched the corresponding host-resolved root; only host-generated cache/import metadata was excluded. | verified host installation | Claude and Codex report the package enabled; Antigravity's imported manifest reports 6.2.2; Grok's pinned registry binds `v6.2.2` and commit `abe24eef…`. Installation evidence is host-specific and does not by itself prove a future provider call. |
| Provider-free readiness executed from all four host-resolved roots and returned top-level `ok`, 12 logical actions, manifest `63f3fc25…`, wire `0c2cba3a…`, and cleanup confirmed for every candidate. | verified loaded runtime bytes | The native arm64 bundle selected and executed from each installed tree. Locally unqualified Codex candidates remained typed unavailable/temporarily unavailable while the overall snapshot retained valid routes; no model call or false provider-outage claim was introduced. |
| One newline-terminated invocation completed while its PTY remained open. The intentionally underspecified request returned `fix_request`, named only the missing `effort_class`, started no provider, and said not to retry unchanged. | verified invocation recovery | This directly exercises bounded interactive framing and actionable missing-criteria behavior from the installed 6.2.2 coordinator. It is not a governance review or provider-quality canary. |
| The generated `CHANGELOG.md` contains both the unpublished-tag 6.2.1 coordinator/runtime entries and the 6.2.2 clean-runner recovery entry. | verified current | Generated history truthfully preserves the failed immutable 6.2.1 tag while the published 6.2.2 release carries those prepared coordinator/runtime bytes plus the release-runner correction. |

### v6.2.2 closeout determinations

| Surface | Determination | Evidence |
| --- | --- | --- |
| `docs/architecture/` | **updated current** | This snapshot records the exact tag, run, assets, four-host installation/readiness, and invocation-recovery canary. Project-estimation status now identifies the receipt-bound 6.2.2 evidence while retaining v6.2.0 as its historical introduction. |
| Root `README.md` | **updated** | The pre-release/source-only language and v6.2.0 current-release link were replaced with the verified v6.2.2 publication and four-host readiness state. |
| `plugins/agent-collab/README.md` | **updated** | The package reference now identifies 6.2.2 as both current source and current published release without collapsing installation into publication. |
| Lifecycle/runbook | **updated** | The update guide records Antigravity import verification, safe pinned-tag replacement for Grok, and the fail-closed trust-service requirement for local notarization preflight. |
| Generated `CHANGELOG.md` | **verified current** | The release flow compiled the 6.2.1 and 6.2.2 entries; this post-release closeout leaves generated history and signed tags unchanged. |

## Historical v6.2.0 release closeout snapshot

The following public and host evidence was reconciled on 2026-08-22. It is a
dated snapshot, not a permanent “latest version” badge.

| Observation | Status | Interpretation |
| --- | --- | --- |
| The signed annotated [`v6.2.0` tag](https://github.com/sumitake/agent-collab/releases/tag/v6.2.0) identifies public commit `dcb161a08ac50aa4071c28f5ca72d0c13188b85a`. | published | The immutable source contains package version 6.2.0 and the provider runtime **4.1.0** dual-architecture bundle set (macOS arm64 and macOS x86_64), built from workspace source commit `29c41184`. This is a governance-pool-widening generation: the runtime adds `opencode/governance.repository` and lowest-priority governance edges for `zhipu`/`moonshot`/`alibaba`/`deepseek` (read-only; the Phase-1 governance-verdict gate is unchanged), advancing the wire-contract descriptor digest `4de687b8… → e601a455…` as a compatible evolution (protocol 4 unchanged). It also carries the coordinator fault-tolerance client changes and the `project-estimation` skill. |
| The exact-tag [`release.yml` run](https://github.com/sumitake/agent-collab/actions/runs/32602984579) completed successfully and the release is published, non-draft, and non-prerelease. | published | The signed tag and GitHub Release planes agree; neither repository state nor tag existence alone was used as publication proof. |
| The release contains exactly `agent-collab.v6.2.0.plugin`, `agent-collab.v6.2.0.plugin.sha256`, and `agent-collab-v6.2.0.spdx.json`. Their SHA-256 values are `4f0c7687c8f7d1944b1eefbf250575d2868cb62e45c1847bb7e813b52c365f37`, `5469fe9611e4bc1b0552ed4dbdb7fc178f4089ace0ae4ca06581a5097709cb41`, and `211a7f296e177f5cd4315d7276c8a6a35e4653646b2f882d2e85578958e9caf7`. | verified release evidence | The archive, checksum, and SPDX assets were verified against the exact release object by `cut_release.py`. This does not by itself prove installation on a host. |
| All four primary hosts (Claude, Codex, Antigravity, Grok) installed 6.2.0 through their supported plugin CLIs; each installed tree matched the released `agent-collab.v6.2.0.plugin` bytes (0 diffs, excluding host-generated files), and each host returned readiness `ok` (wire `e601a455…`) plus a consumed, content-correct post-install canary. | verified host activation | Byte-exact installation and executed post-install qualification on every primary host. Rollback snapshots of the prior 4.0.6 trees were captured before install; no rollback was needed. |
| The generated `CHANGELOG.md` contains the compiled v6.2.0 entry, including the runtime 4.1.0 wire-contract disclosure (`4de687b8… → e601a455…`, +1 transport / +1 source pair) and the coordinator and project-estimation entries. | verified current | Generated release history agrees with the tag and package bytes; this closeout does not rewrite generated history or a signed release. |
| The Tier-3 distribution PR was merged via the operator-required admin-merge escape for the transition-window receipt-deadlock. | recorded | The routing-policy digest advanced with the runtime, so receipts from the still-installed 4.0.6 runtime could not bind the post-change tree; a grounded distinct-family governance receipt was structurally unobtainable until the new runtime was installed. The escape and the attempted governance leg are recorded in the PR compliance trace. |

### v6.2.0 closeout determinations

| Surface | Determination | Evidence |
| --- | --- | --- |
| `docs/architecture/` | **updated current** | This status snapshot records the v6.2.0 release, the dual-architecture runtime 4.1.0, the governance-pool widening, and four-host activation; the remaining handbook pages describe the direct-runtime lifecycle and boundaries in architecture-neutral terms unchanged by this release. |
| Root `README.md` | **updated** | The current-source paragraph and the project-estimation what's-new note were updated in this closeout to state that v6.2.0 is published and activated on all four hosts (removing the pre-release "not yet tagged/released/installed" language); the runtime 4.1.0 / governance-widening narrative was set in the distribution PR. |
| `plugins/agent-collab/README.md` | **updated** | The `Current:` line and the version-6.2.0 note were updated in this closeout to state the published + activated status and the runtime 4.1.0 advance (removing the "source only; not tagged/released/installed" language); the runtime facts were set in the distribution PR. |
| Generated `CHANGELOG.md` | **verified current** | The release flow compiled the v6.2.0 entry; this post-release closeout leaves generated history unchanged. |

## Historical v6.1.1 release closeout snapshot

The following public and host evidence was reconciled on 2026-08-19. It is a
dated snapshot, not a permanent “latest version” badge.

| Observation | Status | Interpretation |
| --- | --- | --- |
| The signed annotated [`v6.1.1` tag](https://github.com/sumitake/agent-collab/releases/tag/v6.1.1) identifies public commit `816a8b2863ec2475f52014fd0f4d611f2523da39`. | published | The immutable source contains package version 6.1.1 and the provider runtime 4.0.6 bundle set. This is the first release shipping **two per-architecture runtime artifacts** — macOS arm64 and macOS x86_64 — built from the same workspace source commit; the client selects by host at resolution time. It is also the first tagged release carrying the previously merged v6.1.0 skills content (`project-knowledge`, `learning-loop`). |
| The exact-tag [`release.yml` run](https://github.com/sumitake/agent-collab/actions/runs/32306427126) completed successfully and the release is published, non-draft, and non-prerelease. | published | The signed tag and GitHub Release planes agree; neither repository state nor tag existence alone was used as publication proof. |
| The release contains exactly `agent-collab.v6.1.1.plugin`, `agent-collab.v6.1.1.plugin.sha256`, and `agent-collab-v6.1.1.spdx.json`. Their SHA-256 values are `2bec0c7f213e84616517756fa25b6b41442dd8115c6e8294ff0f6ebf3909e822`, `b7f5ea766fcd305d64e0d99a8c9715a9fc6bfb570c2a5265d0eed7165ffdceff`, and `6729f766e8b008384e5466328fc33eee703ce9ce59b8810e1ff95737a88f8579`. | verified release evidence | The archive, checksum, and SPDX assets were verified against the exact release object. This does not by itself prove installation on a host. |
| The generated `CHANGELOG.md` contains the compiled v6.1.1 entry, including the runtime 4.0.6 wire-contract disclosure and the x86_64 second-architecture entry, alongside the co-published v6.1.0 skills entries. | verified current | Generated release history agrees with the tag and package bytes; this closeout does not rewrite generated history or a signed release. |
| Both runtime architectures were qualified before the tag. The arm64 bundle passed staged qualification (zero-inference readiness plus consumed gemini, grok, and OpenCode carrier canaries). The x86_64 bundle, built by the ARM-evidence-gated Intel pipeline from the same source commit, passed a native readiness smoke on an Intel CI runner before signing, and — after local signing and notarization — a Rosetta-executed qualification: direct readiness, a full-stack staged carrier canary through the coordinator, and positive client resolution of the x86_64 artifact whose digest equals the promoted artifact. | release qualified (both architectures) | Each architecture executed end-to-end before publication. Rosetta execution qualifies the signed x86_64 code path on the available hardware; per-host activation on a physical Intel Mac applies only where such a host exists. |
| All four primary hosts — Claude, Codex, Antigravity, and Grok — installed 6.1.1 through their supported plugin CLIs, and every installed tree matched the released archive byte-for-byte (only host-generated cache files excluded). Provider-free readiness from the installed coordinator returned a typed zero-model snapshot with confirmed cleanup (54 candidates ready across 12 actions; only known host-local Codex native-CLI routes degraded, in the same shape as the prior installed release). | installed and provider-free ready on the observed hosts | This proves exact installation and readiness mechanics on those hosts at that time. It does not guarantee future provider authentication, quota, semantic quality, or another host's state. |
| One consumed post-install canary returned a receipted, content-correct result with confirmed cleanup (Grok over `grok_cli`). No carrier moved transport in this release. | activation qualified | The installed release executed one bounded end-to-end request. This does not extend to future requests or unexercised carriers. |

The public repository may advance after this immutable release tag for the
documentation closeout or later work. Re-check the tag, release, assets, host
inventory, and readiness plane before making a new release or activation claim.

### v6.1.1 closeout determinations

| Public surface | Determination | Closeout result |
| --- | --- | --- |
| `docs/architecture/` | **updated current** | This status snapshot records the v6.1.1 release, the dual-architecture runtime, and four-host activation; the remaining handbook pages describe the direct-runtime lifecycle and boundaries in architecture-neutral terms unchanged by this release. |
| Root `README.md` | **verified current** | The version, what's-new narrative (runtime 4.0.6 and the Intel second architecture), and release link were refreshed in the distribution PR and verified by the release-cut consistency gates. |
| `plugins/agent-collab/README.md` | **verified current** | The package reference describes host-keyed artifact selection across the two per-architecture bundles and the unchanged one-process lifecycle shipped in 6.1.1. |
| Generated `CHANGELOG.md` | **verified current** | The release flow compiled the v6.1.1 entry; this post-release closeout leaves generated history unchanged. |

## Historical v6.0.6 release closeout snapshot

The following public and host evidence was reconciled on 2026-08-18. It is a
dated snapshot, not a permanent “latest version” badge.

| Observation | Status | Interpretation |
| --- | --- | --- |
| The signed annotated [`v6.0.6` tag](https://github.com/sumitake/agent-collab/releases/tag/v6.0.6) identifies public commit `1d6ae7a0921e29133eb405e73ffbe820b5c7080c`. | published | The immutable source contains package version 6.0.6 and the provider runtime 4.0.5 bundle (native ACP carriers for Grok and OpenCode with display-drift tolerance, the tagless-catalog fallback ladder, fail-safe failure envelopes, and the repaired zero-inference readiness path that caused the v6.0.5 rollback). |
| The exact-tag [`release.yml` run](https://github.com/sumitake/agent-collab/actions/runs/32143886259) completed successfully and the release is published, non-draft, and non-prerelease. | published | The signed tag and GitHub Release planes agree; neither repository state nor tag existence alone was used as publication proof. |
| The release contains exactly `agent-collab.v6.0.6.plugin`, `agent-collab.v6.0.6.plugin.sha256`, and `agent-collab-v6.0.6.spdx.json`. Their SHA-256 values are `6d74b28b8f659627bf3f2b116183f5407a37feb76b5671f1a51a2e358927f03c`, `a2f6540cbf03cdbea78aa211a1b51c135c2796c29cf72c81be74f2a5a23886a0`, and `23ea532078c1fb3189c4f9ffff0f1a9f5e8c4f4d701f1c5ec210e3c63e9879b3`. The released archive is byte-identical to the locally built commit-bound qualification archive. | verified release evidence | The archive, checksum, and SPDX assets were verified against the exact release object. This does not by itself prove installation on a host. |
| The generated `CHANGELOG.md` contains the compiled v6.0.6 entry (and the intervening v6.0.2–v6.0.5 line, including the v6.0.5 rollback-defect record). | verified current | Generated release history agrees with the tag and package bytes; this closeout does not rewrite generated history or a signed release. |
| All four primary hosts — Claude, Codex, Antigravity, and Grok — installed 6.0.6 through their supported plugin CLIs, and every installed tree matched the released archive byte-for-byte (only host-generated cache files excluded). Provider-free readiness from the installed coordinator returned a typed zero-model snapshot with confirmed cleanup (54 candidates ready across 12 actions; only known host-local Codex native-CLI routes degraded). | installed and provider-free ready on the observed hosts | This proves exact installation and readiness mechanics on those hosts at that time. It does not guarantee future provider authentication, quota, semantic quality, or another host's state. |
| One consumed post-install canary per migrated ACP carrier returned a receipted, content-correct result with repository-read evidence and confirmed cleanup (Grok over `grok_cli`; OpenCode over `opencode_go`). | activation qualified | Both migrated native ACP carriers executed end-to-end on the installed release. This does not extend to unmigrated carriers or future requests. |
| Provider-specific and host-specific predecessor packages | retired | Migration and regression tests block their return as active packages or rollback targets. |

The public repository may advance after this immutable release tag for the
documentation closeout or later work. Re-check the tag, release, assets, host
inventory, and readiness plane before making a new release or activation claim.

### v6.0.6 closeout determinations

| Public surface | Determination | Closeout result |
| --- | --- | --- |
| `docs/architecture/` | **updated current** | This status snapshot records the v6.0.6 release and four-host activation; the remaining handbook pages describe the direct-runtime lifecycle and boundaries unchanged by this release. |
| Root `README.md` | **verified current** | The version, what's-new narrative (runtime 4.0.5 repairs and carrier hardening), and release link were refreshed in the distribution PR and verified by the release-cut consistency gates. |
| `plugins/agent-collab/README.md` | **verified current** | The package reference describes the exact coordinator request, response union, manifest, and one-process lifecycle shipped in 6.0.6. |
| Generated `CHANGELOG.md` | **verified current** | The release flow compiled the v6.0.6 entry; this post-release closeout leaves generated history unchanged. |

## Historical v6.0.1 release closeout snapshot

The following public and host evidence was reconciled on 2026-08-13. It is a
dated snapshot, not a permanent “latest version” badge.

| Observation | Status | Interpretation |
| --- | --- | --- |
| The signed annotated [`v6.0.1` tag](https://github.com/sumitake/agent-collab/releases/tag/v6.0.1) identifies public commit `a49871ac8ea19062f177d8598c9dcc3a751ab306`. | published | The immutable source contains package version 6.0.1 and the exact schema-4, runtime-protocol-4, native-contract-4 activation manifest and Darwin arm64 bundle qualified for v6. |
| The exact-tag [`release.yml` run](https://github.com/sumitake/agent-collab/actions/runs/31712058768) completed successfully and the release is published, non-draft, and non-prerelease. | published | The signed tag and GitHub Release planes agree; neither repository state nor tag existence alone was used as publication proof. |
| The release contains exactly `agent-collab.v6.0.1.plugin`, `agent-collab.v6.0.1.plugin.sha256`, and `agent-collab-v6.0.1.spdx.json`. Their SHA-256 values are `4cd0670e27dc951d060d381621c4116f614ae0f897aa62b9c4408f7e2b0b2960`, `c107624b04186ed8c077aa976957f6b200311e996396c440ceb000f1d8614de9`, and `729c0f3a782a3746043e94abe5bab71624dcef11911f58b186b57d57ac3d92ac`. | verified release evidence | The archive, checksum, and SPDX assets were verified against the exact release object. This does not by itself prove installation on a host. |
| The generated `CHANGELOG.md` contains the compiled v6.0.0 major-contract entry and the v6.0.1 provider-free readiness/release-authority correction. | verified current | Generated release history agrees with the tag and package bytes; this closeout does not rewrite generated history or a signed release. |
| Fresh Codex and Claude host processes reported `agent-collab@agent-collab` 6.0.1 enabled, and Antigravity reported the current shared package import. Across all three package roots, the manifest, runtime bundle, entrypoint, wire, coordinator, and runtime-client bytes matched the public release source. Provider-free readiness returned valid typed snapshots with zero model calls and confirmed cleanup. | installed and provider-free ready on the observed host | This proves exact installation and readiness mechanics on that host at that time. It does not guarantee future provider authentication, quota, semantic quality, or another host's state. |
| The release promotion canary used exactly three one-shot native calls and produced one grounded mechanical success plus two clean ungrounded advisories, with source invariance and cleanup confirmed and no mechanical veto. | mechanically qualified | Model prose, tool choice, and advisory grounding did not become release authority; deterministic fixtures retain exhaustive route coverage. |
| Provider-specific and host-specific predecessor packages | retired | Migration and regression tests block their return as active packages or rollback targets. |

The public repository may advance after this immutable release tag for the
documentation closeout or later work. Re-check the tag, release, assets, host
inventory, and readiness plane before making a new release or activation claim.

### v6.0.1 closeout determinations

| Public surface | Determination | Closeout result |
| --- | --- | --- |
| `docs/architecture/` | **updated current** | The v6 status snapshot, direct-runtime lifecycle, three-call mechanical canary, and schema/protocol-4 activation boundary agree with the published release. |
| Root `README.md` | **updated current** | The overview, current version, release link, capabilities, lifecycle links, and security boundary agree with v6.0.1. |
| `plugins/agent-collab/README.md` | **verified current** | The package reference already describes the exact v6 coordinator request, advisory union, manifest, protocol, and one-process lifecycle. |
| Generated `CHANGELOG.md` | **verified current** | The release flow compiled the v6.0.0 and v6.0.1 entries; this post-release closeout leaves generated history unchanged. |

## Historical v5.0.0 release closeout snapshot

The following public evidence was reconciled on 2026-08-11. It is a dated
snapshot, not a permanent “latest version” badge.

| Observation | Status | Interpretation |
| --- | --- | --- |
| The signed annotated [`v5.0.0` tag](https://github.com/sumitake/agent-collab/releases/tag/v5.0.0) identifies public commit `c85382f11ef68bdca8deedf53c6865838bba1fbf`. | published | The immutable release source contains package version 5.0.0, one unified package, the schema-4 activation manifest, and its manifest-listed Darwin arm64 bundle. |
| The exact-tag [`release.yml` run](https://github.com/sumitake/agent-collab/actions/runs/31479240561) completed successfully and the release is published, non-draft, and non-prerelease. | published | The tag and GitHub Release planes agree; tag existence alone was not used as publication proof. |
| The release contains exactly `agent-collab.v5.0.0.plugin`, `agent-collab.v5.0.0.plugin.sha256`, and `agent-collab-v5.0.0.spdx.json`. The checksum file verifies archive SHA-256 `25b74e4ba72d3dcdd77b476f546bc415627f02c8d3290f7ea0b3e7050d3ec4d4`. | verified release evidence | The archive, checksum, and SPDX planes were downloaded and checked together. This does not by itself prove installation on a host. |
| The generated `CHANGELOG.md` contains the compiled `agent-collab 5.0.0` entry describing the direct-runtime activation and its schema-4/runtime-protocol-3/native-contract-4 boundary. | verified current | Generated release history agrees with the tagged package and release assets; the closeout does not hand-edit it. |
| On one supported macOS arm64 verification host, both Codex and Claude package inventories reported `agent-collab@agent-collab` 5.0.0 enabled. Signed package members matched the release source, and provider-free migration doctor plus zero-inference readiness checks succeeded. | installed and provider-free ready on the observed host | This proves that installation and the direct-runtime readiness boundary worked on that host at that time. It does not guarantee future provider authentication, quota, or semantic outcomes, and a pre-existing UI session still needs a new task/session to load newly installed skills. |
| Provider-specific and host-specific predecessor packages | retired | Migration and regression tests block their return as active packages or rollback targets. |

The public repository may advance after the immutable release tag for this
documentation closeout or later work. Re-check the tag, release, assets, host
inventory, and readiness plane before making a new release or activation
claim.

### v5.0.0 closeout determinations

| Public surface | Determination | Closeout result |
| --- | --- | --- |
| `docs/architecture/` | **updated current** | The status snapshot, v5 direct-runtime lifecycle, and schema-4 activation boundary now agree with the published release. |
| Root `README.md` | **updated current** | The overview, current version, install command, release link, and closeout pointer agree with v5.0.0. |
| Generated `CHANGELOG.md` | **verified current** | The release flow compiled the v5.0.0 activation entry at the tagged commit; this post-release closeout leaves generated history unchanged. |

## Source-priority rule

Use the narrowest evidence that answers the question:

1. For the current public repository contract, inspect merged source,
   manifests, generated outputs, and focused tests.
2. For a published release, inspect the signed tag, release record, assets, and
   release evidence together.
3. For an installed package, inspect that host's plugin inventory after a new
   session starts.
4. For native-route readiness, use the provider-free migration/readiness
   surfaces from the selected package.
5. For a proposal or historical rationale, use its design or review record only
   after labeling it proposed or historical.

## Common category errors

- **“It is in the manifest, so it is active.”** The manifest advertises a
  package contract. Host selection and readiness are additional evidence.
- **“The version is on `main`, so it is released.”** Repository state is not a
  GitHub release or installed-host observation.
- **“The tag exists, so release assets exist.”** Tags and GitHub releases are
  separate objects.
- **“The skill is installed, so its provider is available.”** Skills remain
  discoverable when the corresponding route returns typed unavailable.
- **“Safe mode means the old package is restored.”** Safe mode disables model
  execution; retired packages remain retired.
- **“A green compliance trace proves the quoted review was genuine.”** The
  public gate validates evidence form. Human and independent-agent review still
  establish substance.

## Updating the snapshot

When source, release, or installation state changes:

1. Record the exact evidence plane and date.
2. Update only the row that the new evidence proves.
3. Preserve older facts as historical when they remain useful.
4. Do not promote repository-only behavior to installed/active without a host
   observation.
5. Keep operational detail coarse. Describe readiness and activation at the
   contract level (for example "the supported hosts" and "the advertised
   contracts") without enumerating host fleets, internal route counts, or
   private-runtime mechanism names; existing rows remain as recorded history.
   The fragment-disclosure boundary in
   [`changelog.d/README.md`](../../changelog.d/README.md) applies to snapshot
   prose as well.
6. Re-run the link, generated-source, release-consistency, and sanitization
   checks described in [Repository and release architecture](repository-and-release.md).
