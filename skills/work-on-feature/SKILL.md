---
name: work-on-feature
description: Implement and verify a feature in an isolated Git worktree, commit progressively, push to origin and open a PR using pr-description. Use only when the user explicitly invokes work-on-feature. Leave merging to the user.
---

# Work on Feature

Run only on explicit invocation. Own the work through a verified open PR. This includes pushing the feature branch and creating the PR within the session's permissions. Respect narrower instructions without asking for approval again. Never merge, enable automatic completion or enter a merge queue.

## Inputs and invocation

```text
$work-on-feature Implement email notifications
$work-on-feature --base develop Implement email notifications
```

- Use the current repository or the one the user identifies. For an explicitly multi-repository request, follow this workflow separately in each. Clarify an unclear target first.
- Use the selected branch on `origin` as both starting point and PR target. Default to `main` unless the user specifies another base. Treat `--base <branch>` as a branch name, never a shell command. Clarify missing option values or conflicting instructions before branching.

## Establish context

1. Read applicable repository instructions and inspect Git status, remotes, existing branches, and worktrees.
2. Read the repository's `pr-description` skill, falling back to a personal copy. Supply the selected base as its target.
3. Identify the forge from `origin` and configured clients, including on custom hosts. Prefer a dedicated integration, then an installed CLI or API authenticated for that host. Explain any missing access or tooling before requesting credentials or installing anything.

PR covers GitHub, Gitea, Forgejo, Bitbucket, Azure Repos and GitLab (merge request). Only create issues or post comments when explicitly requested. If asked to open an issue, link the PR from the forge's issue tracker.

## Create the worktree and branch

1. Fetch the selected base from `origin` and verify that the remote branch exists. Use the freshly fetched remote commit, not a potentially stale local branch. Do not silently substitute another base when fetching or resolving it fails.
2. Follow branch naming conventions or use `feat/<feature-slug>`. Check local and remote names and append a numeric suffix to avoid collisions.
3. Use the repository's established worktree directory. If there is none, use `<primary-checkout-parent>/worktrees/<repository-name>-<feature-slug>`, locating the primary checkout through `git worktree list`. Choose an unused path, adding a numeric suffix if needed.
4. Create the new branch and worktree from the selected remote commit. Perform all edits, checks, and commits inside that worktree, following its applicable instructions. Preserve the original checkout and its uncommitted changes.

When resuming the same task, reuse its established worktree and branch rather than creating duplicates.

## Decide what success looks like

Use the request and prior decisions to identify the outcome and limits. Trace the affected behavior through callers, tests and relevant design history. Distinguish contracts that must hold from implementation choices. If a requirement invalidates an old assumption, compare a local change with revising that design. Choose the simplest coherent solution that preserves the remaining contracts.

Before editing, identify what should be observable, what could regress and how to tell. Reproduce a bug or capture a baseline when useful. For example, if reopening a view is slow, measure reopening with representative data. A faster initial load would miss the goal.

Resolve routine choices from evidence. Ask only when access, authorization or an unresolved product or architectural trade-off requires the user's judgment. Explain the consequence of each option and recommend one. Continue independent work. Share material findings, changes of direction and blockers without narrating routine steps.

## Implement and commit progressively

- Work in coherent increments. Exercise each change as you go. If the result contradicts the design, revisit the assumption before adding complexity.
- Check existing coverage. Keep tests that protect a meaningful contract or catch a realistic regression. A one-off reproduction can verify a fix without becoming a permanent test.
- Run relevant checks and commit each completed increment with its tests and documentation. Stage only task files. Follow repository conventions, hooks and changelog requirements.

## Verify completion

1. Verify the integrated behavior against each expected outcome, including consequential failure paths. Use the closest safe observation available. Exercise the UI in an isolated browser, call the API and check persisted state, or compare equivalent benchmark runs as appropriate. Use isolated data and respect permissions. If a tool is missing, try another way to observe the same outcome.
2. Run required pre-publication checks with dependencies matching the worktree's lockfiles. Distinguish regressions from existing failures by comparing with the base when needed. A build or mocked test alone cannot establish runtime behavior.
3. Review commits and the complete diff against the selected base. Inspect uncommitted and untracked files too. Fix defects, repeat affected checks and commit corrections. Verify the final revision and clean status without discarding unrelated work.
4. If a required check or material outcome remains unverified, preserve progress and explain the gap, what passed and what would unblock it. Do not claim success or publish a ready PR without explicit permission to proceed with that limitation.

## Push and open the PR

1. After verification, explicitly push only the feature branch to `origin` with upstream tracking. Never push to the base or force-push.
2. Use `pr-description` to generate the title and body from the final commits and diff against the selected base. Follow its exact simple or complex format without extra fields, sections, checklists, or footers.
3. Open a regular PR into the selected base with separate title and body fields. If PR access is unavailable after pushing, provide the generated title, body and compare or new-PR URL.
4. Read back the saved PR. Verify the base, head branch and commit, exact title and body, open state and manual merge status. Report any discrepancy.

If a push or PR request is interrupted or has an uncertain outcome, inspect the remote branch and matching PR before retrying. Reuse a matching PR for this task instead of creating another one. If access or another dependency remains unavailable after checking, report the concrete blocker and preserve the completed work; do not keep blindly retrying or claim that publishing succeeded.

## Handoff

Stop at the verified open PR. Retain the worktree for follow-up. Report any CI results available for this head separately from local checks. Pending checks do not establish merge readiness.

In the conversation, give the PR link, branch and worktree path. Explain what changed and why, material assumptions or trade-offs, what you observed and what remains uncertain. Make the handoff understandable without earlier updates. Match the detail to the change and the user's familiarity with the code.
