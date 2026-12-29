"""Print a review brief. No model calls, network requests or game file access."""

import argparse
import json
import re
import sys
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent
ROUTES = json.loads((ROOT / "workflows/routes.json").read_text(encoding="utf-8"))
PERSONAS = {p.stem: p for p in (ROOT / "personas").glob("*.md")
            if p.name != "README.md"}


def read(path):
    file = (ROOT / path).resolve()
    file.relative_to(ROOT)
    return file.read_text(encoding="utf-8").strip()


def agent_index():
    index = {}
    for folder in ("agents", "spare-tokens"):
        for file in sorted((ROOT / folder).rglob("*.md")):
            if file.name == "README.md":
                continue
            if file.stem in index:
                raise ValueError(f"Duplicate agent ID: {file.stem}")
            index[file.stem] = file.relative_to(ROOT).as_posix()
    return index


MODES = ("quick", "standard", "deep")
START = "<!-- shared-report -->"
END = "<!-- /shared-report -->"


def mode_header(mode):
    if mode not in MODES:
        raise ValueError(f"Unknown mode: {mode}")
    return f"Review mode: {mode.title()}. Apply it to the whole request."


GATE_START = "<!-- performance-gate -->"
GATE_END = "<!-- /performance-gate -->"
GATE_TITLE = "## Performance recommendation gate"


def performance_gate():
    return read("guides/performance.md").split("\n\n", 1)[1]


def specialist(path):
    body, _, rest = read(path).partition(START)
    shared, _, tail = rest.partition(END)
    expected = read("PROTOCOL.md").split("## Scope and modes", 1)[1]
    expected = "## Scope and modes" + expected.split("[Copyable report template]")[0].rstrip()
    if shared.strip() != expected or tail.strip() or END not in rest:
        raise ValueError(f"Standalone reporting rules out of sync: {path}")
    if GATE_START in body:
        local, _, section = body.partition(GATE_START)
        gate, end, extra = section.partition(GATE_END)
        if not end or extra.strip() or gate.strip() != performance_gate():
            raise ValueError(f"Stale performance gate: {path}")
        body = local
    return body.strip()


def gate_for(paths):
    if any(GATE_START in read(path) for path in paths):
        return [performance_gate()]
    return []


def rules():
    protocol = read("PROTOCOL.md").split("[Copyable report template]")[0].rstrip()
    template = read("templates/finding.md").split("## Expected output format", 1)[1]
    template = "## Expected output format" + template.split("See the [scoring rules]")[0].rstrip()
    if template not in protocol:
        raise ValueError("Report template differs from PROTOCOL.md")
    return [protocol, read("guides/evidence.md")]


def single_agent(key, mode="standard"):
    path = agent_index()[key]
    return "\n\n---\n\n".join([
        mode_header(mode),
        f"Use only the specialist in {path}. Do not start a workflow.",
        *rules(), *gate_for([path]), f"Source file: {path}\n\n{specialist(path)}",
    ])


def compact_check(body):
    """Keep the specialist method and veto in the combined Quick Wins brief."""
    method = body.split("## Method\n", 1)[1].split("## What to look for", 1)[0]
    checks = [line for line in method.splitlines() if line.startswith(("1.", "2.", "3."))]
    veto = next(line for line in body.splitlines() if line.startswith("- Counterevidence"))
    return "\n".join([body.splitlines()[0], *checks, veto])


