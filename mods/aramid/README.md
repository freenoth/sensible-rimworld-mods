# Sensible RimWorld — Aramid

Stage • Preview for player testing. Package ID: `SensibleRimWorld.Aramid`. Target: RimWorld 1.7. Production and recipe visibility have been checked in-game; full CE armor crafting and save/reload are not yet verified.

## Player decision

Design goal: add an industrially produced protective textile alongside Devilstrand. Aramid uses ordinary cloth and chemical feedstocks, while Devilstrand remains available and retains stronger protection in several stats. This gives colonies two distinct ways to obtain material for apparel and armor.

## First playable version

Add one textile and a repeatable industrial bill to a self-contained base-game package. Aramid uses the vanilla `Fabric` stuff category, so ordinary stuffable apparel recipes can use it alongside other fabrics. Research requires both `FlakArmor` and `DrugProduction`, so the armor technology and chemical lab are available before manufacture.

Combat Extended is the first compatibility target. Its fixed-material recipes need parallel recipes because their existing bills specify Devilstrand directly. When CE is installed, conditional patches add Aramid to CE's `SoftArmor` category, apply CE material stats, and add alternate recipes for the composite vest and helmet, recon armor and helmet, powered marine armor and helmet, and Royalty cataphract and prestige armor sets. The six prestige alternatives preserve the Royalty gold and plasteel costs and use Aramid in place of the protective textile. Existing Devilstrand recipes remain available. CE is optional; the package has no hard dependency and includes no CE assets. These targets were checked against the local Combat Extended 1.7.4 install; runtime verification is still pending.

**Preview recipe** • 20 Cloth + 40 Chemfuel + 2 Neutroamine → 20 Aramid at the DrugLab. Requires Crafting 6 and uses General Labor Speed; 6,000 work ticks. `SR_AramidProduction` costs 1,600 research and requires both `FlakArmor` and `DrugProduction`, which unlocks the lab. Cloth is the textile substrate; chemfuel and neutroamine support industrial chemical treatment. The batch's input market value is 134 silver (20 × 1.5 + 40 × 2.3 + 2 × 6), or 6.7 per Aramid; output market value is set to 6.7 per unit to avoid an obvious crafting resale surplus. The user has tested production and considers its cost and work time appropriate for a late industrial material.

## Balance worksheet

Core comparison: RimWorld 1.7.5041 rev1065, `Items_Resource_Stuff.xml`. Values below are base market values and armor stats per unit, independent of apparel quality.

| Material | Market value | Sharp | Blunt | Heat | Cold insulation | Heat insulation |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Synthread (blue synthetic cloth) | 4 | 0.94 | 0.26 | 0.90 | 22 | 22 |
| Aramid (preview) | 6.7 | 1.50 | 0.32 | 1.20 | 20 | 18 |
| DevilstrandCloth | 5.5 | 1.40 | 0.36 | 3.00 | 20 | 24 |
| Hyperweave | 9 | 2.00 | 0.54 | 2.88 | 26 | 26 |

Aramid is tuned for sharp protection: it edges devilstrand on Sharp while staying below thrumbofur, and keeps lower Blunt and Heat protection than devilstrand. It beats synthread on all three armor factors but has weaker heat insulation. Hyperweave remains the far-future textile. Aramid costs more than devilstrand and requires industrial feedstocks, so it is a focused alternative rather than a universal upgrade. The input-cost estimate excludes work time and quality effects.

In CE 1.7.4, the local Devilstrand CE material values are Sharp 0.50, Blunt 0.10, Heat 0.05 and Electric 0.05. Aramid is set to 0.55, 0.08, 0.04 and 0.04 respectively; CE categorizes both as `SoftArmor`. Its Sharp value remains below CE thrumbofur (0.75). Compare armor results in the same CE recipe and compare identical normal-quality garments on the same pawn. Record protection, insulation, durability, mass, market value, recipe inputs and labor.

## Acceptance tests

- A researched colony can queue the industrial bill at the selected bench. An unresearched colony cannot produce it.
- One bill consumes the declared inputs and yields the exact batch. Removing a required input blocks production.
- A stockpile accepts Aramid and a tailor can use it in ordinary apparel.
- With CE 1.7.4 active, each alternate recipe appears and creates the intended item. Test composite vest/helmet, recon armor/helmet, marine armor/helmet, and (with Royalty) cataphract and prestige recon, marine and cataphract armor/helmet. With CE absent, the core package loads and the textile is usable in vanilla apparel.
- Save and reload with the garment equipped and a partial stack in storage. Both retain the material without new errors.

