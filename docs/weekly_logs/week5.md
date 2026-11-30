# Week 5
Date range: 28 Sep 2026 ~ 02 Oct 2026
Team members attended: Yufei Chen, Run Li, Baohe Li, Yang Lu

## 1. Weekly Goal
Implement basic local prototype, verify repository mining output quality, conduct initial architecture review.

## 2. Completed Work
- Built minimal prototype covering repository input to raw commit and file-change record extraction.
- Validated availability of core fields: author, timestamp, file path, change-type statistics, line addition/deletion counts.
- Performed architecture review: check whether current architecture can satisfy main user workflow; documented extraction-related and environment-related risks.

## 3. Task Allocation
- Yufei Chen: implement prototype mining pipeline
- Run Li: inspect extracted dataset quality and consistency
- Baohe Li: test end-to-end prototype invocation
- Yang Lu: list known environment and extraction edge-case issues

## 4. Blockers & Risks
- No unified handling rules for date-range filtering, author identity normalization, module grouping and incomplete repository history.

Discussion & solution: Define consistent processing rules in Week 6 data-processing module.

## 5. Next Week Plan
- Refine data-processing and filtering layer.
- Define consistent rules for date ranges, author normalization, module grouping and incomplete repository-history scenarios.

## 6. Attachments
- Local prototype run screenshot
- Raw mined commit record sample screenshot
- Burndown chart snapshot (Week 5)
- Task board screenshot
