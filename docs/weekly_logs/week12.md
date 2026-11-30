# Week 12
Date range: 23 Nov 2026 ~ 29 Nov 2026
Team members attended: All ChangeGuard team members

## 1. Weekly Goal
Consolidate the shared GitHub repository, complete final feature iteration, integration testing and delivery preparation.

## 2. Completed Work
- Established the official shared ChangeGuard GitHub repository on 25 Nov 2026 and uploaded the MVP baseline.
- Merged PR #1 on 25 Nov: added persistent Sprint definitions, Sprint-scoped reporting, changed-method locations, and evidence-ID validation for AI summaries.
- Merged PR #2 on 28 Nov: added Sprint comparison feature with activity metrics, percentage changes, module charts, file comparison tables and Markdown export; passed 71 automated tests and browser acceptance checks.
- Implemented the bounded missing-change detection feature locally: learns file co-change patterns from ancestor commits, flags potentially omitted related files with supporting evidence.
- Completed final v0.4.1 integration: passed 99 automated tests and 7 browser verification scenarios, including abnormal-exit cleanup checks.
- Fixed Issues #4 (temporary Sprint state leakage), #5 (loopback proxy test interference) and #6 (AI payload author-identifier disclosure).

## 3. Task Allocation
- Nanxi Liu (M6): repository setup, release management and version tracking
- Xinyuan Li (M7): Sprint comparison implementation, PR tracking and merge
- Lu Feng (M5): co-change detector implementation and masked replay evaluation
- Yao Chen (M1): AI evidence validation fixes and final report export
- Yufei Chen (M2): mining layer integration and read-only adapter verification
- Run Li (M3): final integration coordination, architecture documentation and evaluation summary
- Baohe Li (M4): final UI polish and screenshot preparation
- Yang Lu (M8): full regression testing, browser verification suites and issue retest

## 4. Blockers & Risks
- Local proxy settings initially caused 2 HTTP test failures; resolved by bypassing proxy for loopback addresses.
- Temporary Sprint state from test suites contaminated later comparison exports; resolved by adding scoped cleanup logic.
- AI request payload initially included author identifiers without user disclosure; resolved by outbound allow-list filtering.

Discussion & solution: All three issues were fixed and verified before the final delivery cutoff; regression tests cover these scenarios to prevent recurrence.

## 5. Next Week Plan
- Collect real-repository performance and usability feedback for future iteration.
- Finalize demonstration materials and project deliverables.

## 6. Attachments
- GitHub repository main branch screenshot
- PR #1 / #2 merge record screenshot
- Final test run result screenshot (99 passed)
- Burndown chart snapshot (Week 12)
- Task board final state screenshot
