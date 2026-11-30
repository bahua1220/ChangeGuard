# Sprint 3: Integration, Detection Feature & Final Delivery
**Time Range**: 09 November 2026 – 29 November 2026 (Project Week 10 – Week 12)
**Sprint Goal**: Complete full system integration, deliver Sprint management and comparison features, implement the bounded omission detector, resolve identified defects, and prepare the final release with full testing and documentation.
**Team Members**: All 8 ChangeGuard team members
**Total Estimated Effort**: 107 person-hours
**Sprint Backlog Items**: Integration + 3 major features + defect repair + delivery preparation

---

## 1. Sprint Backlog (Detailed Task Breakdown)

### 1.1 Integration & Interface Alignment
| Task ID | Task Description | Assignee | Estimated Effort | Status | Completion Week |
|---------|------------------|----------|------------------|--------|-----------------|
| S3-T01 | Align reporting data structures with interface data contracts to eliminate duplicate definitions | Run Li (M3), Yao Chen (M1) | 8 h | Done | Week 10 |
| S3-T02 | Integrate mining, storage, analytics, dashboard and reporting modules into unified build | Run Li (M3), all module owners | 10 h | Done | Week 11 |
| S3-T03 | Resolve dependency version conflicts and environment compatibility issues | Nanxi Liu (M6), Yufei Chen (M2) | 6 h | Done | Week 11 |
| S3-T04 | Prepare reproducible test fixtures and controlled Git repositories for regression testing | Yang Lu (M8) | 6 h | Done | Week 10 |
| S3-T05 | Establish shared GitHub repository and organize source code directory structure | Nanxi Liu (M6) | 5 h | Done | Week 12 |

### 1.2 Sprint Management & Comparison Module
| Task ID | Task Description | Assignee | Estimated Effort | Status | Completion Week |
|---------|------------------|----------|------------------|--------|-----------------|
| S3-T06 | Implement persistent Sprint definition storage with unique names per repository | Xinyuan Li (M7) | 8 h | Done | Week 12 |
| S3-T07 | Implement Sprint-scoped report generation using saved date ranges | Xinyuan Li (M7), Yao Chen (M1) | 6 h | Done | Week 12 |
| S3-T08 | Implement two-period Sprint comparison: activity metrics, percentage changes and module differences | Xinyuan Li (M7) | 10 h | Done | Week 12 |
| S3-T09 | Implement comparison report export with Markdown format and reversed A/B validation | Xinyuan Li (M7) | 6 h | Done | Week 12 |
| S3-T10 | Handle edge cases: zero baseline percentage, identical ranges, empty period results | Xinyuan Li (M7), Yang Lu (M8) | 5 h | Done | Week 12 |

### 1.3 Bounded Omission Detector Module
| Task ID | Task Description | Assignee | Estimated Effort | Status | Completion Week |
|---------|------------------|----------|------------------|--------|-----------------|
| S3-T11 | Implement ancestor commit selection using graph reachability + snapshot intersection | Lu Feng (M5), Yufei Chen (M2) | 9 h | Done | Week 12 |
| S3-T12 | Implement transaction eligibility rules: MODIFY-only, merge exclusion, path stability checks | Lu Feng (M5) | 7 h | Done | Week 12 |
| S3-T13 | Implement co-change counting, support calculation and directional association scoring | Lu Feng (M5) | 8 h | Done | Week 12 |
| S3-T14 | Implement candidate ranking and threshold filtering (minimum support, minimum association) | Lu Feng (M5) | 6 h | Done | Week 12 |
| S3-T15 | Implement evidence display: trigger path, support count, association rate and supporting commit list | Lu Feng (M5), Baohe Li (M4) | 6 h | Done | Week 12 |
| S3-T16 | Implement omission inspection report export with full settings and limitation disclosures | Lu Feng (M5), Yao Chen (M1) | 5 h | Done | Week 12 |

