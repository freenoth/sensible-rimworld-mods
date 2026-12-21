# Sensible RimWorld

Sensible RimWorld is a collection of standalone mods that add small, grounded improvements to RimWorld and make its systems feel a little more logical. Each mod focuses on one idea and can be used on its own.

## Design principles

The project aims to reduce avoidable frustration while keeping RimWorld's resource, time, skill and technology progression meaningful. Mods should make sensible actions possible when a colony has the means to perform them, with appropriate costs and requirements. They should fit the game's existing systems, preserve useful vanilla choices and avoid turning convenience into a free upgrade. The goal is a more coherent and comfortable game, not an easier one. See the [full design principles](docs/design.md).

Aramid is the first mod in the collection. It adds an industrially produced fiber as an alternative to devilstrand for apparel and supported Combat Extended armor recipes.

**Status** • Aramid is in preview for player testing. Production and recipe visibility have been checked in-game; full CE armor crafting and save/reload checks remain. No Workshop releases yet.

| Mod | Player choice | Stage |
| --- | --- | --- |
| [Aramid](mods/aramid/README.md) | Produce armor-grade synthetic fiber industrially as an alternative to devilstrand | Preview |

## Start here

1. Read the [design principles](docs/design.md) and [contributor instructions](AGENTS.md).
2. Pick a task from the [backlog](docs/backlog.md). Aramid is in preview testing; A03 is the current task.
3. Follow the [development guide](docs/development.md) and record [test results](docs/testing.md).
4. Use the [release checklist](docs/releasing.md) for each individual mod.

## Contributing

Read [CONTRIBUTING.md](CONTRIBUTING.md) before opening an issue or pull request. Contributions must be original or clearly authorized, and must include any required attribution. The [code/XML license](LICENSE) and [artwork license](ASSETS-LICENSE.md) are separate.

Run `python3 tools/check.py` from the repository root with Python 3.10 or newer. It needs no game installation. A successful check can include zero packages.

## Repository layout

| Path | Purpose |
| --- | --- |
| `docs/` | Shared decisions, work queue and procedures |
| `mods/<slug>/README.md` | Design, scope and unresolved questions for one mod |
| `mods/<slug>/package/` | Installable mod root, created with the first implementation |
| `mods/<slug>/art/` | Optional editable artwork and provenance records |
| `tools/` | Shared development utilities |

Only the contents of a single package belong in its game mod folder. No shared runtime is planned.

## License

Original source code and XML are available under the [MIT License](LICENSE). Original artwork is licensed separately under [CC BY 4.0](ASSETS-LICENSE.md). Third-party assets and RimWorld game content are not covered; see [asset and attribution records](ASSETS.md).
