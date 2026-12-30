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
rows = [[c.strip() for c in l.strip("|").split("|")] for l in table.splitlines() if l.startswith("|")]
rows = [c for c in rows if c[0] not in ("Skill", "---")]
routed = [c[0] for c in rows]
for n in set(names) - set(routed) - {"Router"}: bad.append(f"Router: {n} is not in the map")
for n in set(routed) - set(names): bad.append(f"Router: {n} does not exist")
for n in set(routed):
    if routed.count(n) > 1: bad.append(f"Router: {n} is listed twice")
for c in rows:
    if len(c) != 4 or not all(c): bad.append(f"Router: {c[0]} needs four filled columns"); continue
    # Skill names are capitalised and hyphenated, or stand before " if" / after "rather: ".
    for ref in re.findall(r":\s*([A-Z0-9][\w-]+)", c[2]) + re.findall(r"(?:^|; | or )([A-Z0-9][\w-]+)(?= if| or )", c[3]):
        if ref not in names: bad.append(f"Router: {c[0]} names unknown skill {ref}")
        if ref == c[0]: bad.append(f"Router: {c[0]} names itself")
projects = r.split("| Project | Open |")[1].split("## 5.")[0]
for l in projects.splitlines()[2:]:
    if l.startswith("|"):
        used = [n for n in names if re.search(rf"(?<![\w-]){re.escape(n)}(?![\w-])", l.split("|")[2])]
        if not 1 <= len(used) <= 3: bad.append(f"Router: project row opens {len(used)} skills: {l}")
print(f"{len(names)} skills, {total} listing chars, {len(bad)} problems")
print("\n".join(bad))
sys.exit(bool(bad))
