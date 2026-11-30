# Sprint 1: Requirements Analysis & Architecture Prototype
**Time Range**: 12 September 2026 – 02 October 2026 (Project Week 2 – Week 5)
**Sprint Goal**: Finalize functional and non-functional requirements, complete technical stack selection and system architecture design, and deliver a runnable local repository-mining prototype that supports basic commit and file-change extraction.
**Team Members**: All 8 ChangeGuard team members
**Total Estimated Effort**: 92 person-hours
**Sprint Backlog Items**: 10 delivery items

---

## 1. Sprint Backlog (Detailed Task Breakdown)

### 1.1 Requirements Definition Module
| Task ID | Task Description | Assignee | Estimated Effort | Status | Completion Week |
|---------|------------------|----------|------------------|--------|-----------------|
| S1-T01 | Elicit and categorize functional requirements based on target user workflows | Run Li (M3) | 6 h | Done | Week 2 |
| S1-T02 | Define core user journeys: repository input → scope selection → activity review → report export | Yao Chen (M1) | 4 h | Done | Week 2 |
| S1-T03 | Analyze non-functional requirements: usability, reliability, maintainability, and analysis performance cost | Run Li (M3), Lu Feng (M5) | 5 h | Done | Week 2 |
| S1-T04 | Prioritize requirements into Must-have, Should-have and Could-have for the MVP scope | Run Li (M3), all members review | 3 h | Done | Week 2 |

### 1.2 Technical Investigation Module
| Task ID | Task Description | Assignee | Estimated Effort | Status | Completion Week |
|---------|------------------|----------|------------------|--------|-----------------|
| S1-T05 | Investigate PyDriller as the core repository-mining library, evaluate its support for commit metadata, file diffs and author information | Yufei Chen (M2) | 8 h | Done | Week 3 |
| S1-T06 | Compare candidate data-processing libraries: pandas vs. native Python data structures | Run Li (M3) | 4 h | Done | Week 3 |
| S1-T07 | Evaluate visualization frameworks: Plotly, Matplotlib and Streamlit built-in charts | Baohe Li (M4) | 5 h | Done | Week 3 |
| S1-T08 | Research optional AI summary generation schemes, including input limits, evidence traceability and failure fallback patterns | Yao Chen (M1) | 4 h | Done | Week 3 |
| S1-T09 | Evaluate persistence solutions: SQLite vs. JSON file storage vs. in-memory cache | Run Li (M3) | 4 h | Done | Week 3 |

### 1.3 Architecture & Interface Design Module
| Task ID | Task Description | Assignee | Estimated Effort | Status | Completion Week |
|---------|------------------|----------|------------------|--------|-----------------|
| S1-T10 | Design five-layer logical architecture: input, mining, processing, storage, visualization and reporting | Yufei Chen (M2), Run Li (M3) | 8 h | Done | Week 4 |
| S1-T11 | Define core data contract between mining layer and analysis layer, including commit record and file-change record schemas | Yufei Chen (M2), Run Li (M3) | 6 h | Done | Week 4 |
| S1-T12 | Design Streamlit UI page skeleton and navigation workflow: home → collection → dashboard → explorer → report | Baohe Li (M4) | 6 h | Done | Week 4 |
| S1-T13 | Design error handling and user notification mechanism for invalid input, unreachable repositories and partial history | Yufei Chen (M2), Baohe Li (M4) | 4 h | Done | Week 4 |
| S1-T14 | Draft Markdown report export structure and scope metadata fields | Yao Chen (M1) | 4 h | Done | Week 4 |

### 1.4 Prototype Implementation Module
| Task ID | Task Description | Assignee | Estimated Effort | Status | Completion Week |
|---------|------------------|----------|------------------|--------|-----------------|
| S1-T15 | Implement basic repository mining pipeline: local repository input → commit traversal → metadata extraction | Yufei Chen (M2) | 12 h | Done | Week 5 |
| S1-T16 | Implement file-change record extraction, including path, change type, added lines and deleted lines | Yufei Chen (M2) | 8 h | Done | Week 5 |
| S1-T17 | Build minimal local analysis workflow and output structured dataset for downstream verification | Run Li (M3) | 6 h | Done | Week 5 |
| S1-T18 | Perform field-level validation against independent Git commands to ensure extraction accuracy | Yang Lu (M8) | 5 h | Done | Week 5 |

### 1.5 Testing & Documentation Preparation
| Task ID | Task Description | Assignee | Estimated Effort | Status | Completion Week |
|---------|------------------|----------|------------------|--------|-----------------|
| S1-T19 | Draft unit test cases for mining module boundary conditions: empty repo, single commit, merge commits | Yang Lu (M8) | 4 h | Done | Week 5 |
| S1-T20 | Write prototype startup instructions and environment dependency documentation | Nanxi Liu (M6) | 3 h | Done | Week 5 |
| S1-T21 | Hold architecture review meeting and document design decisions and trade-offs | Run Li (M3), all members | 3 h | Done | Week 5 |

