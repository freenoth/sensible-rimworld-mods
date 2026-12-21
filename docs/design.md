# Collection design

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

## Evaluating ideas

Describe the colony problem, the current vanilla alternative, the cost of the proposed solution and one situation where vanilla should still win. Reject ideas that only inflate stats. Keep speculative additions in the backlog until they have an independent use case.

For each new mod, copy the [brief template](mod-template.md) into its own directory and add it to the root catalog. Record mod-specific decisions in that brief.