### 1.4 Defect Repair & Reliability Improvement
| Task ID | Task Description | Assignee | Estimated Effort | Status | Completion Week |
|---------|------------------|----------|------------------|--------|-----------------|
| S3-T17 | Issue #4: Fix temporary Sprint state contaminating later comparison exports | Xinyuan Li (M7), Yang Lu (M8) | 6 h | Done | Week 12 |
| S3-T18 | Issue #5: Resolve loopback proxy interference with local HTTP test fixtures | Yang Lu (M8) | 3 h | Done | Week 12 |
| S3-T19 | Issue #6: Filter author identifiers from AI request payload and add outbound allow-list | Yao Chen (M1), Yang Lu (M8) | 5 h | Done | Week 12 |
| S3-T20 | Add abnormal-exit cleanup for test-owned state to prevent cross-suite leakage | Yang Lu (M8) | 5 h | Done | Week 12 |
| S3-T21 | Add AI evidence-reference validation: reject invalid commit/file identifiers before storage | Yao Chen (M1) | 6 h | Done | Week 12 |

### 1.5 Testing, Verification & Delivery Preparation
| Task ID | Task Description | Assignee | Estimated Effort | Status | Completion Week |
|---------|------------------|----------|------------------|--------|-----------------|
| S3-T22 | Expand automated test suite to cover Sprint, comparison and detector features | Yang Lu (M8) | 8 h | Done | Week 12 |
| S3-T23 | Implement browser acceptance test scripts for core end-to-end workflows | Yang Lu (M8) | 7 h | Done | Week 12 |
| S3-T24 | Perform synthetic detector controls: auth-only, paired-complete and unrelated targets | Lu Feng (M5), Yang Lu (M8) | 4 h | Done | Week 12 |
| S3-T25 | Run full regression suite on final integrated build and document results | Yang Lu (M8) | 5 h | Done | Week 12 |
| S3-T26 | Prepare final release package: source code, README, startup guide, test instructions | Nanxi Liu (M6) | 6 h | Done | Week 12 |
| S3-T27 | Archive weekly logs, design documents, test records and evaluation artifacts | Run Li (M3), all members | 4 h | Done | Week 12 |

---

## 2. Weekly Progress Breakdown

### Week 10 (09 Nov – 13 Nov)
Integration preparation and reliability planning were completed. The team mapped all module interface boundaries and identified core failure scenarios including unreachable repositories, partial history, empty selections and invalid model responses. Test planning was finalized, covering both normal end-to-end workflows and boundary failure cases. Reproducible test fixtures and controlled Git repositories were prepared. The reporting and interface data structure alignment work began, to eliminate duplicate definitions and ensure consistent statistics across screens and exports.

### Week 11 (16 Nov – 20 Nov)
Local integration was the central focus. The team brought all modules together into a unified build and performed consistency checks between repository records, chart values, commit details and exported reports. Dependency version conflicts and environment compatibility issues were identified and resolved. Module boundaries, interface compatibility and known defects were reviewed and documented. The team prepared test instructions and application startup documentation, and organized remaining check items for the shared repository consolidation phase. The decision was made to establish the shared GitHub repository and merge features through pull requests in Week 12.

### Week 12 (23 Nov – 29 Nov)
Final delivery week. The shared ChangeGuard GitHub repository was established on 25 November, and the MVP baseline was uploaded. PR #1 merged the same day, adding persistent Sprint definitions, Sprint-scoped reporting, changed-method locations and AI evidence-ID validation. PR #2 merged on 28 November, delivering the Sprint comparison feature with 71 automated tests and browser acceptance checks. The bounded omission detector was implemented locally and integrated through PR #3.

