# Customising the army

## Change a model
Edit the `model:` line in an agent's frontmatter: `opus`, `sonnet`, `haiku` or `inherit` (use the session's model).
Opus is the default for judgment-heavy roles (PM, developer, security); Sonnet for execution-heavy ones (QA, DevOps).

## Change the stack
The developer agent defaults to TypeScript + React, FastAPI or Fastify, PostgreSQL and Docker.
Add your house stack to the "Engineering standards" section of `agents/developer.md`, or put it in your
project's `CLAUDE.md` so every agent sees it.

## Change the deploy target
The DevOps agent picks the simplest platform that meets the PRD. To pin one (for example AWS ECS with Terraform,
or Azure Container Apps), add a line to the "Environments as code" step of `agents/devops.md`.

## Tighten or loosen the gates
Gates and loop limits live in `commands/sdlc.md`. Keep GATE 2 (production) human-approved.

## Add an agent
1. Create `agents/<name>.md` with `name`, `description`, `tools`, `model` frontmatter.
2. Add a stage for it in `commands/sdlc.md`.
3. Add its expected artifact and verdict to `EXPECTED` in `scripts/validate.py`.
4. Run `python scripts/validate.py`.

Ideas: a `ux` agent (flows, wireframes, accessibility review) between PM and developer;
a `data` agent for analytics events and dashboards; a `docs` agent for user-facing docs and release notes.
