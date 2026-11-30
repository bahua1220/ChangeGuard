# Sprint 2: Data Processing & Visualization Explorer
**Time Range**: 12 October 2026 – 06 November 2026 (Project Week 6 – Week 9)
**Sprint Goal**: Implement multi-dimensional data filtering, build the interactive analysis dashboard, deliver the file and commit explorer, and complete the factual report export framework.
**Team Members**: All 8 ChangeGuard team members
**Total Estimated Effort**: 98 person-hours
**Sprint Backlog Items**: 3 new core modules + 1 report framework

---

## 1. Sprint Backlog (Detailed Task Breakdown)

### 1.1 Data Processing & Filtering Module
| Task ID | Task Description | Assignee | Estimated Effort | Status | Completion Week |
|---------|------------------|----------|------------------|--------|-----------------|
| S2-T01 | Implement date-range filtering with inclusive boundaries and timezone normalization | Run Li (M3) | 8 h | Done | Week 6 |
| S2-T02 | Implement author-based filtering with normalized email identity mapping | Run Li (M3) | 6 h | Done | Week 6 |
| S2-T03 | Implement module-level filtering based on first-level directory grouping | Run Li (M3) | 5 h | Done | Week 6 |
| S2-T04 | Handle edge cases: empty filter results, timezone offset shifts, and commits spanning multiple modules | Run Li (M3), Yang Lu (M8) | 6 h | Done | Week 6 |
| S2-T05 | Ensure all downstream views share the same filtered dataset to avoid inconsistent totals | Run Li (M3) | 4 h | Done | Week 6 |

### 1.2 Dashboard Visualization Module
| Task ID | Task Description | Assignee | Estimated Effort | Status | Completion Week |
|---------|------------------|----------|------------------|--------|-----------------|
| S2-T06 | Implement commit-count timeline chart with configurable granularity | Baohe Li (M4) | 7 h | Done | Week 7 |
| S2-T07 | Implement code churn chart: additions, deletions and total churn over time | Baohe Li (M4) | 6 h | Done | Week 7 |
| S2-T08 | Implement module-level activity bar chart and frequently-modified file ranking table | Baohe Li (M4) | 6 h | Done | Week 7 |
| S2-T09 | Implement developer activity view: per-author commit count, affected files and involved modules | Baohe Li (M4) | 7 h | Done | Week 7 |
| S2-T10 | Add clear captions distinguishing observable activity from effort or performance judgments | Baohe Li (M4), Run Li (M3) | 3 h | Done | Week 7 |
| S2-T11 | Verify chart totals against underlying filtered records to ensure numerical consistency | Yang Lu (M8) | 5 h | Done | Week 7 |

### 1.3 File & Commit Explorer Module
| Task ID | Task Description | Assignee | Estimated Effort | Status | Completion Week |
|---------|------------------|----------|------------------|--------|-----------------|
| S2-T12 | Implement file-level activity list with sorting by commit count and churn | Baohe Li (M4) | 8 h | Done | Week 8 |
| S2-T13 | Implement commit detail view: commit message, author, timestamp and changed file list | Baohe Li (M4) | 7 h | Done | Week 8 |
| S2-T14 | Implement text diff display for modified files with truncation notification for large diffs | Baohe Li (M4) | 6 h | Done | Week 8 |
| S2-T15 | Handle edge cases: renamed files, deleted files, binary files and unavailable diffs | Baohe Li (M4), Yufei Chen (M2) | 5 h | Done | Week 8 |
| S2-T16 | Implement drill-down interaction: from frequently-changed file → related commits → diff view | Baohe Li (M4) | 5 h | Done | Week 8 |

### 1.4 Report Export Framework
| Task ID | Task Description | Assignee | Estimated Effort | Status | Completion Week |
|---------|------------------|----------|------------------|--------|-----------------|
| S2-T17 | Implement factual statistics report generation with scope metadata | Yao Chen (M1) | 8 h | Done | Week 9 |
| S2-T18 | Include activity metrics, module breakdown, top files and developer summary in exports | Yao Chen (M1) | 6 h | Done | Week 9 |
| S2-T19 | Implement Markdown export format with consistent number formatting and escaping | Yao Chen (M1) | 5 h | Done | Week 9 |
| S2-T20 | Design optional AI summary adapter skeleton with evidence-reference structure | Yao Chen (M1) | 6 h | Done | Week 9 |
| S2-T21 | Define failure fallback behavior: retain full factual report when AI generation fails | Yao Chen (M1) | 4 h | Done | Week 9 |

### 1.5 Testing & Integration Preparation
| Task ID | Task Description | Assignee | Estimated Effort | Status | Completion Week |
|---------|------------------|----------|------------------|--------|-----------------|
| S2-T22 | Write unit tests for filtering logic: boundary dates, empty results, multi-module commits | Yang Lu (M8) | 6 h | Done | Week 8 |
| S2-T23 | Write consistency checks between chart totals and underlying commit records | Yang Lu (M8) | 5 h | Done | Week 9 |
| S2-T24 | Perform integration review across modules and identify interface mismatch risks | Run Li (M3), all module owners | 4 h | Done | Week 9 |
| S2-T25 | Document known limitations and edge-case behavior for end-of-sprint review | Run Li (M3) | 3 h | Done | Week 9 |

---

