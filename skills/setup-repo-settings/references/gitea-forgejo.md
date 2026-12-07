# Gitea and Forgejo

Applies to Gitea and Forgejo instances, Codeberg included. The two products share most of the API under `/api/v1` and differ in a few branch-protection fields. Use `tea` or `fj` when one is logged in to the host. Otherwise use the REST API with a token (`Authorization: token <token>`) that has repository admin rights.

## Identify product and version

```bash
curl -s https://<host>/api/forgejo/v1/version   # 200 on Forgejo, 404 on Gitea
curl -s https://<host>/api/v1/version           # both; Forgejo versions contain "+gitea-"
```

The product and version decide which fields exist. Gitea 1.22 added `allow_fast_forward_only_merge`. Gitea 1.23 added `enable_force_push` and `block_admin_merge_override`.

## Repository merge settings

```bash
GET   /api/v1/repos/{owner}/{repo}
PATCH /api/v1/repos/{owner}/{repo}
```

```json
{"allow_merge_commits": false, "allow_rebase": false, "allow_rebase_explicit": false,
 "allow_squash_merge": true, "allow_fast_forward_only_merge": false,
 "allow_manual_merge": false, "autodetect_manual_merge": false,
 "default_merge_style": "squash", "default_delete_branch_after_merge": true}
```

- Leave out `allow_fast_forward_only_merge` on versions that lack it.
- If the GET response includes `squash_merge_commit_message` (newer Gitea), also send `"squash_merge_commit_message": "PR_BODY"`.
- Only send `default_branch` when the repository has none.
- **Auto-merge** ("merge when checks succeed") is chosen per PR and has no repository setting. Report it as **already set**.

## Squash message template

Gitea and Forgejo build the squash commit message from a template file on the default branch. The first line becomes the commit title and the rest becomes the body.

- Forgejo: `.forgejo/default_merge_message/SQUASH_TEMPLATE.md`
- Gitea: `.gitea/default_merge_message/SQUASH_TEMPLATE.md`

The file should contain:

```text
${PullRequestTitle} (${PullRequestReference})

${PullRequestDescription}
```

1. Check whether the file exists: `GET /api/v1/repos/{owner}/{repo}/contents/<path>?ref=<default_branch>`.
2. If it is missing or different, commit it through the contents API before enabling branch protection: `POST` to create, `PUT` with the current `sha` to update. Send base64 `content`, `branch: <default_branch>`, and the message `chore(repo): add squash merge message template`.
3. If protection already blocks the push, send `new_branch: chore/squash-merge-template` instead, then open a PR with `POST /api/v1/repos/{owner}/{repo}/pulls` and report it.

## Default branch protection

```bash
GET    /api/v1/repos/{owner}/{repo}/branch_protections
POST   /api/v1/repos/{owner}/{repo}/branch_protections
PATCH  /api/v1/repos/{owner}/{repo}/branch_protections/{rule_name}
```

If a rule whose `rule_name` matches the default branch exists, PATCH it. Otherwise POST:

```json
{"rule_name": "<default_branch>", "enable_push": false, "required_approvals": 0,
 "block_on_outdated_branch": false, "require_signed_commits": false}
```

- Use `rule_name`, not the deprecated `branch_name`.
- Set `required_approvals` to the selected number and `require_signed_commits` to `true` only when requested.
- **Gitea 1.23 and later:** also send `"enable_force_push": false` and `"block_admin_merge_override": true`.
- **Forgejo:** has no force-push fields. Its pre-receive hook always rejects force pushes to protected branches, so report force push as **implied**. Send `"apply_to_admins": true` so admins cannot push directly either.
- **Gitea before 1.23:** protected branches reject force pushes. Report force push as **implied**.
- **Deletion:** both products refuse to delete a protected branch or the default branch. Report it as **implied**.
- **Linear history:** no setting exists. Report it as **implied** by squash-only merging plus blocked pushes.
- **Conversations:** neither product requires resolved conversations unless an approval workflow is configured, so there is nothing to change.

## Verify

Read the repository settings, the branch protection rule, and the template file again, and compare each field to the values sent.

## Item mapping

| Policy item | Gitea / Forgejo setting |
|---|---|
| Squash only | `allow_*` fields + `default_merge_style: squash` |
| Title + description message | `SQUASH_TEMPLATE.md` (plus `squash_merge_commit_message` where it exists) |
| Delete branch after merge | `default_delete_branch_after_merge` |
| Auto-merge | Built in, chosen per PR |
| PR only | `enable_push: false` |
| No force push / deletion | `enable_force_push: false` on Gitea 1.23+, otherwise implied / implied |
| Linear history | Implied |
| Signed commits | `require_signed_commits` |
