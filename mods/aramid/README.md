# Sensible RimWorld — Aramid

Stage • Design. Package ID and release version unassigned.

## Player decision

A colony wants to manufacture modern composite armor, but its protective textile supply depends on growing a rare fungus for a long time. Aramid is an industrially produced alternative to Dyneema: a colony can turn chemical feedstocks into armor-grade fabric instead of waiting for a crop. Dyneema should remain somewhat better, so growing it is still worthwhile when the colony can afford the time and space.

## First playable version

Add one textile and a repeatable industrial bill to a self-contained base-game package. The first recipe may use Chemfuel as an in-game chemical feedstock; A01 must settle the exact inputs, work and research gate. The material should be usable in ordinary stuffable apparel.

Combat Extended is the first compatibility target. When CE is installed, Aramid should be a valid alternative material for the intended composite armor recipes that currently rely on Dyneema. Keep CE optional: put its material stats and recipe compatibility in conditional XML patches, with no hard dependency or copied CE assets. Verify exact recipe and material definitions against the tested CE version before implementation. Do not claim compatibility for other armor mods until they are checked separately.

**Recipe hypothesis** • Industrial chemical feedstocks → Aramid. The earlier cloth-and-Chemfuel batch is not a design requirement. During A01, inspect Core and CE production routes, choose a suitable existing bench and research prerequisite, and record a recipe that makes industrial production practical without making the crop obsolete.

## Balance worksheet

Starting Core comparison: RimWorld 1.7.5041 rev1065, `Items_Resource_Stuff.xml`. Values below are base market values per unit, independent of apparel quality. Confirm the build and values again before implementation.

| Vanilla def | Value | Design comparison |
| --- | ---: | --- |
| Cloth | 1.5 | Cheap everyday clothing |
| Synthread | 4 | Synthetic textile benchmark |
| DevilstrandCloth | 5.5 | Alternative to spending fuel |
| Hyperweave | 9 | Upper benchmark for protection |

Dyneema is the direct gameplay benchmark; record its current definition and acquisition route in the target mod setup during A01. Price Aramid from its actual feedstock costs and labor. Test whether repeated crafting creates excessive resale profit.

Target armor-grade protection close to, but below, Dyneema. Compare both materials in the same CE composite armor recipes and compare identical normal-quality garments on the same pawn. Record sharp, blunt and heat protection, insulation, durability, mass, market value, recipe inputs and labor. Keep a clear reason to grow Dyneema, such as stronger protection or a more efficient recipe.

## Acceptance tests

- A researched colony can queue the industrial bill at the selected bench. An unresearched colony cannot produce it.
- One bill consumes the declared inputs and yields the exact batch. Removing a required input blocks production.
- A stockpile accepts Aramid and a tailor can use it in ordinary apparel.
- With the target CE version active, Aramid is accepted by each selected composite armor recipe and produces armor with the intended CE material behavior. With CE absent, the core package loads without errors.
- Save and reload with the garment equipped and a partial stack in storage. Both retain the material without new errors.

## Open decisions

A01 owns industrial inputs, recipe amounts, work, skill, unlock, comparison data, stats and price. A02 owns stable identifiers, the core material, original inventory icon and optional CE XML integration. A texture concept is a folded ochre fabric with a visible diagonal weave, readable at inventory scale.
