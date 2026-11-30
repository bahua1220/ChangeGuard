# Week 3
Date range: 14 Sep 2026 ~ 18 Sep 2026
Team members attended: Yao Chen, Yufei Chen, Run Li, Lu Feng

## 1. Weekly Goal
Complete technical investigation of repository-mining libraries, candidate visualization and dashboard frameworks, confirm core project technical direction.

## 2. Completed Work
- Investigated PyDriller as the primary foundation library for extracting commits, author metadata, modified files and code diff information.
- Surveyed repository-mining methodologies, dashboard visualization schemes and optional AI-based summary generation.
- Confirmed core design principle: summaries must have traceable links pointing back to original Git evidence.

## 3. Task Allocation
- Yufei Chen: experiment basic PyDriller extraction API on small test repository
- Run Li: compare candidate libraries for data processing and visualization
- Yao Chen: research constraints and risks of AI-generated report summaries
- Lu Feng: record technical trade-offs during investigation

## 4. Blockers & Risks
- Not yet validated whether PyDriller can stably handle real-world edge cases such as shallow clone, merge commits and file renaming.

Discussion & solution: Run validation experiment against small-scale Git repository in Week 4.

## 5. Next Week Plan
- Validate commit-extraction operations on small test repository.
- Compare candidate libraries for data processing, visualization and frontend application interface.

## 6. Attachments
- Technical investigation notes screenshot
- PyDriller test output screenshot
- Burndown chart snapshot (Week 3)
- Task board screenshot
