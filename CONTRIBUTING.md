# Contributing

Thanks for helping improve Sensible RimWorld. The project is in active design; check the [backlog](docs/backlog.md) and the relevant mod brief before starting work.

## Before opening a pull request

- For a substantial change, open an issue first so the scope and design can be agreed.
- Work from `main` in a focused branch and include the backlog ticket ID in the commit subject.
- Keep each mod independently installable. Put game-loadable files only in that mod's `package/` directory.
- Write tracked content, comments, commit messages and player-facing copy in English.
- Update the backlog and affected mod brief with the change. Record shared design decisions in `docs/design.md`.
- Run `python3 tools/check.py` and `git diff --check`. For gameplay changes, follow `docs/testing.md` and report the game build, mod list, observed results and skipped cases.

## Originality, assets and attribution

Submit only work you created or have permission to contribute and redistribute. Do not include RimWorld game files, extracted game assets, saves, logs, or third-party material without permission and a license that allows the intended use.

For each nontrivial asset, record its creator, source, license and any required credit in [ASSETS.md](ASSETS.md). Preserve notices supplied with reused material. Do not submit another contributor's work on their behalf unless you have their authorization.

By submitting a contribution, you confirm that you have the right to submit it and agree that your contribution is made available under the applicable project license: MIT for source code and XML, and CC BY 4.0 for original artwork, unless the contribution clearly states another compatible license that the maintainers accept. You keep your copyright. No separate CLA is required.

## Pull request checklist

- [ ] The change has a clear purpose and links to an issue or backlog item when relevant.
- [ ] Documentation and the mod brief are updated where needed.
- [ ] Offline checks and `git diff --check` pass.
- [ ] Asset sources, licenses and credits are recorded.
- [ ] Testing limitations and untested cases are stated.

## Scope and review

Maintainers may ask for a smaller change, more evidence, or revisions to protect compatibility and keep each package self-contained. A pull request is not an approval to publish or upload a mod to Steam Workshop.
