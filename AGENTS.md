# AGENTS.md

This repository is a personal collection of agent skills in the [Agent Skills](https://agentskills.io) format. There is no application code, build, or test suite.

## Layout

- `skills/<name>/SKILL.md` is the source of truth for every skill. Edit skills only there.
- `.agents/skills` and `.claude/skills` are symlinks to `skills/`, so agents in this repository load the current versions. Do not replace them with copies.
- `README.md` lists every skill. Update the table when adding, renaming, or removing a skill.

## Writing skills

- Every skill directory has a `SKILL.md` that starts with YAML frontmatter containing `name` (matching the directory name, kebab-case) and `description`.
- The description says what the skill does and when to use it, because agents decide whether to load the skill from it.
- Keep `SKILL.md` focused on the workflow. Move long or situational detail, such as per-platform API calls, into `references/` files and link them from `SKILL.md` with relative paths.
- Skills must be **agent agnostic**: do not depend on one agent's tools, directories, or slash commands. Describe actions in plain terms and let the agent pick its tools.
- Skills must be **repository agnostic**: no names, paths, scopes, or examples from a specific project.
- Skills must be **Git-forge agnostic**: support GitHub, GitLab, Gitea, Forgejo, Bitbucket, and Azure Repos, or say clearly which ones a step covers. Call the change request a "PR" and note that GitLab calls it a merge request.
- A skill that changes remote state or pushes should run only when invoked explicitly. Say so in its description and add `agents/openai.yaml` with `policy.allow_implicit_invocation: false`.
- Write in clear, natural language with short sentences.

## Checking changes

There are no automated tests. Before committing, check that:

- the frontmatter parses and `name` matches the directory name
- every relative link in a changed skill points to an existing file
- no project-specific names or forge-only assumptions slipped in

## Git workflow

- Never commit directly to `main`. Work on a branch and open a PR; PRs are squash-merged.
- Commit messages and PR titles follow Conventional Commits with a scope, for example `feat(skills): add release-notes skill`.
- Use the `pr-description` skill to write PR titles and descriptions.
