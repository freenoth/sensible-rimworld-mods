# Collection design

Start with a question a player might ask during a colony run. For Aramid, the question is whether industrial chemistry can provide a practical armor-grade alternative to a textile whose supply depends on growing a rare fungus. Dyneema should remain the stronger option so both production routes have a purpose.

## Working decisions

| Decision | Reason | Revisit when |
| --- | --- | --- |
| One Git repository, separate packages and releases | Share tooling while letting players pick individual mods | Two mods need the same runtime behavior |
| Core-only first prototype | Establish a reproducible baseline | A feature requires expansion content |
| Existing production buildings first | Avoid adding a building for a single bill | Several recipes justify a separate production chain |
| XML first | Keep the first iteration easy to inspect and tune | A tested requirement cannot be expressed in defs or patches |

## Evaluating ideas

Describe the colony problem, the current vanilla alternative, the cost of the proposed solution and one situation where vanilla should still win. Reject ideas that only inflate stats. Keep speculative additions in the backlog until they have an independent use case.

For each new mod, copy the [brief template](mod-template.md) into its own directory and add it to the root catalog. Record mod-specific decisions in that brief.
