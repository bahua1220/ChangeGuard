# Week 7
Date range: 19 Oct 2026 ~ 23 Oct 2026
Team members attended: Baohe Li, Run Li, Yufei Chen, Xinyuan Li

## 1. Weekly Goal
Build dashboard visualization views, implement developer-activity statistics panel.

## 2. Completed Work
- Constructed core dashboard views: commit count statistics, code addition/deletion churn statistics, module-level activity chart, frequently-modified file ranking table.
- Implemented developer-activity view: per-author commit count, affected files and involved modules.
- Explicitly distinguished observable repository activity from judgments about development effort, code quality or individual performance in the presentation.

## 3. Task Allocation
- Baohe Li: implement dashboard page layout and chart rendering
- Run Li: supply standardized aggregated dataset for visualization
- Yufei Chen: verify data consistency between charts and raw records
- Xinyuan Li: prepare Sprint-related view skeleton

## 4. Blockers & Risks
- Users can only view aggregate statistics, but cannot drill down to the specific files and commits behind the numbers.

Discussion & solution: Extend the workflow from aggregate charts to individual file and commit exploration in Week 8.

## 5. Next Week Plan
- Extend the workflow from aggregate charts to individual files and commits.
- Enable users to inspect the original changes behind each statistical indicator.

## 6. Attachments
- Core dashboard page screenshot
- Developer activity view screenshot
- Burndown chart snapshot (Week 7)
- Task board screenshot

