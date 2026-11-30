# Week 4
Date range: 21 Sep 2026 ~ 25 Sep 2026
Team members attended: Yao Chen, Yufei Chen, Run Li, Baohe Li

## 1. Weekly Goal
Finish feasibility validation and establish system logical architecture, select full technology stack and define core data-flow.

## 2. Completed Work
- Designed layered architecture: repository input & mining layer, data processing layer, persistent storage layer, visualization layer, report generation layer.
- Confirmed tech stack: Python, PyDriller, pandas, Plotly, Streamlit, SQLite.
- Designed complete data flow: commit & file-change records collection → filtering → visualization charts → exported reports.
- Defined error-reporting mechanism to propagate failure information to end-users.

## 3. Task Allocation
- Yufei Chen: define mining layer interface specification
- Run Li: design SQLite storage schema and shared data-structure contract
- Baohe Li: outline Streamlit UI page layout
- Yao Chen: design Markdown report export skeleton

## 4. Blockers & Risks
- Module interfaces and shared data structures are only sketched, not formally specified; risk of inconsistent data format across modules.

Discussion & solution: Formalize interface definition, assemble minimal end-to-end local analysis workflow in Week 5 prototype phase.

## 5. Next Week Plan
- Specify shared data structures and module-to-module interfaces.
- Build minimal local prototype analysis workflow for proof-of-concept.

## 6. Attachments
- System architecture diagram screenshot
- Data flow diagram screenshot
- Burndown chart snapshot (Week 4)
- Task board screenshot
