# Issue #4 / #6 verification — 29 November 2026

Base: `9c5c0df72f21313ae5d14d4b746d3808b154c949` (main, v0.3.0).
This is a Codex-assisted implementation and local retest on Windows, using the
synthetic demo and a local HTTP model fixture. It is not a human usability study,
a paid-model evaluation, or an integrated retest of the separate open v0.4 PR.

## Issue #4: temporary Sprint cleanup and comparison state

The earlier metric-only deletion check could pass while a temporary Sprint
remained selected: its full demo range also contained 18 commits. The revised
test re-selects the renamed edit target, waits for its saved form, and checks
that deletion returns the selection to the custom range. An ownership-scoped
`finally` cleanup removes only this run's unique temporary names, including on
assertion failure. The script verifies that its database matches the local
server's persisted Sprint store and refuses remote-server cleanup.

The comparison view displays its A/B names and keys the download control to the
snapshot, selected definitions and filters. Acceptance waits for the selected
A/B names and checks downloaded content, not only the selector's visible value.

Final sequential runs used the same running application and SQLite store without
manual deletion between cases:

| Scenario | Result |
| --- | --- |
| Sprint CRUD/persistence browser suite, then comparison | Passed |
| Inject failure immediately after creating temporary Sprint | Expected exit 1; temporary item removed |
| Comparison immediately after injected failure | Passed |
| Original saved Sprint definitions before/after every run | Unchanged |

The standard export contains A = Sprint 1 and B = Sprint 2, 9/9 commits,
38/24 added lines and 1/7 deleted lines. Swapping A/B, selecting the same Sprint,
and filtering Bob (3/2 commits) passed as well. The existing `Team-existing Sprint`
is deliberately retained to check that unrelated definitions survive.

See `sequential-final-results.json`, the four browser logs, and `comparison-exports/`.
The nonzero injected-failure log is intentional and must be read with the stored
before/after equality check. Unit tests also cover failures before/after rename,
same-looking pre-existing items, and another repository's definitions.

## Issue #6: AI payload disclosure

`build_ai_payload` now constructs scope from an explicit field list. It excludes
author identifiers, report titles and saved Sprint metadata, while retaining
dates, timezone, modules, author-filter state and selected identity count. Local
reports still retain their original author/Sprint context. The input preview and
README describe actual outbound categories. Changed inputs, endpoint or model
name require fresh consent.

Two browser cases captured the actual JSON received by the local HTTP fixture:

| Author filter | Commits / identities in statistics | Scope author filter / selected count | Structured author identifiers |
| --- | --- | --- | --- |
| None | 18 / 3 | false / 0 | Absent |
| Alice | 7 / 1 | true / 1 | Absent |

Both cases verified no request before consent, exactly one request after the
consented button action, and fresh consent after switching to Sprint 1. Unit
HTTP tests also verify private title, Sprint name and local-path canaries are
absent, while local report context is unchanged. These checks used no paid model.

Raw repository text can still contain identifying or sensitive information.
The tool does not claim anonymization of commit messages, paths, method text or
diffs. A unit test explicitly retains an email canary in raw commit text, matching
the disclosed limitation.

See `ai-disclosure-results.json`, `outbound-audit.json` and `ai-disclosure.log`.
Canonical payload hashes use UTF-8 JSON with sorted keys and `ensure_ascii=False`.
Full synthetic request payloads and screenshots are retained in the local handoff
archive, not needed for normal application startup.

## Automated regression and reproducibility

`pytest -q`: **80 passed in 49.34 seconds** on this v0.3-based fix branch, including
nine new tests. This is test-suite elapsed time, not a mining performance result.
See `environment.json` and `pytest-final.log`.

In a separate checkout, install development dependencies, start the application,
and run the scripts from that checkout. The example server port is 8513:

```powershell
python -m streamlit run app.py --server.address 127.0.0.1 --server.port 8513 --server.headless true
# In a second terminal, using the same Python environment and checkout:
python -m pytest -q
python scripts/smoke_sprints.py --url http://127.0.0.1:8513
python scripts/smoke_comparison.py --url http://127.0.0.1:8513
python scripts/smoke_sprints.py --url http://127.0.0.1:8513 --fail-after-create
# Expected failure above; continue to check the following suite and store:
python scripts/smoke_comparison.py --url http://127.0.0.1:8513
python scripts/smoke_ai_disclosure.py --url http://127.0.0.1:8513
```

Scripts default to installed Edge; `--channel chrome` is also supported. For the
local HTTP fixture, configure process-local `NO_PROXY` / `no_proxy` to include
loopback addresses if the environment otherwise proxies local requests (Issue #5).
Text logs normalize the checkout path to `<CHECKOUT>`; test outcomes are preserved.

## Text for the course report

**Issue #4.** Sequential browser testing exposed temporary Sprint state that
could affect comparison export. We strengthened deletion checks, added cleanup
on abnormal test exit, and bound comparison downloads to the selected context.
The final retest ran the Sprint and comparison suites consecutively against one
store, including an injected failure. No test-owned Sprint remained, existing
definitions were unchanged, and exported names and statistics matched the
selected ranges.

**Issue #6.** Static inspection identified author-filter identifiers in nested AI
scope metadata. We replaced the direct context copy with an explicit outbound
field list and aligned the interface disclosure. Local HTTP capture and browser
tests verified the filtered and unfiltered requests, consent gating and renewed
consent after a range change. This reduces structured identity transmission;
raw repository text is still subject to user inspection before sending.

These are verified fix-branch results. Main-branch closure depends on integrating
the fix PR; the issues remain open until that integration.
