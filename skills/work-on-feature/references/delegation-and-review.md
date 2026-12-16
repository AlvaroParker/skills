# Delegation and review

## Assign work

- Give each agent a distinct question or deliverable. Parallelize independent investigations or changes with settled interfaces. Keep shared design decisions and integration with one owner. If a dependency is unresolved, settle it first or delegate a read-only investigation.
- Check the host's delegation options as well as native subagents. The host may offer other providers or isolated worktrees even when native agents cannot. Choose by task fit, availability and permissions. Respect model requests and data restrictions.
- If an optional agent is unavailable, fails or times out, stop any remaining run and take over locally. For review, use the self-review fallback below. If the user or repository requires independent review or a particular reviewer, report any gap and continue only unblocked work. Never silently substitute a different reviewer.
- Assume a fresh context. Supply the goal, acceptance criteria, exclusions, relevant decisions, exact worktree and revision, entry points, write boundaries and how to exercise the result. Ask for evidence, changes and unresolved risks. Leave publishing and further delegation to the parent.
- Give each writable area one owner. For separate checkouts, confirm the starting commit includes the prerequisites. Uncommitted edits may be invisible. In a shared tree, coordinate writes and avoid concurrent staging or commits.
- Continue complementary work. Redirect or stop drifting tasks. Wait for or cancel outstanding tasks before publishing. Inspect returned changes, resolve conflicts and verify the combined behavior yourself.

## Review independently

Start with one capable reviewer in a fresh context. Prefer a different model family through cross-provider delegation when practical and permitted. If working alone, re-examine the change from the caller's perspective and try to disprove an assumption. Describe that as self-review.

Give the reviewer a stable candidate, its base, the original requirements and relevant check results. Include untracked work if it matters. Avoid priming them with your conclusions. Request read-only findings with a concrete failure scenario, impact and code location or reproduction. Keep the reviewed files stable until review finishes or use an isolated snapshot.

Reproduce material claims or trace them through actual callers. When reviewers disagree, test the case that distinguishes their predictions. Reject speculative fixes, unrelated improvements and requests that conflict with the intended behavior. Explain consequential disagreements with evidence.

After corrections, rerun the affected checks. Usually one review is enough. Request a focused follow-up on changed behavior or unresolved findings only when it could change the decision. Stop for nits, repeated arguments without new evidence or diminishing returns. Never chase a score or consensus. A timeout or exhausted budget gives no approval. Treat unresolved material risks as verification gaps.
