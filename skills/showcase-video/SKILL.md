---
name: showcase-video
description: Records and edits real product walkthroughs. Use for feature showcase videos, PR screencasts, narrated demos or video tutorials across one or more roles. Skip written guides and unrelated video edits.
---

# Showcase video

Identify the audience, takeaway, language and time budget from the brief and project. Check local instructions and tests for startup, fixture and login helpers. Reuse the product’s terminology and visual style.

Sketch each scene’s role, action, visible result and rough duration. For a PR (merge request on GitLab), isolate the change. For stakeholders, show why the outcome matters. For a tutorial, preserve the steps viewers need to repeat.

## Capture the evidence

Use a disposable local instance with synthetic data and external effects disabled. Never control the active desktop. Sign in off camera in a fresh headless or isolated session per role. Keep secrets, login links, private data and machine paths out of recordings, logs, project files and deliverables. If safe capture is blocked, report the gap without simulating success.

Record the real UI. Across roles, follow one recognizable record from the initiating action to its consequence in the other session. Make the switch clear and show any required refresh or approval.

Frame the relevant controls at playback size. Trim setup and dead time. Use a crop or pointer cue where attention might drift. Hold the result long enough to read.

## Edit and deliver

Keep clips, lines and voice takes separate by scene in a private folder outside version control. For [narration](references/narration.md), honor the user’s voice and provider preferences. Otherwise, check existing project tools and available voices for an authorized option in the requested language. Require approval before sending text externally or spending credits.

Explain the outcome as it appears. Time cuts to the actual takes. Disclose synthetic voices to viewers. Silent cuts should make sense with captions alone.

Use an editor or [assemble.py](scripts/assemble.py) (`--help`) for straight cuts with one caption and voice take per clip. Replace only changed inputs and recheck adjoining cuts.

Decode the final MP4 and review it at normal speed. Check duration, legibility, role continuity, caption placement, audio sync and the last syllable. Inspect frames, metadata and sources for leaks. Fix failures before sharing.

Return the local video with useful extras such as captions, a thumbnail and sanitized sources with rebuild instructions. State any substitutions or checks you couldn't perform. Keep publication separate.
