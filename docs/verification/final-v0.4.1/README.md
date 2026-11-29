# Final v0.4.1 integration verification

Date: 29 November 2026. Version: `0.4.1-mvp.20261129`.

This verification combines the v0.4 feature branch at `42f62c70f262d626c09cd15fd12b7479e80f504a` with main at `62d4a4f0d8bb9f2b56475b3e76eae1b62fb5a14e`. It retains omission detection, architecture documentation, Sprint/comparison cleanup and AI payload/disclosure fixes. Implementation and verification were performed with Codex assistance.

## Conflict resolution

The actual merge had content conflicts only in `README.md` and `CHANGELOG.md`. The resolution keeps both the omission workflow and the AI-disclosure/Sprint regression commands. The release version, team startup note and architecture's outgoing-data description were aligned to this integration. Historical evidence is retained under its original directories.

## Newly executed checks

- Windows / Python 3.12.7: **99 pytest cases passed in 44.59 seconds**.
- Core browser workflow: demo, charts, author/file views, diff, report download, filtering and empty state passed.
- Sprint create/edit/delete/persistence, then comparison on the same store: passed.
- Omission browser workflow: positive suggestion, supporting history, Markdown export and complete/unrelated controls passed.
- AI disclosure browser workflow: filtered/unfiltered actual local HTTP requests, no sending before consent and fresh consent after changing Sprint passed.
- Injected failure after creating a temporary Sprint: expected nonzero exit; ownership-scoped cleanup succeeded. The immediately following comparison suite passed; the final store contained no test-owned Sprint.
- Synthetic detector regression: 3/3 functional controls passed. Two masked cases: rules Hit@1=2/2, frequency Hit@1=0/2, both Hit@5=2/2. This is synthetic recovery, not real-defect accuracy.
- `git diff --check` and absence of unresolved conflict entries checked before publishing.

The seven browser scenario records include the expected failure-injection scenario. Its exit code 1 is not an unexpected product failure. Exact logs and the post-test store are included. Runtime source hashes identify the code tested before the final commit exists.

## Scope and limitations

Tests ran against an isolated server and synthetic store on port 8514, not the user's analysis data. No paid model request or new real-repository performance benchmark was run. Historical real-repository performance and AI-content experiments keep their original versions and dates. This verification does not establish broad usability or semantic completeness.

Windows server stderr also emitted untimestamped asyncio connection-reset callback tracebacks. Browser assertions and result persistence still completed. They are not presented as a fully error-free server log; the unmodified stderr is retained in the local final-delivery evidence archive.

This directory records local verification, not a GitHub Actions CI run or invented human sign-off. Architecture rationale reviews remain separate from passing software checks.
