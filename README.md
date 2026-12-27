# Skills

Personal collection of agent skills that work with any agent that supports the [Agent Skills](https://agentskills.io) format, such as Codex, Claude Code, and OpenCode.

Skills here are repository agnostic and Git-forge agnostic: they work the same in any project, on GitHub, GitLab, Gitea, Forgejo, Bitbucket, Azure Repos, and other hosts.

## Skills

| Skill | What it does |
|---|---|
| [`pr-description`](skills/pr-description/SKILL.md) | Writes a PR title and release notes for the current branch. |
| [`showcase-video`](skills/showcase-video/SKILL.md) | Records a real product walkthrough for a PR, stakeholder demo or tutorial, with optional narration and captions. |
| [`work-on-feature`](skills/work-on-feature/SKILL.md) | Implements and verifies a feature in a new worktree, delegates when useful and opens a PR for manual merge. Explicit invocation only. |
| [`setup-repo-settings`](skills/setup-repo-settings/SKILL.md) | Applies standard merge settings and default-branch protection on any forge. Explicit invocation only. |

> [!WARNING]
> `setup-repo-settings` can weaken existing branch protections. By default, it sets required approvals to zero and turns off requirements for signed commits and resolved review conversations.

## Layout

```text
skills/<name>/
  SKILL.md          # YAML frontmatter (name, description) + instructions
  references/       # optional: detail loaded only when needed
  scripts/          # optional: executable helpers
  agents/           # optional: agent-specific metadata (e.g. openai.yaml)
```

`skills/` is the single source of truth. `.agents/skills` and `.claude/skills` are symlinks to it, so agents working inside this repository pick up the current skills.

## Installing

Each agent looks for skills in its own directories. Symlink a skill into the one your agent reads; a symlink keeps it in sync with this repository.

| Agent | Personal (all projects) | Project |
|---|---|---|
| Codex | `~/.agents/skills/` | `.agents/skills/` |
| Claude Code | `~/.claude/skills/` | `.claude/skills/` |
| OpenCode | `~/.config/opencode/skills/`, `~/.agents/skills/`, or `~/.claude/skills/` | `.opencode/skills/`, `.agents/skills/`, or `.claude/skills/` |

`~/.agents/skills/` is the most widely shared location. Other agents that support Agent Skills usually read it too; check your agent's documentation.

Install one skill for every agent that reads the shared location, and for Claude Code:

```sh
name=pr-description
for dir in ~/.agents/skills ~/.claude/skills; do
  mkdir -p "$dir" && ln -sfn "$PWD/skills/$name" "$dir/$name"
done
```

Run it from the repository root. For `work-on-feature`, install both `pr-description` and `work-on-feature`. Pull this repository to update every symlinked skill.

## License

This collection is licensed under the [MIT License](LICENSE).
