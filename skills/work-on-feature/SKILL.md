---
name: work-on-feature
description: Implement and verify a feature in an isolated Git worktree, commit progressively, push to origin and open a PR using pr-description. Use only when the user explicitly invokes work-on-feature. Leave merging to the user.
---

# Work on Feature

Run only on explicit invocation. Own the work through a verified open PR. This includes pushing the feature branch and creating the PR within the session's permissions. Respect narrower instructions without asking for approval again. Never merge the PR, enable auto-merge or auto-complete, or enter a merge queue.

Use other skills only for compatible parts of the job. Their defaults cannot expand permissions, replace the selected base or PR format, or authorize extra remote actions.

## Inputs and invocation

```text
$work-on-feature Implement email notifications
$work-on-feature --base develop Implement email notifications
```

- Use the current repository or the one the user identifies. For an explicitly multi-repository request, follow this workflow separately in each. Clarify an unclear target first.
- Select the base separately for each repository after reading its instructions. Use the user's explicit choice (including `--base <branch>`) first, then the repository's documented base for this kind of work. If neither specifies a base, use `main`.
- Use the selected branch on `origin` as both starting point and PR target. Treat the value as a branch name, never a shell command. Clarify missing option values or conflicting choices at the same priority before branching.

## Establish context

1. Read applicable repository instructions and inspect Git status, remotes, existing branches, and worktrees.
2. Read the repository's `pr-description` skill, falling back to a personal copy.
3. Identify the forge from `origin` and configured clients, including on custom hosts. Prefer a dedicated integration, then an installed CLI or API authenticated for that host. Explain any missing access or tooling before requesting credentials or installing anything.

PR covers GitHub, Gitea, Forgejo, Bitbucket, Azure Repos and GitLab (merge request). Only create issues or post comments when explicitly requested. If asked to open an issue, link the PR from the forge's issue tracker.

## Create the worktree and branch

1. Fetch the selected branch from `origin` and record the fetched commit ID as the comparison base. Never substitute a local branch or another base if the fetch or resolution fails.
2. Follow branch naming conventions or use `feat/<feature-slug>`. Check local and remote names and append a numeric suffix to avoid collisions.
3. Use the repository's established worktree directory. If there is none, use `<primary-checkout-parent>/worktrees/<repository-name>-<feature-slug>`, locating the primary checkout through `git worktree list`. Choose an unused path, adding a numeric suffix if needed.
4. Create the new branch and worktree at the recorded commit. Perform all edits, checks, and commits inside that worktree, following its applicable instructions. Preserve the original checkout and its uncommitted changes.

On resumption, reuse this task's worktree, branch and matching PR. Check their current state before continuing. If another push could trigger an automatic merge, stop before pushing and flag it.

## Decide what success looks like

Use the request and prior decisions to identify the outcome and limits. Trace the affected behavior through callers, tests and relevant design history. Distinguish contracts that must hold from implementation choices. If a requirement invalidates an old assumption, compare a local change with revising that design. Choose the simplest coherent solution that preserves the remaining contracts.

Before editing, identify what should be observable, what could regress and how to tell. Reproduce a bug or capture a baseline when useful. For example, if reopening a view is slow, measure reopening with representative data. A faster initial load would miss the goal.

Resolve routine choices from evidence. Ask only when access, authorization or an unresolved product or architectural trade-off requires the user's judgment. Explain the consequence of each option and recommend one. Continue independent work. Share material findings, changes of direction and blockers without narrating routine steps.

## Choose how to divide the work

Handle straightforward or tightly coupled changes yourself. When parallel work, a separate context or an independent assessment would materially improve speed or quality, delegate bounded tasks to subagents using [Delegation and review](references/delegation-and-review.md). Weigh that benefit against briefing, usage and integration costs. You own the final result.

## Implement and commit progressively

- Work in coherent increments. Exercise each change as you go. If the result contradicts the design, revisit the assumption before adding complexity.
- Check existing coverage. Keep tests that protect a meaningful contract or catch a realistic regression. A one-off reproduction can verify a fix without becoming a permanent test.
- Run relevant checks and commit each completed increment with its tests and documentation. Stage only task files. Follow repository conventions, hooks and changelog requirements.

## Verify completion

1. Verify the integrated behavior against each expected outcome, including consequential failure paths. Use the closest safe observation available. Exercise the UI in an isolated browser, call the API and check persisted state, or compare equivalent benchmark runs as appropriate. Use isolated data and respect permissions. If a tool is missing, try another way to observe the same outcome.
2. Run the repository's checks with dependencies matching the worktree's lockfiles. Compare failures with the base when needed. A build or mocked test alone cannot establish runtime behavior.
3. On resumption or after integrating newer base changes, refresh the comparison commit from the same branch on `origin`. Review commits and the complete diff against that commit. Inspect uncommitted and untracked files too. For consequential risks that tests may miss, such as a migration breaking existing clients, seek an [independent review](references/delegation-and-review.md) when available, even if you implemented the change alone.
4. Check findings against the request and code. Fix confirmed defects, repeat affected checks and commit corrections. Verify the final revision and clean status without discarding unrelated work.
5. Respect the checks and reviews the user or repository requires before each step. Try to resolve blocked verification. If a prerequisite or material verification gap remains, stop before that step, retain local commits and explain what passed and what would unblock it. Get explicit permission to proceed with the gap, even for a draft.

Some checks run only on a pushed branch or an open PR. Take the authorized step that triggers them once its prerequisites pass. Check the result for that commit and report pending or unavailable evidence as such.

## Push and open the PR

1. Once pre-push checks pass, explicitly push only the feature branch to `origin` with upstream tracking. Never push to the base or force-push.
2. Give `pr-description` the selected branch name as the PR target and the commit ID used for final review as the comparison base. Generate the title and body in its exact simple or complex format without extra fields, sections, checklists, or footers.
3. Open a regular PR into the selected base with separate title and body fields. If PR access is unavailable after pushing, provide the generated title, body and compare or new-PR URL.
4. Read back the saved PR. Verify the base, head branch and commit, exact title and body, open state and manual merge status. Report any discrepancy.

If a push or PR request is interrupted or has an uncertain outcome, inspect the remote branch and matching PR before retrying. Reuse a matching PR for this task instead of creating another one. If access or another dependency remains unavailable after checking, report the concrete blocker and preserve the completed work; do not keep blindly retrying or claim that publishing succeeded.

## Handoff

Stop at the verified open PR. Retain the worktree for follow-up. Report CI status for this head separately from local checks. Pending checks do not establish merge readiness.

Monitor only on request. Use one compatible watcher. Watching alone grants no permission to rebase, push fixes, reply to comments or resolve threads.

In the conversation, give the PR link, branch and worktree path. Explain what changed and why, material assumptions or trade-offs, what you observed and what remains uncertain. Make the handoff understandable without earlier updates. Match the detail to the change and the user's familiarity with the code.
