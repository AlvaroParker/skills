# Delegation and review

## Assign work

- Give each agent a distinct question or deliverable. Parallelize independent investigations or changes with settled interfaces. Keep shared design decisions and integration with one owner. If a dependency is unresolved, settle it first or delegate a read-only investigation.
- Check the host's delegation options as well as native subagents. The host may offer other providers or isolated worktrees even when native agents cannot. Choose by task fit, availability and permissions. Respect model requests and data restrictions.
- Assume a fresh context. Supply the goal, acceptance criteria, exclusions, relevant decisions, exact worktree and revision, entry points, write boundaries and how to exercise the result. Ask for evidence, changes and unresolved risks. Leave publishing and further delegation to the parent.
- Give each writable area one owner. For separate checkouts, confirm the starting commit includes the prerequisites. Uncommitted edits may be invisible. In a shared tree, coordinate writes and avoid concurrent staging or commits.
- Continue complementary work. Redirect or stop drifting tasks. Wait for or cancel outstanding tasks before publishing. Inspect returned changes, resolve conflicts and verify the combined behavior yourself.

## Recover from a failed task

If an agent is unavailable, fails or times out, keep independent work running. Pause or redirect only work that depends on the missing result.

A timeout does not prove a writer has stopped. Cancel only the affected run if necessary. Confirm it has stopped before taking over or reassigning its files. Inspect its checkout for partial commits, staged and unstaged edits and untracked files. Verify and preserve useful work, finish the missing pieces and recheck dependent results.

If an optional review falls through, self-review. If the user or repository requires independent review or a particular reviewer, report the gap and keep that requirement in place.

## Review independently

Start with one capable reviewer in a fresh context. Prefer a different model family through cross-provider delegation when practical and permitted. If working alone, re-examine the change from the caller's perspective and try to disprove an assumption. Describe that as self-review.

Give the reviewer a stable candidate, its base, the original requirements and relevant check results. Include untracked work if it matters. Avoid priming them with your conclusions. Request read-only findings with a concrete failure scenario, impact and code location or reproduction. Keep the reviewed files stable until review finishes or use an isolated snapshot.

Reproduce material claims or trace them through actual callers. When reviewers disagree, test the case that distinguishes their predictions. Reject speculative fixes, unrelated improvements and requests that conflict with the intended behavior. Explain consequential disagreements with evidence.

After corrections, rerun the affected checks. Usually one review is enough. Request a focused follow-up on changed behavior or unresolved findings only when it could change the decision. Stop for nits, repeated arguments without new evidence or diminishing returns. Never chase a score or consensus. A timeout or exhausted budget gives no approval. Treat unresolved material risks as verification gaps.
