# GitLab

Applies to gitlab.com and self-managed GitLab. "PR" means merge request (MR). Use `glab api` (check `glab auth status --hostname <host>`) or the REST API with a token (`PRIVATE-TOKEN` header) that has the Maintainer or Owner role. The project id can be the URL-encoded path, for example `group%2Fsubgroup%2Fproject`.

## Project merge settings

```bash
glab api projects/:id | jq '{default_branch, merge_method, squash_option, squash_commit_template,
  remove_source_branch_after_merge, only_allow_merge_if_all_discussions_are_resolved}'

glab api -X PUT projects/:id \
  -f merge_method=ff \
  -f squash_option=always \
  -f squash_commit_template=$'%{title}\n\n%{description}' \
  -f remove_source_branch_after_merge=true \
  -f only_allow_merge_if_all_discussions_are_resolved=false
```

- `squash_option=always` forces every MR to squash. Together with `merge_method=ff`, that makes squash the only way to merge and keeps history linear.
- With `ff`, an MR must be up to date with the target branch before it can merge, and GitLab offers a rebase button when it is behind. Leave the optional `automatic_rebase_enabled` setting unchanged. It removes GPG signatures, which conflicts with signed commits.
- Commit templates exist on all tiers and are limited to 500 characters.
- `remove_source_branch_after_merge` sets the default of the "Delete source branch" option on new MRs.
- **Auto-merge** ("Set to auto-merge") is available on all tiers with no project setting. Report it as **already set**.
- Only send `default_branch` when the project has none.

## Default branch protection

GitLab protects the default branch by default, often with Developers or Maintainers allowed to push. The policy needs pushes allowed for no one, merges allowed for Maintainers, and force push off.

```bash
glab api projects/:id/protected_branches/<branch>   # 404 when not protected
```

- **Not protected:** create the protection.
  ```bash
  glab api -X POST projects/:id/protected_branches \
    -f name=<branch> -F push_access_level=0 -F merge_access_level=40 -F allow_force_push=false
  ```
- **Protected but push access is not "No access" (0):** on Free, access levels can only be changed by removing the protection and creating it again. Do the delete and the POST back to back, and reuse the existing merge access level. If the POST then fails, retry it right away, and report it if it still fails, since the branch would be unprotected.
  ```bash
  glab api -X DELETE projects/:id/protected_branches/<branch>
  ```
- **Only force push is wrong:** `PATCH projects/:id/protected_branches/<branch>` with `allow_force_push=false`.

Deletion: the default branch cannot be deleted, and protected branches cannot be deleted with `git push`. Report deletion as **implied**.

## Required approvals

GitLab Free has no required approvals, so 0 is already the case. If the user asked for N ≥ 1, that needs Premium or Ultimate (`POST projects/:id/approval_rules` with `approvals_required: N`). On Free, report it as **blocked** by the plan.

## Signed commits

Only if requested. Push rules need Premium or Ultimate:

```bash
glab api -X PUT projects/:id/push_rule -F reject_unsigned_commits=true   # POST if no push rule exists yet
```

On Free, report it as **blocked** by the plan.

## Verify

Read the project settings and `protected_branches/<branch>` again. Check:

- `push_access_levels[].access_level` is all `0`
- `allow_force_push` is `false`
- each project field matches the values above

## Item mapping

| Policy item | GitLab setting |
|---|---|
| Squash only | `squash_option=always` + `merge_method=ff` |
| Title + description message | `squash_commit_template` |
| Delete branch after merge | `remove_source_branch_after_merge` |
| Auto-merge | Built in |
| Conversations not required | `only_allow_merge_if_all_discussions_are_resolved=false` |
| PR only | Protected branch `push_access_level=0` |
| No force push / deletion | `allow_force_push=false` / default branch not deletable |
| Linear history | `merge_method=ff` |
| Signed commits | Push rule `reject_unsigned_commits` (Premium) |
