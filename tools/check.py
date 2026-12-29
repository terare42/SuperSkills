"""Check every skill against the rules in docs/AUTHORING.md. Exit 1 on any problem."""
import re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "plugins" / "SuperSkill" / "skills"
SPECIAL = {"Router", "Craft"}
bad, total = [], 0
names = sorted(p.name for p in ROOT.iterdir() if p.is_dir())
for n in names:
    f = ROOT / n / "SKILL.md"
    if not f.exists():
        bad.append(f"{n}: no SKILL.md"); continue
    t = f.read_text(encoding="utf-8")
    m = re.match(r"---\nname: (.+)\ndescription: (.+)\n---\n", t)
    if not m:
        bad.append(f"{n}: frontmatter must be exactly name + description, one line each"); continue
    name, d = m.groups()
    total += len(d) + len(n)
    if name != n: bad.append(f"{n}: name is {name}")
    if not d.startswith("Use "): bad.append(f"{n}: description must start with 'Use'")
    if len(d) > 320: bad.append(f"{n}: description {len(d)} chars (max 320)")
    if ": " in d or " #" in d or "<" in d: bad.append(f"{n}: description breaks YAML or holds a tag")
    if "Not for" not in d: bad.append(f"{n}: description has no 'Not for' boundary")
    if len(t.splitlines()) > 170: bad.append(f"{n}: {len(t.splitlines())} lines (max 170)")
    if n not in SPECIAL:
        for h in ("## Core model", "## Build order", "## Traps", "## Invariants", "## Prove it", "## Beyond"):
            if h not in t: bad.append(f"{n}: missing '{h}'")
        if "references/tutorials.md" not in t: bad.append(f"{n}: does not link its tutorials")
    for ref in re.findall(r"\]\((references/[^)]+)\)", t):
        if not (ROOT / n / ref).exists(): bad.append(f"{n}: broken link {ref}")
    for ref in re.findall(r"SuperSkill:([A-Z0-9][\w-]+)", t):
        if ref not in names: bad.append(f"{n}: unknown skill {ref}")
r = (ROOT / "Router" / "SKILL.md").read_text(encoding="utf-8")
table = r.split("## 3. Match")[1].split("## 4.")[0]
routed = {x.strip() for x in re.findall(r"\|\s*([\w-]+)\s*\|\s*$", table, re.M)} - {"Skill", "---"}
for n in set(names) - routed - {"Router"}: bad.append(f"Router: {n} is not in the table")
for n in routed - set(names): bad.append(f"Router: {n} does not exist")
print(f"{len(names)} skills, {total} listing chars, {len(bad)} problems")
print("\n".join(bad))
sys.exit(bool(bad))
