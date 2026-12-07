# Skills

Personal collection of agent skills. Each skill lives in its own directory under `skills/` and contains a `SKILL.md` with YAML frontmatter (`name`, `description`) followed by the instructions.

Skills here are written to be repository agnostic and Git-forge agnostic, so they work the same on GitHub, GitLab, Gitea, Forgejo, and other hosts.

## Installing

Symlink or copy a skill directory into your agent's skills directory, for example:

```sh
ln -s "$PWD/skills/<skill-name>" ~/.claude/skills/<skill-name>
```