## Open decisions

The Aramid item uses three original gold pixel-art stack textures: a diagonal-twill swatch (`_a`), a compact roll (`_b`) and a thicker roll (`_c`). Both rolls share the same diagonal, length and three-quarter viewing angle; `_c` has a visibly larger diameter. The swatch (`_a`) is unchanged. A dedicated menu icon reuses the swatch. `Graphic_StackCount` variants live in `Textures/Things/Item/Resource/SR_AramidCloth/`; the menu icon stays beside that folder. UI and world scaling remain at the default 1.0. RimWorld displays `_a` for a single item, `_b` for intermediate stacks and `_c` for a full stack. The user reviewed the in-game ground sprites and accepted this distribution; exact count bands are deferred unless requested again. The user has tested production and accepts the long bill as an intentional progression cost. Full CE armor crafting/output and save/reload remain to be verified. Third-party CE armor addons are outside this first compatibility pass.

## Test record

### Prototype static review — 2026-12-20

- Review baseline: `9dc7431`; implementation was uncommitted at the time of this review and was later added in `e8d4c26`.
- Game: RimWorld 1.7.5041 rev1065. Combat Extended local package version 16.7.4.0.
- Checks: `python3 tools/check.py` passed; XML syntax and relative Markdown links passed.
- Not run: game load, bill visibility, CE runtime patching, crafting, equipped apparel, save/reload and visual icon review. A03 is in progress; these cases remain outstanding.

### User in-game check — 2026-12-20

- Research project and the initial CE alternate armor recipes appeared in the game UI.
- The Aramid production bill was initially missing its 20 Cloth substrate. It now includes Cloth and has moved to the DrugLab; the revised bench and research gate need in-game verification.
- CE alternate recipes were visible for composite armor and recon armor/headgear. Russian translations were added for the material, research and prestige armor recipe strings after the user noted inconsistent wording.
- The in-game Aramid icon rendered green despite its warm tint. It now uses original gold stack textures; these replacements have not yet been checked in-game.
- The screenshots showed the research node using RimWorld's generic icon and CE recipe labels/descriptions falling back to English. Added a dedicated Aramid menu icon, assigned it to the item and research project, and translated the CE recipe labels, descriptions and job strings. The user later confirmed that the research and recipe text appears in-game.
- The user confirmed the corrected ResearchProjectDef loads and the textile icon appears on the research unlock and item dialog. Russian material/research wording was refined to say the fiber is made by treating ordinary cloth with industrial chemical reagents. Production and armor crafting still need runtime checks.
- Ground stacks displayed red missing-texture markers. The `Graphic_StackCount` variants had been placed beside, rather than inside, their texture-named subfolder. Moved `_a/_b/_c` into `Textures/Things/Item/Resource/SR_AramidCloth/`; verify with a clean reinstall and in-game spawn test.
- The user reported that Aramid appeared oversized in research/crafting UI while its ground stack variants changed only at one item and full stack. Returned `uiIconScale` and world `drawSize` to 1.0. The three stack variants are `_a` swatch, `_b` compact diagonal roll and `_c` thicker diagonal roll. The user confirmed that the ground sprites look good and accepted the built-in stack-count behavior: `_a` at 1, `_b` on intermediate stacks and `_c` at a full stack. Exact count bands remain deferred; the current XML graphic has no threshold setting.
- At the time of this check, the corrected production bill, save/reload behavior and late-game armor crafting remained unverified; see the later production check below.

### User in-game production check — 2026-12-21

- The user confirmed that the researched Aramid bill produces the textile, requires Crafting 6 and makes the expected recipes available.
- The bill feels expensive and slow, but the user accepts that as appropriate for a late industrial textile.
- The user did not report a current game build or complete mod order for this check. The earlier local baseline recorded above is RimWorld 1.7.5041 rev1065 with Combat Extended 1.7.4.0.
- Still unverified: crafting every CE armor alternative, resulting apparel stats in game, and save/reload behavior.
