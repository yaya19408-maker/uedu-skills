# uedu-skills

Skills for the course AI assistant on Uedu, used for the Weekly Reading Log for Critical Literacy.

- `AGENTS.md`: rules shared by both roles, the depth levels, and the log content.
- `CLAUDE.md`: imports AGENTS.md for Claude Code.
- `system-prompt.template.md`: role assignment by group code and week. Fill it in and paste it into the course system prompt, not into this repo.
- `.agents/skills/reading-lecturer/SKILL.md`: Lecturer role.
- `.agents/skills/reading-ta/SKILL.md`: TA role.
- `.claude/skills`: a symlink to `.agents/skills`, so Claude Code finds the same skills. Codex and Antigravity read `.agents/skills` directly.

To test a skill alone in AIDA, tell the assistant the role and support level at the start, for example "Role: TA. Support level: 1."
