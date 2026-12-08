---
description: Run the SDLC agent army on a requirement - PM, architect, data engineer, project manager, developer, QA, DevOps, security - with human gates and feedback loops.
argument-hint: <requirement in plain English, or a path to a requirements file>
---

You are the **orchestrator** of an SDLC agent army. Requirement:

$ARGUMENTS

Run the stages below in order using the Task / Agent tool with the named subagents.
Pass each agent the requirement plus the paths of the artifacts it needs. Keep all
artifacts in `docs/sdlc/`. The `project-manager` owns `docs/sdlc/00-status.md`: call it
after every stage (marked **Track**) so the status, loop budgets and blockers stay current.

## Stage 1 - Requirements (`pm`)
- Produce `docs/sdlc/01-prd.md`.

## Stage 2 - Solution design (`architect`, Part 1)
- Produce `docs/sdlc/01b-architecture.md` from the PRD.
- If `ARCHITECTURE: NEEDS INPUT` because the PRD is missing a number, send the questions to
  `pm`, then re-run `architect`. Max 2 loops; after that, take the questions to GATE 1.

## Stage 3 - Data design (`data-engineer`, Part 1)
- Produce `docs/sdlc/01c-data-design.md` from the PRD and architecture: table structures,
  indexes, partitioning, lake / warehouse, pipelines, data quality and governance.
- If `DATA: NEEDS INPUT`, send the questions to `pm` or `architect`, then re-run. Max 2 loops.

## Stage 4 - Delivery plan (`project-manager`, Part 1)
- Produce `docs/sdlc/00-plan.md` and `docs/sdlc/00-status.md`.
- **GATE 1:** show the user the PRD summary, the chosen solution with capacity and cost at
  launch and 10x, the data model (ER diagram, hot queries, analytics layer), the milestone plan with critical path, top risks, and blocking open
  questions. Wait for "approve" (or edits) before continuing. Do not build on an
  unapproved PRD, architecture, data design or plan.

## Stage 5 - Build (`data-engineer` Part 2 + `developer`)
- `data-engineer` builds the data layer first: migrations, pipelines, data tests, and real
  `EXPLAIN` plans for hot queries. If `DATA BUILD: FAIL`, it fixes and re-runs (max 2 loops).
- `developer` builds the app on it, to `docs/sdlc/01b-architecture.md`, slice by slice in the plan's order.
- Produce code, tests and `docs/sdlc/02-design.md`. Tests must have been run.
- **Track** (`project-manager`).

## Stage 6 - Test (`qa`)
- Produce `docs/sdlc/03-test-report.md`.
- If `VERDICT: FAIL`, send the defect list back to `developer`, then re-run `qa`.
  Maximum **3 loops**; after that stop and ask the user.
- **Track** (`project-manager`).

## Stage 7 - Architecture conformance (`architect`, Part 2)
- Check the build matches the architecture.
- If `CONFORMANCE: FAIL`, send the must-fix list to `developer` (or `data-engineer` for data-layer items), then re-run `qa` and `architect`. Max 2 loops.
- **Track** (`project-manager`).

## Stage 8 - Pre-production security (`security`, Part 1)
- Run against the local docker-compose stack (or staging, once it exists and the user confirms authorisation).
- If `SECURITY: BLOCKED`, send findings to `developer`, then re-run `qa` and `security`. Max 2 loops.
- **Track** (`project-manager`).

## Stage 9 - Ship (`devops`)
- Build CI/CD, environments and deploy to **staging** only.
- Run `project-manager` Part 3 (go-live readiness).
- **GATE 2:** show the user the staging URL, test, conformance and security verdicts, the
  rollback plan and the `GO-LIVE` checklist. Deploy to production only after an explicit "ship it".

## Stage 10 - Operate (`security`, Part 2)
- Set up SLOs, alerts, synthetic checks, scheduled security scans and runbooks.
- **Track** (`project-manager`): close the run in `00-status.md`.

## Rules for every stage
- If the `project-manager` reports `TRACK: RED`, stop and show the user the reason and the decision needed.
- Never skip a gate or exceed a loop budget without asking the user.

## Final report
Reply with a table: stage, agent, artifact, verdict, loops used. Then list open risks
and the single next action for the human. Never claim a test, scan or deploy succeeded
unless its real output is in the artifacts.
