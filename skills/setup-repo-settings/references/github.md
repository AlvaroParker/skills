# GitHub

Applies to github.com and GitHub Enterprise. Use `gh api` (check `gh auth status --hostname <host>`), or the REST API with an existing token. The token needs admin access to the repository.

## Plan limits

On **GitHub Free**, rulesets, classic branch protection, and auto-merge are available only in **public** repositories. Private repositories need GitHub Pro, Team, or Enterprise. The API may accept a ruleset on a private Free repository without enforcing it. Always verify through the effective-rules endpoint below. If the rules do not appear there, report the protection items and auto-merge as **blocked** by the plan, with the unblock options (upgrade the plan or make the repository public).

## Repository merge settings

```bash
gh api repos/{owner}/{repo} --jq '{default_branch, private, allow_squash_merge, allow_merge_commit,
  allow_rebase_merge, squash_merge_commit_title, squash_merge_commit_message,
  delete_branch_on_merge, allow_auto_merge}'

gh api -X PATCH repos/{owner}/{repo} --input - <<'EOF'
{"allow_squash_merge": true, "allow_merge_commit": false, "allow_rebase_merge": false,
 "squash_merge_commit_title": "PR_TITLE", "squash_merge_commit_message": "PR_BODY",
 "delete_branch_on_merge": true, "allow_auto_merge": true}
EOF
```

- `squash_merge_commit_title` must be sent together with `squash_merge_commit_message`.
- GitHub appends ` (#N)` to the PR title in the commit subject. That is expected.
- Do not use the retired `use_squash_pr_title_as_default`.
- Only send `default_branch` when the repository has none. An empty repository has no branch to protect yet: report that and stop before the protection step.

## Default branch protection (ruleset)

Use a repository ruleset named `setup-repo-settings` that targets `~DEFAULT_BRANCH`, so it follows the default branch if it is ever renamed.

```bash
gh api repos/{owner}/{repo}/rulesets --jq '.[] | {id, name, enforcement}'
```

Create it with `POST repos/{owner}/{repo}/rulesets`. If a ruleset with that name exists, update it with `PUT repos/{owner}/{repo}/rulesets/{id}` instead:

```json
{
  "name": "setup-repo-settings",
  "target": "branch",
  "enforcement": "active",
  "conditions": {"ref_name": {"include": ["~DEFAULT_BRANCH"], "exclude": []}},
  "rules": [
    {"type": "deletion"},
    {"type": "non_fast_forward"},
    {"type": "required_linear_history"},
    {"type": "pull_request", "parameters": {
      "required_approving_review_count": 0,
      "required_review_thread_resolution": false,
      "dismiss_stale_reviews_on_push": false,
      "require_code_owner_review": false,
      "require_last_push_approval": false,
      "allowed_merge_methods": ["squash"]
    }}
  ]
}
```

- Set `required_approving_review_count` to the selected number of approvals.
- Add `{"type": "required_signatures"}` only when signed commits were requested.
- Leave `bypass_actors` empty, so the rules apply to admins too.
- Other rulesets or classic branch protection on the same branch stack with this one. Leave them in place, but report any rule that conflicts with the policy, such as a required review-thread resolution or a non-zero approval count.

## Verify

```bash
gh api repos/{owner}/{repo} --jq '{allow_squash_merge, allow_merge_commit, allow_rebase_merge,
  squash_merge_commit_title, squash_merge_commit_message, delete_branch_on_merge, allow_auto_merge}'
gh api repos/{owner}/{repo}/rules/branches/{default_branch} --jq '[.[].type]'
```

The second call returns only rules that are **active and enforced** on the branch. Expect `deletion`, `non_fast_forward`, `required_linear_history`, `pull_request`, and, if requested, `required_signatures`. If `allow_auto_merge` reads back `false` after the update, report auto-merge as blocked by the plan.

## Item mapping

| Policy item | GitHub setting |
|---|---|
| Squash only | `allow_*` fields, plus `allowed_merge_methods: ["squash"]` in the ruleset |
| Title + description message | `PR_TITLE` / `PR_BODY` |
| Delete branch after merge | `delete_branch_on_merge` |
| Auto-merge | `allow_auto_merge` |
| Conversations not required | `required_review_thread_resolution: false` |
| PR only, approvals | `pull_request` rule |
| No force push / deletion | `non_fast_forward` / `deletion` rules |
| Linear history | `required_linear_history` rule |
| Signed commits | `required_signatures` rule |
