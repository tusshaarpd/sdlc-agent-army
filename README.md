# SDLC Agent Army

**Eight AI agents that take a one-line requirement to a well-architected, tested, secured, deployed and monitored product, delivered on plan, with a human approving the two decisions that matter.**

Built as a [Claude Code](https://docs.claude.com/en/docs/claude-code) plugin: plain Markdown agents, one orchestrator command, no framework lock-in.

![agents](https://img.shields.io/badge/agents-8-00A862)
![license](https://img.shields.io/badge/license-MIT-blue)

---

## The army

| # | Agent | Plays the role of | What it produces | Model |
|---|---|---|---|---|
| 1 | [`pm`](agents/pm.md) | Principal PM at a MAANG company | PRD: problem, metrics, **as-is and to-be process flowcharts** (Mermaid swimlanes, state and sequence diagrams), user stories with Given/When/Then, a **scenario catalogue** (happy path, alternate paths, edge cases, failures, abuse; 13 categories), **non-functional requirements** (scalability, performance, reliability, security, privacy, observability, accessibility, cost, **AI quality**), risks, release plan | Opus |
| 2 | [`architect`](agents/architect.md) | Principal solution architect, 30 years, systems serving millions of users | Drivers and **capacity maths at launch and 10x**, options and trade-offs (build vs buy, monolith vs services, sync vs async, data stores, AI pattern), **C4 + sequence diagrams**, scale and reliability design, data and security architecture, **cost model**, ADRs, spikes, build-slice order; later a **conformance review** of the code | Opus |
| 3 | [`data-engineer`](agents/data-engineer.md) | Principal data engineer / data architect, 30 years building data lakes, lakehouses and warehouses | **Table structures from access patterns**: ER diagram + DDL, keys, constraints, **indexes per hot query**, **partitioning**, retention; **lake / warehouse** with bronze-silver-gold layers and **star schemas**; ETL/ELT and CDC pipelines (dbt, Airflow), **data quality tests**, PII governance, zero-downtime migrations; then builds the data layer and proves speed with real `EXPLAIN ANALYZE` | Opus |
| 4 | [`project-manager`](agents/project-manager.md) | Senior technical project manager, 30 years delivering large-scale programmes | **Delivery plan**: work breakdown, milestones, **critical path**, **RAID log**, Definition of Ready / Done, loop and cost budgets; **RAG status at every hand-off**; **go-live go / no-go checklist** | Sonnet |
| 5 | [`developer`](agents/developer.md) | Staff full-stack **and AI engineer**, 30 years | Detailed design to the architect's blueprint, frontend, backend, data model, **AI/ML: LLM apps, RAG, agents, MCP tools, evals, fine-tuning (LoRA), classic ML, MLOps**, tests that were actually run, health checks, structured logs | Opus |
| 6 | [`qa`](agents/qa.md) | Principal QA / SDET | Traceability matrix covering every story, **scenario** and flowchart branch, functional, API, E2E (Playwright), **load (k6)**, resilience, accessibility (axe), **AI eval and adversarial** tests, defects by severity, PASS/FAIL verdict | Sonnet |
| 7 | [`devops`](agents/devops.md) | Senior DevOps / platform engineer | Dockerfile, dev/staging/prod as code, **CI/CD on GitHub Actions** with quality and security gates, staging deploy, blue-green/canary, rollback | Sonnet |
| 8 | [`security`](agents/security.md) | Pentester (OSCP-level) + SRE | STRIDE threat model, SAST/dependency/secret/container scans, **authorised** OWASP ZAP + manual OWASP Top 10 tests, CVSS-scored findings, then **SLOs, alerts, synthetic checks, weekly scans, runbooks** | Opus |

## How it flows

```mermaid
flowchart LR
    R[Requirement] --> PM[1 PM<br/>PRD + NFRs]
    PM --> ARC[2 Architect<br/>solution + 10x sizing]
    ARC -- needs input --> PM
    ARC --> DE[3 Data engineer<br/>tables, indexes, lake/warehouse]
    DE --> PJM[4 Project manager<br/>plan + critical path]
    PJM --> G1{{GATE 1<br/>Human approves<br/>PRD + architecture +<br/>data design + plan}}
    G1 --> DEB[3 Data engineer<br/>migrations, pipelines, EXPLAIN]
    DEB --> DEV[5 Developer<br/>build + tests]
    DEV --> QA[6 QA<br/>functional + non-functional]
    QA -- FAIL: defects --> DEV
    QA -- PASS --> CON[2 Architect<br/>conformance review]
    CON -- FAIL: must-fix --> DEV
    CON -- PASS --> SEC1[8 Security<br/>pentest]
    SEC1 -- BLOCKED: findings --> DEV
    SEC1 -- CLEAR --> OPS[7 DevOps<br/>CI/CD + staging]
    OPS --> GL[4 Project manager<br/>go / no-go]
    GL --> G2{{GATE 2<br/>Human: ship it}}
    G2 --> PROD[Production]
    PROD --> SEC2[8 Security<br/>SLOs, alerts, monitoring]
```

The project manager also runs after every stage: it updates `00-status.md`, checks evidence, and reports `TRACK: GREEN / AMBER / RED`. On RED the orchestrator stops and asks you.

- **Feedback loops, capped.** QA failures go back to the developer (max 3 loops); architecture deviations and critical or high security findings go back too (max 2 each). After that the orchestrator stops and asks you.
- **Every hand-off is a file** in `docs/sdlc/`, so you can read, edit or re-run any stage:

| File | Written by |
|---|---|
| `00-plan.md` | project-manager: work breakdown, milestones, critical path, RAID |
| `00-status.md` | project-manager: stage, RAG status, loops, blockers |
| `01-prd.md` | pm |
| `01b-architecture.md` | architect (`ARCHITECTURE: READY`, later `CONFORMANCE: PASS` / `FAIL`) |
| `01c-data-design.md` | data-engineer (`DATA: READY`, later `DATA BUILD: PASS` / `FAIL`) |
| `02-design.md` | developer |
| `03-test-report.md` | qa (`VERDICT: PASS` / `FAIL`) |
| `04-deploy.md` | devops |
| `05-security-report.md` | security (`SECURITY: CLEAR` / `BLOCKED`) |

## Install

**Option A: as a plugin (recommended)**
```
/plugin marketplace add tusshaarpd/sdlc-agent-army
/plugin install sdlc-agent-army@sdlc-agent-army
```

**Option B: copy into a project**
```bash
git clone https://github.com/tusshaarpd/sdlc-agent-army
bash sdlc-agent-army/scripts/install.sh /path/to/your/project     # or --user for all projects
```
```powershell
.\sdlc-agent-army\scripts\install.ps1 -Project C:\path\to\project  # or -User
```

## Use

Run the whole pipeline:
```
/sdlc Build a URL shortener with custom aliases, click analytics and a 99.9% availability target
```

Or call one agent on its own:
```
Use the pm agent to write a PRD for adding SSO to our admin dashboard
Use the architect agent to design this PRD for 5 million monthly users and size it at 10x
Use the data-engineer agent to design the tables, indexes and a Snowflake warehouse for this PRD
Use the project-manager agent to build a delivery plan and RAID log from the PRD and architecture
Use the qa agent to load-test the /search endpoint against the PRD targets
Use the security agent to threat-model and scan this repo (local only)
```

## Design principles

1. **Process before features.** The PM redesigns the to-be process from the outcome backwards, then lists every scenario and edge case; QA must test each one.
2. **Right solution before code.** The architect sizes the system at launch and 10x, compares options and records every choice in an ADR tied to a PRD number. No gold-plating: one database and one server is the answer when the numbers say so. The data engineer designs every table from its queries and proves each hot query with a real query plan.
3. **Requirements before code.** The developer will not start without an approved PRD, and every non-functional requirement must be a number ("p95 < 300 ms at 200 RPS"), not an adjective.
4. **Nothing is "passing" unless it ran.** Agents must paste real tool output; the orchestrator refuses to report a test, scan or deploy that has no evidence.
5. **On track, in the open.** The project manager owns the plan, budgets and RAID log, reports RAG status at every hand-off and runs a go / no-go checklist before production.
6. **Humans own the irreversible calls.** Two gates: approving the PRD, architecture and plan, and shipping to production. Agents never deploy to prod, change DNS or spend money on their own.
7. **Security is scoped and authorised.** The pentest agent only tests this repo and environments you own (localhost, compose, your staging), asks before any network scan, and never runs DoS or destructive payloads.
8. **Operate, don't just ship.** The last stage leaves SLOs, burn-rate alerts, synthetic checks, weekly scans and runbooks, so problems are caught in minutes.

## AI engineering built in

The developer agent treats AI as engineering, not magic:

1. **Simplest pattern first:** rule or classic ML → one LLM call with structured output → RAG → fixed workflow → agent → fine-tuning, and only moves up when an eval says it must.
2. **Evals before prompts:** a golden set and `make eval` ship with the code; QA re-runs them and adds adversarial cases.
3. **Checks current docs:** looks up model IDs, prices and SDK syntax on the web instead of writing them from memory.
4. **Production-ready:** prompt caching, streaming, token budgets, fallback models, prompt-injection defence, OWASP LLM Top 10, cost and latency logged per call, MLflow and drift monitoring for classic ML.

## Tooling the agents use (when installed on your machine)

| Stage | Tools |
|---|---|
| Architect | Mermaid C4 / sequence diagrams, cloud pricing calculators and service limits (checked on the web), quick load smoke tests |
| Data engineer | PostgreSQL `EXPLAIN ANALYZE`, Alembic / Flyway, dbt, Airflow or Dagster, Debezium CDC, Great Expectations, Parquet + Iceberg / Delta, Snowflake / BigQuery / Redshift / ClickHouse |
| Project manager | Mermaid gantt / critical-path charts, Markdown RAID log and status board |
| Developer (AI) | Anthropic / OpenAI SDKs, pgvector, Qdrant, FAISS, Hugging Face PEFT + TRL, MLflow, Langfuse |
| QA | pytest / vitest, Playwright, k6 or Locust, axe-core / Lighthouse, eval harness + LLM judge |
| DevOps | Docker, Docker Compose, GitHub Actions, Terraform or platform config, actionlint |
| Security | semgrep, bandit, pip-audit, npm audit, osv-scanner, gitleaks, trivy, checkov, OWASP ZAP |
| Monitoring | OpenTelemetry, Prometheus alert rules, Grafana, GitHub Actions scheduled checks |

If a tool is missing, the agent says so and gives you the exact command instead of pretending.

## Repository layout

```
agents/            pm.md  architect.md  data-engineer.md  project-manager.md  developer.md  qa.md  devops.md  security.md
commands/          sdlc.md            (the /sdlc orchestrator)
templates/         prd.md  test-report.md  security-report.md
scripts/           install.sh  install.ps1  validate.py
.claude-plugin/    plugin.json  marketplace.json
docs/              customising.md
```

## Quality checks on this repo

`python scripts/validate.py` checks each agent's frontmatter (name, tools, model), that every agent writes its artifact and verdict line, that the orchestrator calls all eight agents and has both gates, and that the plugin manifests parse. The plugin also passes `claude plugin validate`.

## Related

- [AI Automation Workflows](https://github.com/tusshaarpd/ai-automation-workflows): an earlier Python SDLC team using the Claude API directly (PM → architect → engineer → QA → reviewer).
- [Workflow reimagination playbook](https://github.com/tusshaarpd/tusshaarpd/tree/main/workflow-reimagination): the method behind this repo: deconstruct, reimagine, prototype, scale, measure.

## The agent armies

| Army | For |
|---|---|
| [Consulting](https://github.com/tusshaarpd/consulting-agent-army) | Strategy problems: research, first-principles diagnosis, recommendation and deck |
| [Finance](https://github.com/tusshaarpd/finance-agent-army) | CFO office: close, forecast, cash, cost, capital, board pack |
| [Process Re-engineering](https://github.com/tusshaarpd/process-reengineering-army) | Redesign and automate end-to-end processes |
| [Audit](https://github.com/tusshaarpd/audit-agent-army) | Risk-based internal audit, controls testing, analytics, ITGC, fraud |
| **SDLC** (this repo) | Build software: PM, architect, data engineer, developer, QA, DevOps, security |

## Author

**Tushar Prasad**, AI product leader. [GitHub](https://github.com/tusshaarpd) · [LinkedIn](https://linkedin.com/in/tusharprasad6a15315a)

MIT licensed. Contributions welcome: open an issue with the stage you want to improve.
