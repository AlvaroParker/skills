# Azure Repos

Applies to Azure DevOps Services (`dev.azure.com`, `*.visualstudio.com`) and Azure DevOps Server. Most of the policy lives in **branch policies** on the default branch. Some items exist only per PR, not per repository; report those as **not supported** at repository level.

## Addressing and auth

Remote URL forms:

- `https://dev.azure.com/{org}/{project}/_git/{repo}` (may include `{org}@` before the host)
- `https://{org}.visualstudio.com/[DefaultCollection/]{project}/_git/{repo}`
- `git@ssh.dev.azure.com:v3/{org}/{project}/{repo}`
- `{org}@vs-ssh.visualstudio.com:v3/{org}/{project}/{repo}`

Project and repository names may be URL-encoded (`%20`). Decode them for the CLI.

Auth, in order: an existing `az login` session, `az devops login`, or `AZURE_DEVOPS_EXT_PAT`. The CLI needs the `azure-devops` extension (`az extension show --name azure-devops`). For raw REST, send a PAT as HTTP Basic auth with an empty username. Changing policies needs **Edit policies** permission or Project Administrators membership.

```bash
ORG=https://dev.azure.com/<org>; PROJ=<project>; REPO=<repo>
RID=$(az repos show --org "$ORG" -p "$PROJ" -r "$REPO" --query id -o tsv)
DEF=$(az repos show --org "$ORG" -p "$PROJ" -r "$REPO" --query defaultBranch -o tsv)  # refs/heads/...
```

## Default branch

Keep the existing default branch. Only when the repository has none, set `main`:

```bash
az repos update --org "$ORG" -p "$PROJ" -r "$REPO" --default-branch main
```

## Squash only, PR-only, no deletion, linear history

One **blocking merge-strategy policy** on the default branch covers several items:

- It allows only squash merges, which gives linear history.
- Any required (blocking) policy makes PRs mandatory for that branch and blocks deleting it.

Policy type id: `fa4e907d-c16b-4a4c-9dfa-4916e5d171ab` ("Require a merge strategy").

Look for an existing one first:

```bash
az repos policy list --org "$ORG" -p "$PROJ" --repository-id "$RID" --branch "$DEF" \
  --query "[?type.id=='fa4e907d-c16b-4a4c-9dfa-4916e5d171ab']"
```

Create it if none exists, or update the existing one by id:

```bash
az repos policy merge-strategy create --org "$ORG" -p "$PROJ" \
  --repository-id "$RID" --branch "$DEF" --blocking true --enabled true \
  --allow-squash true --allow-no-fast-forward false --allow-rebase false --allow-rebase-merge false

az repos policy merge-strategy update --org "$ORG" -p "$PROJ" --id <policyId> \
  --blocking true --enabled true \
  --allow-squash true --allow-no-fast-forward false --allow-rebase false --allow-rebase-merge false
```

Do not use the deprecated `--use-squash-merge`. Read back with `az repos policy show --id <policyId>` and check `isEnabled`, `isBlocking`, and `settings` (`allowSquash` true and the other `allow*` values false).

## Required approvals

With the default of 0, do not create a minimum-reviewers policy. The merge-strategy policy already makes PRs mandatory. If a minimum-reviewers policy already exists, leave it alone and report its count.

If the user asked for approvals (N ≥ 1):

```bash
az repos policy approver-count create --org "$ORG" -p "$PROJ" \
  --repository-id "$RID" --branch "$DEF" --blocking true --enabled true \
  --minimum-approver-count N --creator-vote-counts false \
  --allow-downvotes false --reset-on-source-push false
```

Update the existing policy by id instead when one exists.

## Review conversations not required

If a blocking **comment requirements** policy (type `c6a1889d-b943-4856-b76f-9e46bb6b0df2`) exists on the default branch, disable it (`--enabled false`, or `az repos policy delete` if this skill created it).

## Force pushes

Required policies already reject direct pushes, force pushes included, for anyone without **Bypass policies when pushing**. Also deny the **Force push** permission on the default branch for the project's Contributors and Project Administrators groups:

```bash
NS=2e9eb7ed-3c0a-47d4-87c1-0ffdd275fd87   # Git Repositories security namespace
az devops security permission namespace show --id $NS --org "$ORG"   # read the ForcePush bit value
PROJID=$(az devops project show -p "$PROJ" --org "$ORG" --query id -o tsv)
# Branch token: each ref segment after refs/heads/ is hex of its UTF-16LE bytes, e.g. main -> 6d00610069006e00
TOKEN="repoV2/$PROJID/$RID/refs/heads/<hex-encoded-branch>"
az devops security group list -p "$PROJ" --org "$ORG" --query "graphGroups[].{n:displayName,d:descriptor}"
az devops security permission update --id $NS --org "$ORG" --subject <groupDescriptor> \
  --token "$TOKEN" --deny-bit <ForcePushBit>
az devops security permission show --id $NS --org "$ORG" --subject <groupDescriptor> --token "$TOKEN"
```

Read the bit value from `namespace show` rather than hard-coding it. If the permission update fails, report force push as **implied** by the required policy, and list any groups that hold "Bypass policies when pushing".

## Items that exist only per PR

Report these as **not supported** at repository level, and note that the tool that creates PRs must set them on each PR:

- **Squash message = title + description:** there is no repository template. The only related setting is "Include PR ID in the completion commit message title" (Project Settings > Repositories > Settings). Per PR: `az repos pr update --id N --merge-commit-message "<title>\n\n<description>"`.
- **Delete source branch after merge:** per PR, with `--delete-source-branch true` or `completionOptions.deleteSourceBranch`.
- **Auto-merge (auto-complete):** no repository toggle. It is available once a branch policy exists. Per PR: `--auto-complete true`. Report auto-merge as **implied** once the merge-strategy policy exists.

## Signed commits

Azure Repos has no commit-signature policy. If the user asked for signed commits, report **not supported**.
