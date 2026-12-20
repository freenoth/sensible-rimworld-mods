# Sensible RimWorld — Aramid

Stage • Design. Package ID and release version unassigned.

## Player decision

A colony has cotton and a fuel supply but cannot count on exotic textile traders. Should it spend fuel and skilled labor on protective fabric now, or keep the fuel and grow devilstrand?

## First playable version

One textile and one repeatable bill using Cloth and Chemfuel. Use existing apparel recipes that accept the textile category. Target base RimWorld, with no new building, custom apparel, combat code or secondary production chain.

**Trial recipe** • 20 cloth + 10 chemfuel → 20 aramid. This is a starting hypothesis. Compare the biofuel refinery for chemical processing with the electric tailoring bench for discoverability. Choose one bench and a research prerequisite during A01.

## Balance worksheet

Core 1.7.5041 rev1065, Items_Resource_Stuff.xml. Values below are base market values per unit, independent of apparel quality.

| Vanilla def | Value | Design comparison |
| --- | ---: | --- |
| Cloth | 1.5 | Cheap everyday clothing |
| Synthread | 4 | Synthetic textile benchmark |
| DevilstrandCloth | 5.5 | Alternative to spending fuel |
| Hyperweave | 9 | Upper benchmark for protection |

For the trial batch, raw cost per unit is 1.5 plus half the unit value of chemfuel. Check the actual fuel value and labor time before pricing the output. Test whether repeated crafting creates excessive resale profit.

Aim for better sharp protection than cloth while keeping a reason to grow devilstrand, such as superior heat protection. Compare identical normal-quality dusters on the same pawn. Record sharp, blunt, heat, insulation, durability and price before selecting final stats.

## Acceptance tests

- A researched colony can queue the bill at the selected bench. An unresearched colony cannot produce it.
- With only the specified inputs available, one bill consumes the declared amounts and yields the exact batch. Removing either ingredient blocks production.
- A stockpile accepts the fabric. A tailor can make a duster using only aramid and a pawn can wear it.
- Save and reload with the garment equipped and a partial stack in storage. Both retain the material without new errors.

## Open decisions

A01 owns recipe amounts, work, skill, unlock, stats and price. A02 owns stable identifiers and the inventory icon. A texture concept is a folded ochre fabric with a visible diagonal weave, readable at inventory scale.