Three issues were resolved: temporary Sprint state leakage (Issue #4), loopback proxy test interference (Issue #5) and author-identifier disclosure in AI payloads (Issue #6). All fixes were merged through PR #7 and verified by consecutive regression runs. The final v0.4.1 build passed 99 automated tests and 7 browser verification scenarios, including abnormal-exit cleanup checks. All process documentation, weekly logs and evaluation artifacts were archived for final submission.

---

## 3. Risk Management

| Risk ID | Risk Description | Severity | Likelihood | Mitigation & Resolution | Status |
|---------|------------------|----------|------------|-------------------------|--------|
| R3-01 | Interface mismatches and dependency conflicts during full integration | High | High | Early interface alignment in Week 10; incremental merge through PRs with test gates | Resolved |
| R3-02 | Temporary test state leaking across test suites and corrupting results | Medium | High | Added ownership-scoped cleanup on normal and abnormal exits; verified by consecutive suite runs | Resolved |
| R3-03 | Local environment configuration (proxy, network) causing false test failures | Medium | Medium | Bypassed proxy for loopback test addresses; documented environment requirements | Resolved |
| R3-04 | AI request payload transmitting unintended metadata without user awareness | High | Medium | Implemented outbound allow-list filtering; added consent renewal on scope changes | Resolved |
| R3-05 | Detector producing recommendations without sufficient historical support | Medium | High | Enforced minimum support and association thresholds; added explicit insufficient-history state | Resolved |
| R3-06 | Late feature addition risking delivery deadline | Medium | Medium | Scoped detector to bounded deterministic rules only; scheduled evaluation as separate follow-up work | Mitigated |

---

## 4. Sprint Review & Retrospective

### 4.1 Sprint Review Outcomes
- **Planned major deliverables**: 5 (integration, Sprint management, comparison, detector, final release)
- **Completed major deliverables**: 5
- **Final test results**: 99 automated tests passed; 7 browser verification scenarios passed; 3/3 synthetic detector controls passed
- **Acceptance criteria met**:
  - Full end-to-end workflow runs stably from repository input to report export
  - Sprint definitions persist and comparison produces consistent results
  - Detector produces traceable suggestions with explicit support counts and limitations
  - All three identified issues are fixed and covered by regression tests
  - Release package and documentation are complete and reproducible

### 4.2 Retrospective: What Went Well
- PR-based integration with test gates prevented broken code from reaching main
- Structured issue tracking made defect resolution and verification traceable
- Layered testing (unit, integration, browser) caught different categories of problems
- Late-added detector feature was delivered within scope through careful boundary control

### 4.3 Retrospective: What Could Be Improved
- Shared repository was established late, losing earlier commit history visibility
- Evaluation scope was limited due to delivery timeline pressure
- No formal user-study or usability evaluation was conducted within the project period
- Technical debt remains in the monolithic app.py module and repeated synchronous computations

### 4.4 Post-Project Follow-up Items
- Expand evaluation with more repositories and comparative usability testing
- Refactor monolithic interface module into smaller components
- Add continuous integration and automated release checks
- Investigate threshold sensitivity and structural signals for the detector

---

## 5. Sprint Deliverables & Artifacts
1. Fully integrated ChangeGuard v0.4.1 application
2. Persistent Sprint management and two-period comparison feature
3. Bounded co-change omission detector with evidence display
4. AI evidence-reference validation and outbound payload filtering
5. Complete automated test suite (99 cases) and browser acceptance scripts (7 scenarios)
6. Defect tracking records with root-cause analysis and verification results
7. Final release package with README, startup guide and test instructions
8. Full project documentation archive: weekly logs, sprint plans, design docs, evaluation records

---

## 6. Burndown Summary
At the start of Sprint 3, 3 delivery items remained from the full project scope. Two items were completed in Week 12 (Sprint comparison + detector with verification), bringing the remaining count to zero by the 29 November cutoff. The flat segment between Weeks 9 and 11 reflects integration and repair work that did not add new named delivery items but was essential for release quality. The final burndown reaches zero at the end of Week 12, matching the defined implementation scope for the project.
