#!/usr/bin/env python3
"""Validate mstack flow files against skills/start/FLOW-FORMAT.md.

Usage:  python3 -I scripts/check_flows.py [--strict] [FLOW.md ...]

With no file arguments it checks every skills/start/flows/*.md, plus the
plugin manifest (.claude-plugin/plugin.json) and eval case frontmatter
(evals/*/prompt.md). Errors break the format; warnings flag likely problems.
Exit 0 when there are no errors (and, with --strict, no warnings), else 1.
Python 3 standard library only.
"""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FLOWS_DIR = ROOT / "skills" / "start" / "flows"
PLUGIN_JSON = ROOT / ".claude-plugin" / "plugin.json"
EVALS_DIR = ROOT / "evals"

KINDS = {"bug", "feature", "refactor", "upgrade", "spike", "infra", "docs", "review", "quick"}
PHASES = ["Define", "Build", "Prove", "Ship"]
FRONTMATTER_KEYS = ["id", "kind", "title", "when", "not_when", "reply"]
LIST_KEYS = {"when", "not_when"}
MAX_OPTIONAL_PER_PHASE = 4

SKILLS = {
    # mstack skills
    "grilling", "domain-model", "prototype", "source-check", "tdd", "diagnose",
    "measure", "review-diff", "commit-and-pr", "writing-for-agents", "spec",
    "tickets", "wayfinder", "implement", "arena", "swarm", "ship", "interrogate",
    "blast-radius", "constraints", "retro", "handoff", "unslop", "figure-it-out",
    # Claude Code built-ins
    "simplify", "security-review",
}

PLUGIN_KEYS = {
    "name", "version", "description", "author", "homepage", "repository", "icon",
    "license", "keywords", "commands", "agents", "skills", "hooks",
    "mcpServers", "outputStyles", "lspServers",
}
AUTHOR_KEYS = {"name", "email", "url"}
EVAL_KEYS = {
    "name", "description", "tags", "plugins", "runs", "model", "max_turns",
    "timeout_seconds", "allowed_tools", "disallowed_tools",
    "append_system_prompt", "env",
}

KEBAB = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
STEP_HEAD = re.compile(r"^- \[(?P<box>[x ])\] (?P<id>\S+) · (?P<rest>.+)$")
VAGUE_GATE = re.compile(r"^(?:done|understood|complete|completed|finished|ok)\.?$|\bunderstood\b", re.I)
ISO_DATE = re.compile(r"\b\d{4}-\d{2}-\d{2}\b")
LOCKED_HINT = re.compile(
    r"pause for (?:human )?approval|force-push|\bpdpa\b|\bdeploy to prod", re.I
)


class Report:
    def __init__(self):
        self.errors = []
        self.warnings = []

    def err(self, where, msg):
        self.errors.append(f"{where}: {msg}")

    def warn(self, where, msg):
        self.warnings.append(f"{where}: {msg}")


def split_frontmatter(text):
    """Return (frontmatter_lines, body_lines, body_start_lineno) or None."""
    lines = text.split("\n")
    if not lines or lines[0].strip() != "---":
        return None
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            return lines[1:i], lines[i + 1:], i + 2
    return None


def parse_frontmatter(fm_lines, where, rep):
    """Parse the YAML subset flows use: `key: value` and `key:` + `  - item`."""
    data, order = {}, []
    current = None
    for n, raw in enumerate(fm_lines, start=2):
        if not raw.strip():
            continue
        m_item = re.match(r"^  - (.+)$", raw)
        m_key = re.match(r"^([A-Za-z_][\w-]*):(?:\s+(.*))?$", raw)
        if m_item:
            if current is None or not isinstance(data.get(current), list):
                rep.err(f"{where}:{n}", f"list item outside a list key: {raw.strip()!r}")
                continue
            data[current].append(m_item.group(1).strip())
        elif m_key:
            key, val = m_key.group(1), (m_key.group(2) or "").strip()
            if key in data:
                rep.err(f"{where}:{n}", f"duplicate frontmatter key '{key}'")
            order.append(key)
            if val == "":
                data[key] = []
                current = key
            else:
                if len(val) >= 2 and val[0] == val[-1] and val[0] in "'\"":
                    val = val[1:-1]
                data[key] = val
                current = None
        else:
            rep.err(f"{where}:{n}", f"unparseable frontmatter line: {raw!r}")
    return data, order


