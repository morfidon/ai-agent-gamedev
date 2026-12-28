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


def single_agent(key):
    path = agent_index()[key]
    return "\n\n---\n\n".join([
        f"Use only the specialist in {path}. Apply shared rules as needed. "
        "Do not start a workflow or delegate to other specialists.",
        read("PROTOCOL.md"), read("guides/evidence.md"),
        f"Source file: {path}\n\n{read(path)}",
    ])


def compose(route, persona=None):
    spec = ROUTES[route]
    steps = list(spec["steps"])
    if persona:
        selected = f"personas/{persona}.md"
        if selected not in steps:
            steps.insert(0, selected)
    parts = [read(f"workflows/{route}.md"), read("PROTOCOL.md"),
             read("guides/evidence.md")]
    if route in {"memory", "platforms", "hardware", "art"}:
        parts.append(read("workflows/optimization.md"))
    if route in {"exploration", "competitors", "art"}:
        parts.append(read("workflows/research.md"))
    if route == "comparison":
        steps = steps[:1]
    for path in steps:
        parts.append(f"Source file: {path}\n\n{read(path)}")
    return "\n\n---\n\n".join(parts)


def check():
    catalog = read("CATALOG.md")
    readme = read("README.md")
    for key, path in agent_index().items():
        if readme.count(f"]({path})") != 1 or f"`--agent {key}`" not in readme:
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
        compose(name)
    print(f"Checked {len(agents)} catalog entries and {len(ROUTES)} routes.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("route", nargs="?", choices=sorted(ROUTES))
    parser.add_argument("--agent", metavar="ID", help="assemble one agent from the README")
    parser.add_argument("--persona", choices=sorted(PERSONAS))
    parser.add_argument("--check", action="store_true", help="validate links and routes")
    args = parser.parse_args()
    if args.agent is not None:
        if args.route or args.persona or args.check:
            parser.error("--agent must be used alone")
        if args.agent not in agent_index():
            parser.error("Unknown agent ID. See the list in README.md.")
        print(single_agent(args.agent))
    elif args.check:
        check()
    elif args.route:
        if args.persona and args.route == "comparison":
            parser.error("Use a separate evaluator without persona context.")
        print(compose(args.route, args.persona))
    elif args.persona:
        parser.error("Choose a route for the persona.")
    else:
        for name, spec in ROUTES.items():
            print(f"{name:16} {spec['title']}")


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    main()
