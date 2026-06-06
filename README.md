# Skills

A collection of public [Claude](https://claude.com/claude-code) agent skills.

Each subfolder is a self-contained skill: a `SKILL.md` that tells Claude what the
skill does and how to run it, plus any scripts, references, and assets it needs.

## Skills in this repo

| Skill | What it does |
|---|---|
| [`elite-resume-builder`](elite-resume-builder/) | Turns any CV or resume into a polished, investment-banking-grade PDF in three styles. Restructures and sharpens real content; never fabricates. |

## Installing a skill

For **Claude Code**, copy the skill's folder into your skills directory:

```bash
# macOS / Linux
cp -r elite-resume-builder ~/.claude/skills/

# Windows (PowerShell)
Copy-Item -Recurse elite-resume-builder $env:USERPROFILE\.claude\skills\
```

Then start Claude Code and the skill is available. See each skill's own
`README.md` for its requirements (some need extra tools installed) and usage.

## License

[MIT](elite-resume-builder/LICENSE) per skill. Free to use, modify, and distribute.
