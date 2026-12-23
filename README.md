# Skills

Every Claude Code skill made or kept on this PC, in one repo. Claude reads them from here through links:

| Link | Points to | Loaded |
| --- | --- | --- |
| `~/.claude/skills` | this folder | every top-level skill, in every session |
| `~/Dotfiles/skills` | this folder | (where they lived before; the link keeps old paths working) |
| `Projects/aMAZEd/.claude/skills/lively-ux` | `lively-ux/` | in aMAZEd |
| `Design language/.claude/skills/run-playground` in Dotfiles' quickshell, aMAZEd and FM | `projects/design-language/run-playground/` | only in Design language |

- A top-level folder with a `SKILL.md` is a skill every session sees.
- `projects/<project>/<skill>/` is a skill for one project only: that project's `.claude/skills/<skill>` links to it, so it stays out of other sessions.
- Ignored: `synced/` and `.trash/` (Claude writes those), eval workspaces and downloads (`charles-skills-main/`, `*.zip`).

This folder is on the Games drive. udisks mounts that drive at login, not at boot, so a Claude session started before it's mounted has no personal skills.
