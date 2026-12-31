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

This folder is on the Games drive, which the system mounts at boot (`~/Nixos`, `flake.nix`). If the drive isn't there, the PC starts without it and Claude has no personal skills.

## The skills

| Skill | For |
| --- | --- |
| `candor` | Honest verdicts on code, plans and ideas instead of agreement |
| `cuteness` | Making a character, icon or small moment read as cute, with numbers |
| `game-expert` | Level design, game UI and rewards |
| `graphify` | Questions about a codebase, answered from a graph of it |
| `lively-ux` | Motion, feedback and personality for a dull interface |
| `m3e-ui` | Material 3 Expressive with Google's real numbers |
| `pixel-car-game` | A 3D car game that reads as pixel art: drifting, weather, repairs, models and story |
| `ux-expert` | UX in the manner of Material 3 Expressive and Apple's guidelines |
| `charles-app-audit` | What can get a quickly built app hacked, sued or a surprise bill |
| `charles-color-analysis` | Measuring and fixing the colour of a picture or palette |
| `charles-create-graphics`, `charles-create-posters` | Posters and social pictures |
| `charles-design-laws`, `charles-design-principles`, `charles-design-tips` | Building or reviewing a screen by rules |
| `charles-extract-aesthetic` | Turning examples of a look into a guide |
| `charles-hero-effects`, `charles-hero-mockups`, `charles-liquid-glass` | The top of a landing page |
| `charles-polish`, `charles-unslop`, `charles-unreasonable-craft` | Taking an interface from fine to exceptional |
| `charles-store-screenshots` | App Store and Google Play screenshots |
| `charles-ux-animation` | How an interface moves and responds |
| `projects/design-language/run-playground` | Running the design language's component playground |

Not everything here is Jot's own work: the `charles-*` skills are from [LemonFace0309/charles-skills](https://github.com/LemonFace0309/charles-skills), and `graphify` is by [safishamsi](https://github.com/safishamsi).
