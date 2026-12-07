---
name: work-on-feature
description: Implement a requested feature in a new Git worktree and branch, commit progressively, push to origin, and open a pull request using pr-description. Use only when the user explicitly invokes work-on-feature; never select it automatically for an ordinary feature request.
---

# Work on Feature

Carry the requested feature through implementation, incremental commits, verification, and an open pull request. Explicit invocation authorizes this workflow, including pushing and creating the PR, within the session's execution permissions. Follow any narrower instructions the user gives without asking them to authorize the same steps again.

## Inputs and invocation

```text
$work-on-feature Implement email notifications
$work-on-feature --base develop Implement email notifications
```

- **Feature:** use the request and relevant conversation context. Ask for missing requirements only when they materially affect implementation.
- **Base branch:** accept optional `--base <branch>`; default to `main`. This is a branch on `origin` and determines both the starting point and the PR target. Interpret the option as an instruction, not a shell command. If `--base` has no value or conflicts with another explicit branch instruction, clarify before creating the branch.
- **Repository:** use the current repository or the one identified by the user. If the request explicitly spans multiple repositories, perform the workflow separately for each. Clarify only when the intended repository cannot be determined.

## Establish context

1. Read applicable repository instructions and inspect Git status, remotes, existing branches, and worktrees.
2. Understand the intended behavior and the checks needed to verify it.
3. Locate and read the repository's `pr-description` skill, or an available personal copy when the repository has none. Supply the selected base as its target branch so the user does not need to repeat it.
4. Determine the hosting service (forge) from the `origin` URL and use its available authenticated tools, CLI, or API for the PR. Do not assume every repository is on GitHub. See [Forge support](#forge-support).

An issue is not a prerequisite. Do not create an issue or post issue comments merely because this skill was invoked. When the user explicitly asks to open an issue for a PR, use the forge's native issue tracker and include the PR link in the issue. Do not add an extra issue section to the PR description.

## Forge support

"PR" in this skill means the forge's equivalent: a pull request on GitHub, Gitea, Forgejo, and Bitbucket, or a merge request on GitLab.

1. Identify the forge from the `origin` host. Self-hosted instances often use custom domains, so when the host name is not conclusive, check which configured CLI is logged in to that host or probe the instance's API (for example `/api/v1/version` for Gitea and Forgejo, `/api/v4/version` for GitLab).
2. Prefer tools in this order: dedicated forge tools provided by the agent environment, then the forge's official CLI, then its REST API with existing credentials. Common CLIs:
   - GitHub: `gh pr create`, `gh pr view`
   - GitLab: `glab mr create`, `glab mr view`
   - Gitea: `tea pulls create`, `tea pulls`
   - Forgejo: `fj` or `tea`, or the Gitea-compatible API
3. Check that the CLI is installed and authenticated for the `origin` host before using it. Do not install tools or request new credentials without telling the user what is needed.
4. If no authenticated route is available, push the branch, report the blocker, and give the user the generated title and body with the forge's compare or new-PR URL so they can open it manually.

## Create the worktree and branch

1. Fetch the selected base from `origin` and verify that the remote branch exists. Use the freshly fetched remote commit, not a potentially stale local branch. Do not silently substitute another base when fetching or resolving it fails.
2. Choose a descriptive new branch name following repository conventions; otherwise use `feat/<feature-slug>`. Check local and remote names and append a numeric suffix if necessary instead of overwriting an existing branch.
3. Use the repository's established worktree directory. If there is none, use `<primary-checkout-parent>/worktrees/<repository-name>-<feature-slug>`, locating the primary checkout through `git worktree list`. Choose an unused path, adding a numeric suffix if needed.
4. Create the new branch and worktree from the selected remote commit. Perform all edits, checks, and commits inside that worktree, following its applicable instructions. Preserve the original checkout and its uncommitted changes.

When resuming the same task, reuse its established worktree and branch rather than creating duplicates.

## Implement and commit progressively

- Implement the requested behavior with the tests and documentation appropriate to the change and repository requirements.
- Commit after completing coherent portions of the work. Include related implementation, tests, and documentation together, and run relevant checks before each commit. Do not defer all commits until the end of a multi-step implementation or create arbitrary commits for individual saves.
- Stage only files belonging to the task. Follow repository commit conventions and hooks, including changelog requirements.
- Keep making progress until the requested outcome is complete. Resolve questions from repository evidence whenever possible and ask only when a material ambiguity remains.

## Verify completion

1. Run checks appropriate to the change and all required repository gates, using dependencies that match the worktree's lockfiles.
2. Review the complete diff and commits against the selected base, including untracked files. Fix problems introduced by the work and commit the remaining changes.
3. Confirm that the task's changes are committed and the worktree is clean. Do not discard unrelated changes to achieve a clean status.
4. Resolve failed checks where possible. If required verification remains blocked, preserve the work and report the exact blocker and completed checks; do not claim completion or publish a ready PR unless the user explicitly authorizes proceeding with that limitation.

## Push and open the PR

1. Once implementation and verification are complete, push the new branch to `origin` with upstream tracking. Push the feature branch explicitly; never push directly to the selected base or force-push to resolve a rejection.
2. Use `pr-description` to generate the title and body from the final commits and diff against the selected base. Follow its exact simple or complex format without extra fields, sections, checklists, or footers.
3. Open a regular PR from the pushed branch into the selected base. Put the generated title and body in their separate platform fields, following `pr-description`.
4. Read back the saved PR. Verify its base branch, head branch and commit, title, and body against the intended values.

If a push or PR request is interrupted or has an uncertain outcome, inspect the remote branch and matching PR before retrying. Reuse a matching PR for this task instead of creating another one. If access or another dependency remains unavailable after checking, report the concrete blocker and preserve the completed work; do not keep blindly retrying or claim that publishing succeeded.

## Handoff

Return the PR link, worktree location, branch, and verification results. Keep verification details and other handoff context in the conversation, outside the PR title and body. The workflow ends with the verified open PR; retain the worktree for follow-up and leave merging to the user.