def not_when_targets(item):
    """Flow ids named after the last arrow of a not_when item."""
    if " → " not in item:
        return None
    tail = item.rsplit(" → ", 1)[1]
    parts = re.split(r",\s*|\s+or\s+|\s+and\s+", tail.strip())
    return [p.strip().strip("`").rstrip(".") for p in parts if p.strip()]


def parse_step(line, where, rep):
    m = STEP_HEAD.match(line)
    if not m:
        rep.err(where, f"bad step line (want '- [x|  ] <id> · <instruction> → [skill: <name> · ]gate: <criterion>'): {line!r}")
        return None
    box, sid, rest = m.group("box"), m.group("id"), m.group("rest")
    step = {"optional": box == " ", "id": sid, "skill": None, "gate": None, "on_when": None}

    if not KEBAB.match(sid):
        rep.err(where, f"step id '{sid}' is not kebab-case")

    # Split at the first ' → skill: ' or ' → gate: '.
    cut = None
    for marker in (" → skill: ", " → gate: "):
        i = rest.find(marker)
        if i != -1 and (cut is None or i < cut[0]):
            cut = (i, marker)
    if cut is None:
        if "->" in rest:
            rep.err(where, f"step '{sid}' uses ASCII '->'; use '→'")
        rep.err(where, f"step '{sid}' has no ' → gate:' (gate is required)")
        return step
    head, tail = rest[: cut[0]], rest[cut[0] + 3:]

    # Head: instruction [· on when: signal]
    ow = head.split(" · on when: ")
    if len(ow) > 2:
        rep.err(where, f"step '{sid}' has more than one 'on when:'")
    instr = ow[0].strip()
    if len(ow) >= 2:
        step["on_when"] = ow[1].strip()
        if not step["on_when"]:
            rep.err(where, f"step '{sid}' has an empty 'on when:'")
    elif "on when" in head.lower():
        rep.err(where, f"step '{sid}': 'on when' must be written ' · on when: <signal>'")
    if not instr:
        rep.err(where, f"step '{sid}' has an empty instruction")
    step["instruction"] = instr

    # Tail: [skill: <name> · ]gate: <criterion>
    if tail.startswith("skill: "):
        sk = re.match(r"^skill: (\S+) · gate: (.*)$", tail)
        if not sk:
            rep.err(where, f"step '{sid}': skill must be followed by ' · gate: <criterion>': {tail!r}")
            return step
        step["skill"], step["gate"] = sk.group(1), sk.group(2).strip()
    else:
        step["gate"] = tail[len("gate: "):].strip()

    if " · gate: " in (step["gate"] or "") or (step["gate"] or "").startswith("gate:"):
        rep.err(where, f"step '{sid}' has more than one gate")
    if " → skill: " in (step["gate"] or "") or (step["gate"] or "").startswith("skill:"):
        rep.err(where, f"step '{sid}': skill must come before gate")
    if not step["gate"]:
        rep.err(where, f"step '{sid}' has an empty gate")
    elif VAGUE_GATE.search(step["gate"]):
        rep.err(where, f"step '{sid}' gate is not checkable evidence: {step['gate']!r}")

    if step["skill"] is not None and step["skill"] not in SKILLS:
        rep.err(where, f"step '{sid}' names unknown skill '{step['skill']}'")
    if step["optional"] and not step["on_when"]:
        rep.err(where, f"optional step '{sid}' lacks ' · on when: <signal>'")
    if not step["optional"] and step["on_when"]:
        rep.warn(where, f"default-on step '{sid}' carries 'on when:' (meant for [ ] steps)")
    if LOCKED_HINT.search(line):
        rep.warn(where, f"step '{sid}' looks like a locked safety step; start adds those, flows should not")
    return step


