# Contributor instructions

## Before editing

- Read README.md, docs/backlog.md and the target mod brief. Inspect the working tree and preserve unrelated edits.
- Choose one ticket or record a new one. Move active work to In progress. Treat proposals as open until a decision is recorded.
- Use English for tracked content, comments, commits and player-facing copy. Follow the user's language in chat.

## Implementation

- Keep each mod independently installable. Prefer XML. Document the concrete limitation before introducing C#, Harmony, a DLC requirement or another mod dependency.
- Verify vanilla identifiers against the target game's Core data. Never commit game files, saves, logs or third-party assets without redistribution rights.
- Use a unique prefix for new defs. Preserve released def names, package IDs and Workshop IDs. Document save impact before changing persisted data.
- Keep planning files, source art and tools outside package/. Avoid unrelated refactors.

## Finishing a task

- Run python3 tools/check.py and git diff --check. Review untracked files as well.
- For gameplay changes follow docs/testing.md. Record the build, mod list, observed result and any untested cases. Keep tasks awaiting playtests in Verify.
- Update the backlog and affected brief in the same change. Record durable shared decisions in docs/design.md with the reason.
- Summarize what changed, what was verified and what remains. Never publish, push or modify a live install without explicit authorization.
