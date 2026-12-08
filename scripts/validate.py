"""Check every agent and command file: valid frontmatter, required fields, known tools,
verdict lines the orchestrator depends on, and JSON manifests that parse.
Run: python scripts/validate.py   (exit code 1 on any problem)"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KNOWN_TOOLS = {"Read", "Write", "Edit", "Glob", "Grep", "Bash", "WebSearch", "WebFetch"}
KNOWN_MODELS = {"opus", "sonnet", "haiku", "inherit"}
EXPECTED = {
    "pm": ["docs/sdlc/01-prd.md", "GATE:", "Scalability", "Reliability", "AI quality", "As-is process", "To-be process", "flowchart", "Scenarios and edge cases", "SC-1"],
    "architect": ["docs/sdlc/01b-architecture.md", "ARCHITECTURE: READY", "CONFORMANCE: FAIL", "10x", "ADR", "Capacity"],
    "data-engineer": ["docs/sdlc/01c-data-design.md", "DATA: READY", "DATA BUILD: FAIL", "EXPLAIN", "erDiagram", "partition", "warehouse", "lake"],
    "project-manager": ["docs/sdlc/00-plan.md", "00-status.md", "TRACK: RED", "GO-LIVE: NO-GO", "critical path", "RAID"],
    "developer": ["docs/sdlc/02-design.md", "01b-architecture.md", "/healthz", "RAG", "Evals first", "Fine-tuning", "WebSearch"],
    "qa": ["docs/sdlc/03-test-report.md", "VERDICT: PASS", "VERDICT: FAIL", "make eval", "SC-x"],
    "devops": ["docs/sdlc/04-deploy.md", "GATE:", "rollback"],
    "security": ["docs/sdlc/05-security-report.md", "SECURITY: CLEAR", "SECURITY: BLOCKED", "authoris"],
}
errors = []

def frontmatter(path):
    text = path.read_text(encoding="utf-8").replace("\r\n", "\n")
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.S)
    if not m:
        errors.append(f"{path.name}: missing frontmatter"); return {}, text
    meta = {}
    for line in m.group(1).splitlines():
        if ":" in line:
            k, v = line.split(":", 1); meta[k.strip()] = v.strip()
    return meta, m.group(2)

agents = sorted((ROOT / "agents").glob("*.md"))
names = set()
for p in agents:
    meta, body = frontmatter(p)
    for field in ("name", "description", "tools", "model"):
        if not meta.get(field): errors.append(f"{p.name}: missing '{field}'")
    names.add(meta.get("name"))
    if meta.get("name") != p.stem: errors.append(f"{p.name}: name must match file name")
    bad = {t.strip() for t in meta.get("tools", "").split(",")} - KNOWN_TOOLS
    if bad: errors.append(f"{p.name}: unknown tools {bad}")
    if meta.get("model") not in KNOWN_MODELS: errors.append(f"{p.name}: unknown model {meta.get('model')}")
    for needle in EXPECTED.get(p.stem, []):
        if needle not in body: errors.append(f"{p.name}: body must mention '{needle}'")

missing = set(EXPECTED) - names
if missing: errors.append(f"missing agents: {missing}")

cmd_meta, cmd_body = frontmatter(ROOT / "commands" / "sdlc.md")
if "$ARGUMENTS" not in cmd_body: errors.append("sdlc.md: must use $ARGUMENTS")
for n in EXPECTED:
    if f"`{n}`" not in cmd_body: errors.append(f"sdlc.md: never calls agent '{n}'")
for gate in ("GATE 1", "GATE 2"):
    if gate not in cmd_body: errors.append(f"sdlc.md: missing {gate}")

for j in (ROOT / ".claude-plugin").glob("*.json"):
    try: json.loads(j.read_text(encoding="utf-8"))
    except Exception as e: errors.append(f"{j.name}: invalid JSON ({e})")

if errors:
    print("FAIL"); [print(" -", e) for e in errors]; sys.exit(1)
print(f"OK: {len(agents)} agents, 1 command, manifests valid")