def check_flow(path, known_ids, rep):
    where = str(path.relative_to(ROOT)) if path.is_relative_to(ROOT) else str(path)
    text = path.read_text(encoding="utf-8")
    if "\r" in text:
        rep.err(where, "CRLF line endings")
    split = split_frontmatter(text)
    if split is None:
        rep.err(where, "missing or unterminated '---' frontmatter")
        return None
    fm_lines, body, body_start = split
    fm, order = parse_frontmatter(fm_lines, where, rep)

    for key in FRONTMATTER_KEYS:
        if key not in fm:
            rep.err(where, f"frontmatter missing '{key}'")
    for key in fm:
        if key not in FRONTMATTER_KEYS:
            rep.err(where, f"unknown frontmatter key '{key}'")
    known_order = [k for k in order if k in FRONTMATTER_KEYS]
    if known_order != [k for k in FRONTMATTER_KEYS if k in known_order]:
        rep.warn(where, f"frontmatter key order {known_order} differs from {FRONTMATTER_KEYS}")

    for key in FRONTMATTER_KEYS:
        if key not in fm:
            continue
        if key in LIST_KEYS:
            if not isinstance(fm[key], list):
                rep.err(where, f"'{key}' must be a list of '  - ' items")
            elif not fm[key]:
                rep.err(where, f"'{key}' list is empty")
        elif not isinstance(fm[key], str) or not fm[key]:
            rep.err(where, f"'{key}' must be a non-empty string")

    fid = fm.get("id")
    if isinstance(fid, str):
        if fid != path.stem:
            rep.err(where, f"id '{fid}' does not match filename '{path.stem}'")
        if not KEBAB.match(fid):
            rep.err(where, f"id '{fid}' is not kebab-case")
    kind = fm.get("kind")
    if isinstance(kind, str) and kind not in KINDS:
        rep.err(where, f"kind '{kind}' not in {sorted(KINDS)}")

    if isinstance(fm.get("not_when"), list):
        for item in fm["not_when"]:
            targets = not_when_targets(item)
            if targets is None:
                rep.err(where, f"not_when item has no ' → <flow-id>': {item!r}")
                continue
            for t in targets:
                if t not in known_ids:
                    rep.err(where, f"not_when points to unknown flow '{t}': {item!r}")
                elif t == fid:
                    rep.err(where, f"not_when points to itself: {item!r}")

    # Body: exactly four phase headings in order; only step lines under them.
    headings, steps_by_phase = [], {}
    phase = None
    ids = {}
    for off, line in enumerate(body):
        n = body_start + off
        loc = f"{where}:{n}"
        if not line.strip():
            continue
        if line.rstrip() != line:
            rep.warn(loc, "trailing whitespace")
        if line.startswith("#"):
            h = re.match(r"^## (\S.*)$", line)
            name = h.group(1).strip() if h else None
            if name not in PHASES:
                rep.err(loc, f"heading {line.strip()!r} is not one of '## ' + {PHASES}")
                phase = None
                continue
            headings.append(name)
            phase = name
            steps_by_phase.setdefault(name, [])
            continue
        if line.startswith("- ["):
            if phase is None:
                rep.err(loc, "step line outside a phase")
            step = parse_step(line, loc, rep)
            if step is None:
                continue
            if step["id"] in ids:
                rep.err(loc, f"duplicate step id '{step['id']}' (first on line {ids[step['id']]})")
            else:
                ids[step["id"]] = n
            if phase is not None:
                steps_by_phase[phase].append(step)
            continue
        rep.err(loc, f"unexpected body line (only phase headings and step lines): {line.strip()[:80]!r}")

    if headings != PHASES:
        rep.err(where, f"phase headings are {headings}, want exactly {PHASES}")
    for ph in PHASES:
        steps = steps_by_phase.get(ph, [])
        if ph in steps_by_phase and not steps:
            rep.warn(where, f"phase '{ph}' has no steps")
        opt = sum(1 for s in steps if s["optional"])
        if opt > MAX_OPTIONAL_PER_PHASE:
            rep.err(where, f"phase '{ph}' has {opt} optional steps (max {MAX_OPTIONAL_PER_PHASE})")
    if ISO_DATE.search(text):
        rep.err(where, f"ISO date {ISO_DATE.search(text).group(0)!r}; use DD/MM/YYYY")
    return fm


