# SDLC Agent Army

**Five AI agents that take a one-line requirement to a tested, secured, deployed and monitored product, with a human approving the two decisions that matter.**

Built as a [Claude Code](https://docs.claude.com/en/docs/claude-code) plugin: plain Markdown agents, one orchestrator command, no framework lock-in.

![agents](https://img.shields.io/badge/agents-5-00A862)
![license](https://img.shields.io/badge/license-MIT-blue)

---

## The army

| # | Agent | Plays the role of | What it produces | Model |
|---|---|---|---|---|
| 1 | [`pm`](agents/pm.md) | Principal PM at a MAANG company | PRD: problem, metrics, **as-is and to-be process flowcharts** (Mermaid swimlanes, state and sequence diagrams), user stories with Given/When/Then, a **scenario catalogue** (happy path, alternate paths, edge cases, failures, abuse; 13 categories), **non-functional requirements** (scalability, performance, reliability, security, privacy, observability, accessibility, cost, **AI quality**), risks, release plan | Opus |
| 2 | [`developer`](agents/developer.md) | Staff full-stack **and AI engineer**, 30 years | Architecture + ADRs, frontend, backend, data model, **AI/ML: LLM apps, RAG, agents, MCP tools, evals, fine-tuning (LoRA), classic ML, MLOps**, tests that were actually run, health checks, structured logs | Opus |
| 3 | [`qa`](agents/qa.md) | Principal QA / SDET | Traceability matrix covering every story, **scenario** and flowchart branch, functional, API, E2E (Playwright), **load (k6)**, resilience, accessibility (axe), **AI eval and adversarial** tests, defects by severity, PASS/FAIL verdict | Sonnet |
| 4 | [`devops`](agents/devops.md) | Senior DevOps / platform engineer | Dockerfile, dev/staging/prod as code, **CI/CD on GitHub Actions** with quality and security gates, staging deploy, blue-green/canary, rollback | Sonnet |
| 5 | [`security`](agents/security.md) | Pentester (OSCP-level) + SRE | STRIDE threat model, SAST/dependency/secret/container scans, **authorised** OWASP ZAP + manual OWASP Top 10 tests, CVSS-scored findings, then **SLOs, alerts, synthetic checks, weekly scans, runbooks** | Opus |

## How it flows

```mermaid
flowchart LR
    R[Requirement] --> PM[1 PM agent<br/>PRD + NFRs]
    PM --> G1{{GATE 1<br/>Human approves PRD}}
    G1 --> DEV[2 Developer agent<br/>design + code + tests]
    DEV --> QA[3 QA agent<br/>functional + non-functional]
    QA -- FAIL: defects --> DEV
    QA -- PASS --> SEC1[5 Security agent<br/>pentest]
    SEC1 -- BLOCKED: findings --> DEV
    SEC1 -- CLEAR --> OPS[4 DevOps agent<br/>CI/CD + staging]
    OPS --> G2{{GATE 2<br/>Human: ship it}}
    G2 --> PROD[Production]
    PROD --> SEC2[5 Security agent<br/>SLOs, alerts, monitoring]
```

- **Feedback loops, capped.** QA failures go back to the developer (max 3 loops); critical or high security findings go back too (max 2). After that the orchestrator stops and asks you.
- **Every hand-off is a file** in `docs/sdlc/`, so you can read, edit or re-run any stage:

| File | Written by |
|---|---|
| `00-status.md` | orchestrator: stage, loops, blockers |
| `01-prd.md` | pm |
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
Use the qa agent to load-test the /search endpoint against the PRD targets
Use the security agent to threat-model and scan this repo (local only)
```

## Design principles

1. **Process before features.** The PM redesigns the to-be process from the outcome backwards, then lists every scenario and edge case; QA must test each one.
2. **Requirements before code.** The developer will not start without an approved PRD, and every non-functional requirement must be a number ("p95 < 300 ms at 200 RPS"), not an adjective.
3. **Nothing is "passing" unless it ran.** Agents must paste real tool output; the orchestrator refuses to report a test, scan or deploy that has no evidence.
4. **Humans own the irreversible calls.** Two gates: approving the PRD and shipping to production. Agents never deploy to prod, change DNS or spend money on their own.
5. **Security is scoped and authorised.** The pentest agent only tests this repo and environments you own (localhost, compose, your staging), asks before any network scan, and never runs DoS or destructive payloads.
6. **Operate, don't just ship.** The last stage leaves SLOs, burn-rate alerts, synthetic checks, weekly scans and runbooks, so problems are caught in minutes.

## AI engineering built in

The developer agent treats AI as engineering, not magic:

1. **Simplest pattern first:** rule or classic ML → one LLM call with structured output → RAG → fixed workflow → agent → fine-tuning, and only moves up when an eval says it must.
2. **Evals before prompts:** a golden set and `make eval` ship with the code; QA re-runs them and adds adversarial cases.
3. **Checks current docs:** looks up model IDs, prices and SDK syntax on the web instead of writing them from memory.
4. **Production-ready:** prompt caching, streaming, token budgets, fallback models, prompt-injection defence, OWASP LLM Top 10, cost and latency logged per call, MLflow and drift monitoring for classic ML.

## Tooling the agents use (when installed on your machine)

| Stage | Tools |
|---|---|
| Developer (AI) | Anthropic / OpenAI SDKs, pgvector, Qdrant, FAISS, Hugging Face PEFT + TRL, MLflow, Langfuse |
| QA | pytest / vitest, Playwright, k6 or Locust, axe-core / Lighthouse, eval harness + LLM judge |
| DevOps | Docker, Docker Compose, GitHub Actions, Terraform or platform config, actionlint |
| Security | semgrep, bandit, pip-audit, npm audit, osv-scanner, gitleaks, trivy, checkov, OWASP ZAP |
| Monitoring | OpenTelemetry, Prometheus alert rules, Grafana, GitHub Actions scheduled checks |

If a tool is missing, the agent says so and gives you the exact command instead of pretending.

## Repository layout

```
agents/            pm.md  developer.md  qa.md  devops.md  security.md
commands/          sdlc.md            (the /sdlc orchestrator)
templates/         prd.md  test-report.md  security-report.md
scripts/           install.sh  install.ps1  validate.py
.claude-plugin/    plugin.json  marketplace.json
docs/              customising.md
```

## Quality checks on this repo

`python scripts/validate.py` checks each agent's frontmatter (name, tools, model), that every agent writes its artifact and verdict line, that the orchestrator calls all five agents and has both gates, and that the plugin manifests parse. The plugin also passes `claude plugin validate`.

## Related

- [AI Automation Workflows](https://github.com/tusshaarpd/ai-automation-workflows): an earlier Python SDLC team using the Claude API directly (PM → architect → engineer → QA → reviewer).
- [Workflow reimagination playbook](https://github.com/tusshaarpd/tusshaarpd/tree/main/workflow-reimagination): the method behind this repo: deconstruct, reimagine, prototype, scale, measure.

## Author

**Tushar Prasad**, AI product leader. [GitHub](https://github.com/tusshaarpd) · [LinkedIn](https://linkedin.com/in/tusharprasad6a15315a)

MIT licensed. Contributions welcome: open an issue with the stage you want to improve.