## 2. Weekly Progress Breakdown

### Week 6 (12 Oct – 16 Oct)
The data processing and filtering layer was fully implemented. The team defined inclusive date boundary rules and standardized timezone handling to ensure consistent selection results across different local environments. Author identity normalization and module-level grouping rules were formalized. Particular attention was paid to commits touching multiple modules, with an explicit counting rule that counts the commit once but includes only lines from the selected module. The testing team drafted boundary cases for empty date ranges, timezone offsets and edge timestamps.

### Week 7 (19 Oct – 23 Oct)
The core dashboard views were built. Four main visualization panels were delivered: commit timeline, code churn chart, module activity bar chart and frequently-modified file ranking. The developer activity view was implemented, showing per-author commit counts, affected file sets and involved modules. The team explicitly separated observable repository activity from any judgment of effort, quality or individual performance in all chart captions. Numerical consistency checks confirmed that all chart totals matched the underlying filtered records.

### Week 8 (26 Oct – 30 Oct)
The file and commit explorer was completed. Users can now start from a frequently-changed file path, view all related commits, and drill down to individual text diffs. Edge cases including renamed files, deleted paths, binary files and truncated large diffs were handled with explicit user-facing notifications. The testing team added unit tests for rename scenarios, empty selections and missing diff cases. The team identified one integration gap: the explorer was not yet connected to the global shared filter, so totals could diverge from the dashboard.

### Week 9 (02 Nov – 06 Nov)
The report export framework and integration review were completed. The factual report generator produces Markdown exports containing scope metadata, activity statistics, module breakdowns and top-file rankings. The optional AI summary adapter skeleton was implemented with evidence-reference structure and graceful failure fallback. The full integration review identified interface alignment issues between the reporting layer and the interface data structures, which were scheduled for resolution in Sprint 3. The end-of-sprint review confirmed that all core visualization and exploration features were delivered, and set integration, Sprint management and the omission detector as Sprint 3 priorities.

---

## 3. Risk Management

| Risk ID | Risk Description | Severity | Likelihood | Mitigation & Resolution | Status |
|---------|------------------|----------|------------|-------------------------|--------|
| R2-01 | Inconsistent totals between dashboard charts and explorer views | High | Medium | Enforced shared filtered dataset across all views; added automated consistency checks | Resolved |
| R2-02 | Timezone and date boundary ambiguity producing different results on different machines | Medium | High | Defined inclusive boundary rules and timezone normalization; added test cases for DST and offset shifts | Resolved |
| R2-03 | File renames breaking path-based statistics and explorer navigation | Medium | Medium | Documented rename behavior explicitly in the interface; added separate old/new path display | Mitigated |
| R2-04 | Report data structures diverging from interface data structures | Medium | High | Identified during integration review; scheduled alignment work for Sprint 3 | Resolved in Sprint 3 |
| R2-05 | Large diffs causing interface slowdown or rendering failures | Low | Medium | Implemented diff truncation with user notification and size limits | Resolved |

---

## 4. Sprint Review & Retrospective

### 4.1 Sprint Review Outcomes
- **Planned core modules**: 4 (filtering, dashboard, explorer, report framework)
- **Completed core modules**: 4
- **Completion rate**: 100% for core features; integration alignment identified as follow-up work
- **Acceptance criteria met**:
  - Multi-dimensional filtering works consistently across all views
  - Dashboard charts display verified activity statistics
  - File-to-commit drill-down workflow is functional
  - Factual Markdown report export produces consistent results
  - AI adapter skeleton with failure fallback is structurally ready

### 4.2 Retrospective: What Went Well
- Shared filter design prevented repeated data processing logic across pages
- Explicit edge-case handling improved robustness for rename and empty-selection scenarios
- Numerical consistency checks caught counting discrepancies before integration
- Modular development allowed parallel work on visualization and reporting

### 4.3 Retrospective: What Could Be Improved
- Interface-data alignment was reviewed late, leaving structural debt for Sprint 3
- Browser-level end-to-end tests were not yet introduced, relying only on unit tests
- Usability of the combined dashboard + explorer workflow has not been evaluated with external users

### 4.4 Action Items for Sprint 3
- Align reporting and interface data structures during early integration
- Introduce browser-level acceptance test scripts for end-to-end workflow verification
- Prepare reproducible test fixtures for integration and regression testing
- Add Sprint definition persistence and comparison functionality

---

## 5. Sprint Deliverables & Artifacts
1. Multi-dimensional filtering layer (date, author, module) with edge-case handling
2. Interactive analysis dashboard with four core chart views
3. File and commit explorer with drill-down diff inspection
4. Factual Markdown report export framework
5. Optional AI summary adapter skeleton with evidence-reference structure
6. Filtering and consistency unit test suite
7. Integration review report with identified interface gaps and follow-up plan
8. Updated user guide and known-limitations documentation

---

## 6. Burndown Summary
At the start of Sprint 2, 6 delivery items remained from the full project scope. By the end of Week 9, 3 more items were completed (filtering, dashboard/explorer, report framework), leaving 3 remaining. Progress followed a relatively steady weekly cadence, with one major delivery item completed per week. The integration alignment work identified at the end of the sprint was carried forward as technical debt into Sprint 3, which is reflected as a flat segment in the overall project burndown between Weeks 9 and 10.
