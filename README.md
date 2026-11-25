# Skills

Public agent skills for [Claude Code](https://claude.com/claude-code).

A skill is a folder with a `SKILL.md` that tells Claude what the skill does and how to run it, plus the scripts, references and assets it needs. Each folder here stands on its own.

## Skills in this repo

| Skill | What it does | Needs |
| --- | --- | --- |
| [`elite-resume-builder`](elite-resume-builder/) | Turns a CV or resume into a typeset, finance-style PDF in one of three styles. It restructures and sharpens real content and never invents any | Python 3 and XeLaTeX |

## Install a skill

Copy the skill's folder into your Claude Code skills folder.

```bash
git clone https://github.com/Wammiri/Skills.git
cd Skills

# macOS or Linux
mkdir -p ~/.claude/skills
cp -r elite-resume-builder ~/.claude/skills/
```

```powershell
# Windows (PowerShell)
New-Item -ItemType Directory -Force $env:USERPROFILE\.claude\skills
Copy-Item -Recurse elite-resume-builder $env:USERPROFILE\.claude\skills\
```

Start a new Claude Code session and the skill is available. Each skill's own README lists the tools it needs and how to use it: see [elite-resume-builder](elite-resume-builder/README.md).

## Repo structure

```text
elite-resume-builder/
  SKILL.md       instructions Claude follows
  README.md      requirements, install and usage
  scripts/       reading the source CV and rendering the PDF
  references/    the writing standard, the styles and the data format
  assets/fonts/  fonts bundled so output looks the same everywhere
```

## Licence

[MIT](LICENSE).

## Author

[Isaac Olorode](https://isaac.aperio.finance)