def compose(route, persona=None, mode="standard"):
    spec = ROUTES[route]
    steps = list(spec["steps"])
    if persona:
        selected = f"personas/{persona}.md"
        if selected not in steps:
            steps.insert(0, selected)
    parts = [mode_header(mode), read(f"workflows/{route}.md"), *rules()]
    if "tier" in spec:
        parts.insert(0, f"Report only this performance tier: {spec['tier']}.")
    parts.extend(gate_for(steps))
    if route in {"hitch-prevention", "measured", "structural", "memory", "platforms", "hardware", "art"}:
        parts.append(read("workflows/optimization.md"))
    if route in {"exploration", "competitors", "art"}:
        parts.append(read("workflows/research.md"))
    if route == "comparison":
        steps = steps[:1]
    for path in steps:
        body = read(path) if path.startswith("personas/") else specialist(path)
        # Keep the actual rejection control, omit duplicated example blocks.
        if path.startswith("agents/20-") or (route in {"quick-wins", "hitch-prevention"}
                                             and not path.startswith("personas/")):
            body = compact_check(body)
        elif spec.get("tier") and GATE_START in read(path):
            body = body.split("## Worked example")[0].strip()
        parts.append(f"Source file: {path}\n\n{body}")
    return "\n\n---\n\n".join(parts)


def check():
    catalog = read("CATALOG.md")
    readme = read("README.md")
    for key, path in agent_index().items():
        body = specialist(path)
        for section in ("Role and goal", "Required context", "Method",
                        "What to look for", "Specialist output"):
            if f"## {section}" not in body:
                raise ValueError(f"Missing {section}: {path}")
        if "```text" not in body or "Counterevidence" not in body:
            raise ValueError(f"Missing example or counterevidence: {path}")
        if single_agent(key).count("## Expected output format") != 1:
            raise ValueError(f"Invalid report template: {path}")
        if readme.count(f"]({path})") != 1:
            raise ValueError(f"Missing or duplicate README entry: {path}")
    agents = set()
    for folder in ("agents", "spare-tokens", "personas"):
        for file in (ROOT / folder).rglob("*.md"):
            if file.name == "README.md":
                continue
            path = file.relative_to(ROOT).as_posix()
            agents.add(path)
            if f"]({path})" not in catalog:
                raise ValueError(f"Missing catalog entry: {path}")
    for file in ROOT.rglob("*.md"):
        for target in re.findall(r"\]\(([^)]+)\)", read(file)):
            parsed = urlparse(target)
            if parsed.scheme or not parsed.path:
                continue
            path = (file.parent / parsed.path).resolve()
            path.relative_to(ROOT)
            if not path.exists():
                raise ValueError(f"Broken link in {file.name}: {target}")
    for name, spec in ROUTES.items():
        doc = read(f"workflows/{name}.md")
        if not spec["steps"]:
            raise ValueError(f"Empty route: {name}")
        for path in spec["steps"]:
            if path not in agents or f"](../{path})" not in doc:
                raise ValueError(f"Invalid step in {name}: {path}")
        for mode in MODES:
            brief = compose(name, mode=mode)
            if spec.get("tier") and brief.count(GATE_TITLE) != 1:
                raise ValueError(f"Missing or duplicate performance gate: {name}")
            if brief.count("## Expected output format") != 1:
                raise ValueError(f"Invalid workflow report: {name}")
    print(f"Checked {len(agents)} catalog entries and {len(ROUTES)} routes.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("route", nargs="?", choices=sorted(ROUTES))
    parser.add_argument("--agent", metavar="ID", help="assemble one agent from the README")
    parser.add_argument("--persona", choices=sorted(PERSONAS))
    parser.add_argument("--check", action="store_true", help="validate links and routes")
    parser.add_argument("--mode", choices=MODES, help="review depth (default: standard)")
    args = parser.parse_args()
    if args.mode and (args.check or not (args.route or args.agent)):
        parser.error("--mode requires an agent or workflow")
    mode = args.mode or "standard"
    if args.agent is not None:
        if args.route or args.persona or args.check:
            parser.error("--agent accepts only --mode")
        if args.agent not in agent_index():
            parser.error("Unknown agent ID. Use the linked filename without .md in README.md.")
        print(single_agent(args.agent, mode))
    elif args.check:
        check()
    elif args.route:
        if args.persona and args.route == "comparison":
            parser.error("Use a separate evaluator without persona context.")
        print(compose(args.route, args.persona, mode))
    elif args.persona:
        parser.error("Choose a route for the persona.")
    else:
        for name, spec in ROUTES.items():
            print(f"{name:16} {spec['title']}")


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    main()
