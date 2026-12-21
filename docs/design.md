# Collection design principles

Sensible RimWorld is a Vanilla+ project. Its mods should address specific points of friction or gaps in the game's logic while preserving RimWorld's core character and progression. The aim is a more coherent and comfortable game, not a generally easier one.

## Principles

- **Prefer focused changes.** Each mod should solve a clear problem and make as few changes to the base game as practical. Avoid large overhauls, content bloat and new systems that are not needed for the problem being addressed.
- **Make plausible actions possible.** If a colony has the technology and people to perform a reasonable task, the game should offer a way to do it. Convenience should still have an appropriate cost in resources, work, time, power, skills or research.
- **Preserve meaningful choices.** A new option should not simply replace existing ones. Give it a clear role, trade-offs and situations where vanilla materials, methods or equipment remain useful.
- **Respect progression and balance.** Gate production and capabilities behind fitting research, equipment and skill requirements. Do not remove scarcity or make advanced results freely available.
- **Work with the game's systems.** Prefer existing production buildings, research, recipes, materials and categories where they fit. Keep third-party integrations optional when possible, and leave the base-game path usable without them.
- **Reduce busywork, not gameplay.** Quality-of-life changes should remove arbitrary micromanagement or frustrating limitations while retaining decisions and consequences that make the colony simulation interesting.
- **Keep mods independent.** Each package should be installable and useful on its own. Cross-mod features should use optional compatibility patches rather than mandatory coupling.
- **Keep scope reviewable.** Start with a small playable feature, test it, and record new ideas in the backlog instead of expanding the current implementation without a decision.

When evaluating a proposal, state the colony problem, the existing vanilla alternative, the cost of the new option and a situation where the original option should still win. Reject ideas that only inflate stats or erase a trade-off.

## Current collection

Aramid is the first mod. It adds an industrially produced protective fiber as an alternative to Devilstrand and makes the material available for ordinary apparel and supported Combat Extended armor recipes. The collection may grow to include other focused ideas, but those remain proposals until separately scoped and prioritized.

## Aramid design

Combat Extended armor recipes use devilstrand as a protective textile. This mod adds industrially produced aramid fiber as an alternative material and also makes it available for ordinary apparel recipes. Devilstrand remains available and has stronger protection values in several areas, so the materials retain distinct uses.

## Working decisions

| Decision | Reason | Revisit when |
| --- | --- | --- |
| One Git repository, separate packages and releases | Share tooling while letting players pick individual mods | Two mods need the same runtime behavior |
| Core-only first prototype | Establish a reproducible baseline | A feature requires expansion content |
| Existing production buildings first | Avoid adding a building for a single bill | Several recipes justify a separate production chain |
| Aramid is a separate material; leave Devilstrand intact | Aramid specializes in sharp protection, while Devilstrand retains better blunt and heat protection and remains unchanged | Playtests show the two materials lack a useful distinction |
| Make Aramid from Cloth, Chemfuel and Neutroamine | Cloth is the substrate; the chemical inputs make the industrial process legible without spending a reusable component | Playtests show the bill is too costly or unclear |
| XML first | Keep the first iteration easy to inspect and tune | A tested requirement cannot be expressed in defs or patches |
| Keep the built-in Aramid stack graphic | The user accepted the in-game swatch, intermediate roll and full-stack roll; custom count bands add code for little visible benefit | The user requests exact stack thresholds again |

## Evaluating and recording ideas

For each new mod, copy the [brief template](mod-template.md) into its own directory and add it to the root catalog. Record mod-specific decisions in that brief.
