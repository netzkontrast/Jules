# OpenSkills Usage Guide

This project includes [OpenSkills](https://github.com/numman-ali/openskills) for managing AI agent skills.

## Installation

`openskills` is installed as a development dependency. You can run it using `npx`.

## Common Commands

### List Skills
To see all installed skills:
```bash
npx openskills list
```

### Install Skills
To install a skill (e.g., from Anthropic's marketplace):
```bash
npx openskills install anthropics/skills
```
Or a specific skill from a repo:
```bash
npx openskills install <github-user>/<repo-name>
```

### Read a Skill
To load a skill's instructions (usually done by the agent):
```bash
npx openskills read <skill-name>
```

### Sync to AGENTS.md
To update the `AGENTS.md` file with available skills:
```bash
npx openskills sync
```

## Creating Skills
You can create local skills in `.claude/skills/<skill-name>/SKILL.md`. See the [OpenSkills documentation](https://github.com/numman-ali/openskills) for details on the format.
