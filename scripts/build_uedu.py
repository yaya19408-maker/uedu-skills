"""Build self-contained skill files for Uedu, which imports one Markdown file per skill.

Each output file is the skill followed by the full shared rules from AGENTS.md.
Run from the repo root: python3 scripts/build_uedu.py
"""
import pathlib

root = pathlib.Path(__file__).resolve().parent.parent
shared = (root / "AGENTS.md").read_text().replace("# Course Reading Assistant", "# Shared Rules", 1)
for name in ["reading-lecturer", "reading-ta"]:
    skill = (root / ".agents/skills" / name / "SKILL.md").read_text()
    skill = skill.replace("in AGENTS.md", "in the Shared Rules below").replace("AGENTS.md", "the Shared Rules below")
    out = root / "uedu" / f"{name}.md"
    out.write_text(skill.rstrip() + "\n\n" + shared)
    # Uedu takes the address of a SKILL.md, so publish the same text under that name too.
    named = root / "uedu" / name / "SKILL.md"
    named.parent.mkdir(exist_ok=True)
    named.write_text(out.read_text())
    print(out.relative_to(root), len(out.read_text().split()), "words")
