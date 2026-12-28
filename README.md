# uedu-skills

Skills for the course AI assistant on Uedu, used for the Weekly Reading Log for Critical Literacy.

- `AGENTS.md`: rules shared by both roles, the depth levels, and the log content.
- `CLAUDE.md`: imports AGENTS.md for Claude Code.
- `system-prompt.template.md`: role assignment by group code and week. Fill it in and paste it into the course system prompt, not into this repo.
- `.agents/skills/reading-lecturer/SKILL.md`: Lecturer role.
- `.agents/skills/reading-ta/SKILL.md`: TA role.
- `resources/action-resources.template.md`: template for the action resource list used in Questions 8 and 9. Fill it in, convert it to DOCX or PDF, and upload it to the course knowledge base.
- `uedu/`: self-contained skill files for Uedu, which imports one Markdown file per skill. Each one is the skill plus the full shared rules. Rebuild with `python3 scripts/build_uedu.py` after any change to AGENTS.md or a skill. The same text is also written to `uedu/<name>/SKILL.md`, for Uedu's import by SKILL.md address.
- `GEMINI.md`: imports AGENTS.md for Gemini CLI.
- `tests/`: scripted student turns, a sample article, and fake role codes for testing any model.
- `.claude/skills`: a symlink to `.agents/skills`, so Claude Code finds the same skills. Codex and Antigravity read `.agents/skills` directly.

To test a skill alone in AIDA, tell the assistant the role and support level at the start, for example "Role: TA. Support level: 1."
