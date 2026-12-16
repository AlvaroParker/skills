---
name: pr-description
description: Generate a concise, well-structured PR title and description for the current branch. Use this skill whenever the user asks to write, draft, or generate a pull request description, PR summary, PR body, or merge request description, or to create or update a pull request. Also trigger when the user says things like "describe this PR", "what changed in this branch", or "summarize changes for a PR".
---

# PR Description Generator

Generate a clear, concise pull request title and description by analyzing the diff between the current branch and the target branch. Follow one of the exact formats below; do not add fields or sections.

The format is the same on every Git host. "PR" here also covers GitLab merge requests and the pull requests of Gitea, Forgejo, Bitbucket, and other forges.

## Inputs

- The **target branch** is the destination name on the forge, such as `main` or `develop`. Use the request, calling workflow or existing PR to identify it. Ask if the target is unclear.
- The **comparison base** is the Git commit used to describe the change. If the caller supplies a commit or ref for that target, resolve it once to a commit ID.

Without a supplied base, resolve `refs/heads/<target>` locally only for a repository with no remotes or an explicitly local comparison. Otherwise identify the destination remote, which may differ from the push remote in a fork. Run `git fetch <remote> refs/heads/<target>`. Only if it succeeds, immediately capture the commit ID with `git rev-parse --verify 'FETCH_HEAD^{commit}'`.

If the destination is ambiguous or the comparison fails, stop and explain what is missing. Never silently substitute a same-named local branch or a different target.

## How to gather context

Use the same comparison commit for `<base>` throughout.

1. Run `git log --oneline <base>..HEAD` to see the commits unique to this branch.
2. Run `git diff <base>...HEAD` to see the changes since the common ancestor.
3. For a large diff, use `git diff --stat <base>...HEAD` for an overview and inspect individual files as needed.

## Deciding the format

After reviewing the diff, decide whether the PR is **simple** or **complex**:

- **Simple**: the changes are straightforward additions, removals, or modifications that speak for themselves. A few files changed, a single concern addressed.
- **Complex**: the changes span multiple concerns, involve architectural decisions, or touch many files in ways that benefit from explanation.

Most PRs are simple. Default to the simple format unless the changes genuinely need explanation.

## Simple PR format

```
Title: <type>(<scope>): <short imperative title>

Release notes:

- <change 1>
- <change 2>
- ...
```

## Complex PR format

```
Title: <type>(<scope>): <short imperative title>

<1-3 sentences explaining the motivation behind these changes>

Release notes:

- <change 1>
- <change 2>
- ...
```

## Strict format contract

- These formats are complete output schemas, not starting points to extend. Use only the fields shown, in the exact order shown.
- A simple PR contains only the title and release notes. A complex PR adds only the unlabelled motivation paragraph of 1-3 sentences before `Release notes:`.
- Preserve the literal labels `Title:` and `Release notes:` in a combined draft. Do not turn them into Markdown headings or bold labels, rename them, or add a heading for the motivation paragraph.
- Do not add any extra fields or sections, including `Summary`, `Motivation`, `Implementation`, `Testing`, `Test plan`, `Validation`, `Checklist`, `Breaking changes`, or `Related issues`. Do not append a preamble, conclusion, signature, attribution, or footer.
- Release notes must remain a flat list of concise changes. Do not hide extra sections in nested bullets, labelled entries, tables, checkboxes, or paragraphs after the list. Replace the example placeholders with actual changes; do not emit `...`.
- Do not merge a repository or hosting-platform PR template into this format. Communicate verification results, review checklists, and other handoff details separately in the conversation, outside the PR title and body.

## Writing the title

Follow the Conventional Commits 1.0.0 style more closely and use this format: `<type>(<scope>): <description>`.

Always include a scope. Do not emit titles like `feat: ...` or `fix: ...` without one.

Common types:

- `feat` — new feature or capability
- `fix` — bug fix
- `perf` — performance improvement
- `chore` — maintenance, dependencies, tooling
- `refactor` — restructuring without behavior change
- `docs` — documentation only
- `style` — formatting, whitespace (no logic change)
- `test` — adding or updating tests

Use the smallest clear scope that describes the primary area affected by the PR, usually a domain, module, route, or subsystem such as `auth`, `api`, `billing`, `db`, `ui`, or `docs`. Prefer scopes already used in the repository's commit history when they fit. If the PR touches multiple areas, choose the single scope that best explains the main purpose of the branch instead of listing several scopes.

The description after the colon uses **imperative mood** (e.g., `feat(auth): add Entra issuer validation`, not `feat(auth): added Entra issuer validation`). Think of it as completing the sentence "This PR will...".

Good title examples:

- `feat(settings): add theme switcher`
- `fix(auth): handle expired session redirects`
- `perf(api): reduce duplicate user queries`
- `refactor(db): split account lookup helpers`

Bad title examples:

- `feat: add theme switcher` - missing scope
- `feat(settings): added theme switcher` - not imperative
- `improve(settings): theme switcher` - vague type and no verb

Keep the full title under 70 characters.

## Writing release notes entries

Each entry is an **elliptical sentence**: the subject is omitted and the verb is in **past simple** tense.

Good examples:

- Added utility function for parsing query parameters
- Removed deprecated authentication middleware
- Updated user creation endpoint to validate email format
- Fixed null pointer exception in job scheduler
- Implemented team assignment logic

Bad examples (don't do these):

- "Add utility function" (imperative, not past simple)
- "We added a utility function" (includes subject)
- "Utility function for parsing query parameters" (no verb)
- "Added utility function for parsing query parameters. This function takes a string and returns an object." (too long, should be one concise line)

## Guidelines

- One entry per logical change. If a commit touched three files to accomplish one thing, that's one entry, not three.
- Group related changes into a single entry when they serve the same purpose.
- Order entries by importance or logical flow, not by commit order.
- Leave out trivial changes (formatting, import reordering) unless they are the point of the PR.
- Keep entries factual and specific. "Improved code" is useless; "Refactored input validation into separate module" is helpful.

## Output

When returning a draft, print only the selected format as plain text, beginning with `Title:`. Do not wrap it in a code block or add explanatory text. The user should be able to copy-paste it directly.

When creating or updating a PR through a tool, CLI, or API, put the title value in the platform's title field without the `Title:` prefix. Put only the remaining content in the body: `Release notes:` and its bullets for a simple PR, or the motivation paragraph followed by `Release notes:` and its bullets for a complex PR. Do not repeat the title in the body.

Before returning or submitting the PR, compare the title and body against the selected format. Remove every extra field, section, and wrapper; check the title's scope, imperative mood, and length, and the release notes' past-simple verbs. Keep this check internal. After creating or updating a PR, read back the saved title and body to verify that the platform retained the exact submitted format.