---

## 2. Weekly Progress Breakdown

### Week 2 (12 Sep – 18 Sep)
The team completed full requirements analysis. We mapped the end-to-end developer workflow from repository input to report export, and organized functional requirements around four core scenarios: activity overview, file exploration, commit inspection and summary export. Non-functional requirements including usability, reliability, maintainability and analysis cost were documented and prioritized. The team agreed on an MVP scope focused on observable Git evidence rather than semantic judgment, to keep the project bounded and auditable.

### Week 3 (14 Sep – 18 Sep)
Technical investigation was the focus of this week. The mining group evaluated PyDriller’s capabilities in commit traversal, file diff extraction and method-level metadata, and confirmed it could support the core extraction requirements. The visualization group compared Plotly, Matplotlib and Streamlit native components, and selected Plotly for interactive dashboard views. The report group investigated AI summary patterns and identified evidence traceability and graceful failure as essential design constraints. The team also compared persistence solutions and selected SQLite for snapshot storage to support repeatable analysis.

### Week 4 (21 Sep – 25 Sep)
Architecture design was completed. The team defined a five-layer logical architecture and formalized the data contract between the mining layer and the analysis layer. The UI team produced page wireframes for the full workflow, and the report team defined the export structure with scope metadata, statistics and evidence references. The design review identified one major risk: inconsistent data formats across modules could cause integration failures later. The team resolved this by agreeing on a shared record schema before implementation began.

### Week 5 (28 Sep – 02 Oct)
The basic local prototype was delivered. The mining module successfully extracted commit metadata and file-change records from local test repositories. The analysis team validated the output against independent Git numstat commands and confirmed field-level accuracy. The testing team drafted boundary test cases for empty repositories, single-commit histories and merge commit scenarios. The end-of-sprint review confirmed that the prototype satisfied the core extraction goal, and identified date-range filtering, timezone handling and module grouping as the key tasks for Sprint 2.

---

## 3. Risk Management

| Risk ID | Risk Description | Severity | Likelihood | Mitigation & Resolution | Status |
|---------|------------------|----------|------------|-------------------------|--------|
| R1-01 | Unclear requirement boundaries may lead to scope creep | Medium | High | Formalized Must-have/Should-have/Could-have prioritization; all scope changes require team review | Resolved |
| R1-02 | PyDriller may have untested edge cases on shallow clones, renames and binary files | Medium | Medium | Reserved validation time in Week 5; documented known limitations in prototype notes | Mitigated |
| R1-03 | Inconsistent data structures across modules may cause integration failures | High | Medium | Defined shared data contract before implementation; cross-member review of record schemas | Resolved |
| R1-04 | Team members have varying familiarity with Streamlit and PyDriller | Low | Medium | Shared technical investigation notes; arranged peer support for implementation phase | Mitigated |

---

## 4. Sprint Review & Retrospective

### 4.1 Sprint Review Outcomes
- **Planned delivery items**: 4 (requirements definition, technical selection, architecture design, basic prototype)
- **Completed delivery items**: 4
- **Completion rate**: 100%
- **Acceptance criteria met**:
  - Functional and non-functional requirements documented and prioritized
  - Technical stack selected and validated on small test repository
  - Layered architecture and data contract formally defined
  - Local prototype extracts commit and file-change records with verified accuracy

### 4.2 Retrospective: What Went Well
- Clear division of responsibilities reduced duplicated work
- Technical investigation completed early enough to inform architecture decisions
- Data contract agreement before implementation prevented downstream format conflicts
- Team review at each stage caught ambiguity early

### 4.3 Retrospective: What Could Be Improved
- Timezone handling and date boundary rules were not specified in the architecture phase, requiring rework in Sprint 2
- Test coverage for edge cases was limited in the prototype phase
- No formal task-tracking board was used during the first sprint, making progress visibility uneven

### 4.4 Action Items for Sprint 2
- Define explicit inclusive date boundary rules and timezone handling before implementing filters
- Expand test cases to cover timezone offsets, empty selections and file renames
- Adopt a shared task board to track backlog items and completion status

---

## 5. Sprint Deliverables & Artifacts
1. Formal requirements specification document (functional + non-functional)
2. Technical investigation report with library comparison and selection rationale
3. System architecture diagram and layer responsibility description
4. Shared data contract schema definition
5. Runnable local mining prototype v0.1.0
6. Prototype validation report with Git cross-check results
7. Boundary test case draft for mining module
8. Prototype startup and environment setup guide

---

## 6. Burndown Summary
At the start of Sprint 1, 10 core delivery items were planned across the full project scope. By the end of Week 5, 4 items were completed, leaving 6 remaining. The actual progress slightly lagged behind the ideal linear burndown in the first two weeks due to deeper-than-expected requirements discussion, and caught up in Weeks 4–5 through focused implementation. The burndown pattern reflects the investigation-heavy early phase of the project.