def check_plugin(rep):
    where = str(PLUGIN_JSON.relative_to(ROOT))
    if not PLUGIN_JSON.exists():
        rep.err(where, "missing")
        return
    try:
        data = json.loads(PLUGIN_JSON.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        rep.err(where, f"invalid JSON: {e}")
        return
    for key in data:
        if key not in PLUGIN_KEYS:
            rep.err(where, f"unknown manifest key '{key}'")
    name = data.get("name")
    if not isinstance(name, str) or not KEBAB.match(name):
        rep.err(where, f"'name' must be a kebab-case string, got {name!r}")
    ver = data.get("version")
    if ver is not None and not re.match(r"^\d+\.\d+\.\d+(?:[-+].+)?$", str(ver)):
        rep.err(where, f"'version' is not semver: {ver!r}")
    author = data.get("author")
    if author is not None:
        if not isinstance(author, dict):
            rep.err(where, "'author' must be an object")
        else:
            for k in author:
                if k not in AUTHOR_KEYS:
                    rep.err(where, f"unknown author key '{k}'")
    kw = data.get("keywords")
    if kw is not None and not (isinstance(kw, list) and all(isinstance(k, str) for k in kw)):
        rep.err(where, "'keywords' must be a list of strings")


def check_evals(rep):
    if not EVALS_DIR.is_dir():
        return
    for prompt in sorted(EVALS_DIR.glob("*/prompt.md")):
        where = str(prompt.relative_to(ROOT))
        split = split_frontmatter(prompt.read_text(encoding="utf-8"))
        if split is None:
            rep.err(where, "missing or unterminated frontmatter")
            continue
        fm_lines, body, _ = split
        for n, raw in enumerate(fm_lines, start=2):
            m = re.match(r"^([A-Za-z_][\w-]*):", raw)
            if m and m.group(1) not in EVAL_KEYS:
                rep.err(f"{where}:{n}", f"eval key '{m.group(1)}' not in allowed list")
            if m and m.group(1) == "name":
                val = raw.split(":", 1)[1].strip()
                if val != prompt.parent.name:
                    rep.warn(f"{where}:{n}", f"name '{val}' differs from folder '{prompt.parent.name}'")
        if not "\n".join(body).strip():
            rep.err(where, "empty prompt body")
        if not list(prompt.parent.glob("graders/*.md")):
            rep.err(where, "case has no graders/*.md")


def main(argv):
    strict = "--strict" in argv
    args = [a for a in argv if a != "--strict"]
    rep = Report()
    paths = [Path(a).resolve() for a in args] if args else sorted(FLOWS_DIR.glob("*.md"))
    if not paths:
        rep.err(str(FLOWS_DIR), "no flow files found")
    known_ids = {p.stem for p in FLOWS_DIR.glob("*.md")} | {p.stem for p in paths}
    for p in paths:
        check_flow(p, known_ids, rep)
    if not args:
        check_plugin(rep)
        check_evals(rep)

    for e in rep.errors:
        print(f"ERROR   {e}")
    for w in rep.warnings:
        print(f"WARNING {w}")
    print(f"\n{len(paths)} flow file(s) checked: {len(rep.errors)} error(s), {len(rep.warnings)} warning(s)")
    failed = bool(rep.errors) or (strict and bool(rep.warnings))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
