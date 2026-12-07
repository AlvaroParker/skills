# Bitbucket

Bitbucket Cloud (`bitbucket.org`) and Bitbucket Data Center (self-hosted) have different APIs and different capabilities. Neither has an official CLI, so use `curl` and `jq` with an existing token. Repository admin rights are required.

Auth:

- **Cloud:** API tokens use Basic auth (Atlassian email + token). Repository, project, and workspace access tokens use `Authorization: Bearer`. App passwords are deprecated.
- **Data Center:** HTTP access tokens use `Authorization: Bearer`.

## Bitbucket Cloud

Base URL: `https://api.bitbucket.org/2.0/repositories/{workspace}/{repo}`. Read `GET /` for `mainbranch`. Only set it when the repository has none: `PUT /` with `{"mainbranch": {"name": "main"}}`.

### Branch restrictions

Each `kind` + `pattern` pair is unique. Look up each restriction before creating it: `GET /branch-restrictions?kind=<kind>&pattern=<branch>`. Then `PUT /branch-restrictions/{id}` if it exists, or `POST /branch-restrictions` if not.

```json
{"kind": "push",  "branch_match_kind": "glob", "pattern": "<branch>", "users": [], "groups": []}
{"kind": "force", "branch_match_kind": "glob", "pattern": "<branch>"}
{"kind": "delete", "branch_match_kind": "glob", "pattern": "<branch>"}
{"kind": "allow_auto_merge_when_builds_pass", "branch_match_kind": "glob", "pattern": "<branch>"}
```

- `push` with empty `users` and `groups` blocks direct pushes for everyone. PR merges are governed by the separate `restrict_merges` kind. **Never** create `restrict_merges` with empty lists, because that blocks every PR merge. If one exists with empty lists, report it as a conflict.
- `force` and `delete` block history rewrites and deletion of the branch.
- With 0 approvals, do not create `require_approvals_to_merge`. For N ≥ 1, create it with `"value": N`. Without Premium's `enforce_merge_checks`, unmet approvals only produce a warning, so report the approval item as **partial** on non-Premium workspaces.

### Delete branch after merge

```text
PUT /branching-model/settings   {"default_branch_deletion": "true"}
```

The value is a string. Read it back with `GET /branching-model/settings`.

### Signed commits

Only if requested: `PUT /` with `{"enforced_signed_commits": true}`. It needs **Premium**, and it applies to the whole repository. Otherwise report **blocked**.

### Not available through the API

- **Squash only:** Cloud cannot disable merge strategies. It only has a *default* strategy, set in Repository settings → Merge strategies, and there is no documented API to write it. Read the current values with `GET /refs/branches/<branch>` (`merge_strategies`, `default_merge_strategy`). Report squash-only as **not supported**. Include a note that the default strategy can be set to Squash by hand in the UI, and that tools merging PRs should pass `"merge_strategy": "squash"`.
- **Squash message:** not configurable at repository level. It can only be passed as `message` on each merge. Report **not supported**.
- **Linear history:** no setting, and it cannot be implied because other strategies stay available. Report **not supported**.
- **Conversations:** Cloud does not require resolved tasks unless a "resolve all tasks" merge check is configured. If `require_tasks_to_be_completed` exists, remove it.

## Bitbucket Data Center

Base URL: `https://<host>/rest`. Project key `{K}` and repository slug `{R}` come from the remote URL (`/scm/{K}/{R}.git` or `ssh://.../{K}/{R}.git`).

### Default branch

`GET /api/latest/projects/{K}/repos/{R}/default-branch`. Only set it when there is none: `PUT` with `{"id": "refs/heads/main"}`.

### Merge strategies, message, approvals

```text
GET  /api/latest/projects/{K}/repos/{R}/settings/pull-requests
POST /api/latest/projects/{K}/repos/{R}/settings/pull-requests
```

```json
{"mergeConfig": {
   "defaultStrategy": {"id": "squash"},
   "strategies": [{"id": "squash"}],
   "commitMessageTemplate": {"title": "${title}", "body": "${description}"}
 },
 "com.atlassian.bitbucket.server.bundled-hooks.requiredApproversMergeHook": {"enabled": false}
}
```

- Only the strategies listed stay enabled. `squash` creates one new commit on the target branch, which keeps history linear.
- For N ≥ 1 approvals, enable the hook with `"requiredApprovers": N` instead.
- If a project admin has locked merge settings, the write fails. Report **blocked** and name the project-level endpoint (`/api/latest/projects/{K}/settings/pull-requests/git`).
- Read the response back. If the commit message template was not stored as sent, report the message item as **partial**.

### Auto-merge

```text
PUT /api/latest/projects/{K}/repos/{R}/settings/auto-merge   {"enabled": true}
```

Read it back with `GET` (`enabled`, `restrictionState`).

### Branch permissions

```text
GET  /branch-permissions/latest/projects/{K}/repos/{R}/restrictions?matcherType=BRANCH&matcherId=refs/heads/<branch>
POST /branch-permissions/latest/projects/{K}/repos/{R}/restrictions     (Content-Type: application/vnd.atl.bitbucket.bulk+json)
```

```json
[{"type": "pull-request-only", "matcher": {"id": "refs/heads/<branch>", "type": {"id": "BRANCH"}}},
 {"type": "fast-forward-only", "matcher": {"id": "refs/heads/<branch>", "type": {"id": "BRANCH"}}},
 {"type": "no-deletes",        "matcher": {"id": "refs/heads/<branch>", "type": {"id": "BRANCH"}}}]
```

- Create only the types that are missing. There is no update: to change an existing restriction, `DELETE .../restrictions/{id}` and create it again.
- Use `pull-request-only`, never `read-only`, so PR merges keep working.
- `fast-forward-only` blocks force pushes (history rewrites).

### Not available through the API

- **Delete branch after merge:** set by hand in Repository settings → Branches → "Branch deletion on merge". Report **not supported** via API, with that location.

### Signed commits

Only if requested: find the "Verify Commit Signature" hook key with `GET /api/latest/projects/{K}/repos/{R}/settings/hooks`, then `PUT .../settings/hooks/{hookKey}/enabled`. Merge commits created by Bitbucket need system signing configured to count as verified, so mention that in the report.

## Item mapping

| Policy item | Cloud | Data Center |
|---|---|---|
| Squash only | Not supported (UI default only) | `mergeConfig.strategies` |
| Title + description message | Not supported | `commitMessageTemplate` |
| Delete branch after merge | `default_branch_deletion` | UI only |
| Auto-merge | `allow_auto_merge_when_builds_pass` | `settings/auto-merge` |
| PR only | `push` restriction, empty lists | `pull-request-only` |
| No force push / deletion | `force` / `delete` | `fast-forward-only` / `no-deletes` |
| Linear history | Not supported | Implied by squash only |
| Signed commits | `enforced_signed_commits` (Premium) | Verify Commit Signature hook |
