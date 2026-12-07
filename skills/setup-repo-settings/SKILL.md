---
name: setup-repo-settings
description: Apply the user's standard repository settings on any Git forge (GitHub, GitLab, Gitea, Forgejo, Bitbucket, Azure Repos) - squash-only merging with the PR title and description as the commit message, delete branch after merge, auto-merge, and a protected default branch that only accepts changes through PRs with linear history. Use only when the user explicitly invokes setup-repo-settings.
---

# Setup Repo Settings

Bring a repository's merge settings and default-branch protection in line with the standard policy below, on whichever forge hosts it. Explicit invocation authorizes changing the repository's remote settings. Run the whole workflow without asking questions, and return with the final result.

## Invocation

```text
$setup-repo-settings
$setup-repo-settings --signed-commits
$setup-repo-settings --approvals 1
$setup-repo-settings --repo <owner/name or remote URL>
```

- **Repository:** the current repository's `origin` remote, unless the user names another repository.
- **Signed commits:** off unless the user asks for them at invocation. Do not ask about them.
- **Required approvals:** `0` unless the user gives a number at invocation. Forges do not let authors approve their own PRs, so any value above zero blocks a solo maintainer from merging. Do not ask about it.
- Treat options as instructions, not shell commands. Natural-language equivalents ("require signed commits", "require one approval") count the same.

## Standard policy

Repository merge settings:

1. **Squash merging only.** Disable merge commits, rebase merging, fast-forward-only merging, and any other strategy. Make squash the default where the forge has a default.
2. **Squash commit message = PR title + PR description.** The PR title becomes the commit subject and the description becomes the commit body.
3. **Delete the source branch after merge** by default.
4. **Auto-merge enabled** (merge automatically once requirements pass), where the forge needs it switched on.
5. **Review conversations are not required** to be resolved before merging. Turn that requirement off if it is on.

Default branch protection:

6. **Default branch.** Use the repository's existing default branch. Only when the repository has no default branch yet (for example, an empty repository), use `main`. Never rename or switch an existing default branch.
7. **Changes only through PRs.** Block direct pushes for everyone, while PR merges keep working.
8. **Required approvals** as selected above (default `0`).
9. **No force pushes** and **no deletion** of the default branch.
10. **Linear history.** Use the forge's setting when it has one. Squash-only merging with direct pushes blocked already produces linear history, so record "implied by squash-only" where no setting exists.
11. **Signed commits** only when requested.

Do not add required status checks, CI requirements, code-owner reviews, or other rules outside this policy. Leave unrelated settings untouched.

## Workflow

### 1. Identify the repository and forge

1. Resolve the remote URL and parse host, owner or namespace, and repository name.
2. Identify the forge from the host. For custom domains, probe the API without credentials where possible:
   - Gitea: `GET /api/v1/version`. Forgejo also answers `GET /api/forgejo/v1/version`.
   - GitLab: `GET /api/v4/version` (may need a token) or the `/users/sign_in` page.
   - Bitbucket Data Center: `GET /rest/api/1.0/application-properties`.
   - Azure DevOps Server: `/_apis/connectionData`.
3. Read the matching reference file. Read only the one you need:
   - GitHub: [references/github.md](references/github.md)
   - GitLab: [references/gitlab.md](references/gitlab.md)
   - Gitea and Forgejo: [references/gitea-forgejo.md](references/gitea-forgejo.md)
   - Bitbucket Cloud and Data Center: [references/bitbucket.md](references/bitbucket.md)
   - Azure Repos: [references/azure-repos.md](references/azure-repos.md)

### 2. Find credentials

Prefer, in order: forge tools provided by the agent environment, the forge's official CLI already logged in to that host, then a token already present in the environment or the CLI's config. Never print tokens. If no credentials with admin rights on the repository are available, stop and report what is needed (which CLI login or which token and scopes). Do not install tools system-wide without saying so.

### 3. Read the current state

Read the repository settings, the default branch, and every existing protection rule that covers the default branch. Record the current value of every policy item so you can report before and after.

### 4. Apply the difference

- Change only what differs from the policy. A repository that already matches needs no writes.
- Update existing rules instead of creating duplicates. When the reference names a rule the skill owns (for example a ruleset or policy named `setup-repo-settings`), update that one. When another rule already covers the branch, update it in place only for the fields this policy owns, and keep its other settings.
- Apply merge settings and any message-template file before turning on branch protection, so the setup does not have to go through a PR. If protection is already active and a file must be committed, commit it on a new branch and open a PR for it, then report the PR.
- If a write fails because of plan, edition, or permission limits, keep going with the remaining items and record the failure with the forge's message.

### 5. Verify

Read everything back after writing. Where the forge exposes effective rules (rules that actually apply after plan limits), verify against those, not only against what was saved. Treat a setting as applied only when the read-back confirms it.

### 6. Report

Return one result, without asking follow-up questions:

- Repository, forge, and default branch.
- A table of every policy item with its status: **applied** (changed now), **already set**, **implied** (achieved by another setting, with the reason), **not supported** (the forge has no equivalent), or **blocked** (plan, edition, or permission limit, with the forge's message and what would unblock it).
- Any file committed or PR opened.
- Any setting that only partly matches, such as a squash message the forge fills in differently.
