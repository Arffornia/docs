# Research · Cosmetics and pets

| | |
|---|---|
| **Date** | 28 Nov 2026 |
| **Initiative** | [#34 Cosmetics and pets](https://github.com/Arffornia/docs/issues/34) |
| **Related** | [008](../specs/008-economy-and-rewards.md) (typed rewards, `cosmetic` grant) · [020](../specs/020-crates-and-keys.md) (crates and keys) · [002](../specs/002-machine-framework.md) (GeckoLib in the pack) |
| **Status** | Research, awaiting decisions |

## Question

Own hats, clothes and pets for the NeoForge 1.21.1 pack, with server-authoritative ownership
delivered as a reward type. Build in the Arffornia mod, or start from an existing mod?

## Recommendation

**Build it in the Arffornia mod, on GeckoLib, with ownership as a server-side player
attachment.** Do not depend on a cosmetics mod. Keep Pi's Cosmetics (MIT) as the reference
implementation to read.

Main trade-off: we write and maintain the renderer, the equip UI and the pet follower
(roughly one initiative of work), in exchange for ownership that is a native reward type, one
asset pipeline shared with machines, and no licence or abandonment risk on a mod we cannot patch.

## Why not an existing base

The server is the only source of truth for ownership (008). Every candidate either ties
ownership to items in an inventory, ships its own command-based grant system, or has a licence
that blocks patching it.

## Survey (NeoForge 1.21.1, data from the Modrinth API on 28 Nov 2026)

| Mod | Does | Licence | Last update | Ownership model | Fit |
|---|---|---|---|---|---|
| [Pi's Cosmetics](https://modrinth.com/mod/piscosmetics) | Worn cosmetics rendered on the player through GeckoLib, animated, datapack-defined | MIT ([source](https://github.com/Pi-Eta/PisCosmetics)) | 21 Oct 2026 | A generic item with custom data, placed in armour or Accessories slots | Closest to our rendering needs. Item-based ownership, no pets, small project (557 downloads) |
| [Manas Cosmetics](https://www.curseforge.com/minecraft/mc-mods/manas-cosmetics) | Hats, wings, auras, pets from `.bbmodel`, wardrobe UI, tickets, crates | All rights reserved, free to use, no modification or redistribution | 27 Oct 2026 | Server-authoritative, granted by command, kit, ticket or crate | Best feature match. Closed: we cannot patch it or bundle assets, and it needs Architectury |
| [Weaver's Cosmetics](https://modrinth.com/mod/weavers-cosmetics) | 3D hats and helmets, GeckoLib | All rights reserved | 1 Jun 2026 | Items | Hats only, closed |
| [CosmeticsLite](https://www.curseforge.com/minecraft/mc-mods/cosmeticslite-neoforge-1-21-1) | Pets, hats, capes | Not verified | May 2026 | Not verified | Not evaluated further |
| [Cosmetica](https://modrinth.com/mod/cosmetica) | Hats, shoulder buddies, back bling from an external Cosmetica service | Apache-2.0 ([source](https://github.com/Cosmetica-cc/Cosmetica-2)) | 2 Nov 2026 | Client-side, external account service | Wrong sync model: not server-side |
| [Cosmetic Armor Reworked Forked](https://modrinth.com/mod/cosmetic-armor-reworked-forked) | Skin slots for armour | MMPL ([source](https://github.com/zzik2/CosmeticArmorReworkedForked)) | 27 Feb 2026 | Player picks any item as a skin | Re-skins existing items, no custom models |
| [CosmeticArmours](https://modrinth.com/mod/cosmeticarmours) | Armour skins | All rights reserved | 21 Nov 2026 | Items | Same limit |
| [Accents](https://modrinth.com/mod/accents) | Hats and back items, Curios or Trinkets slots | Custom (Obscuria) | 19 Sep 2026 | Items | Fixed catalogue |

Slot frameworks, both usable if we want slots without writing them:

| Framework | Licence | Last update | Note |
|---|---|---|---|
| [Curios API](https://modrinth.com/mod/curios) | LGPL-3.0-or-later | 26 Nov 2026 | De facto standard, 34M downloads. Item-based |
| [Accessories](https://modrinth.com/mod/accessories) | MIT | 16 Oct 2026 | Used by Pi's Cosmetics, 15M downloads. Item-based |
| [GeckoLib](https://modrinth.com/mod/geckolib) | MIT | 27 Nov 2026 | Already planned for machines (002) |

Whether Curios or Accessories is already in the ~330 mod pack is not checked here. Both are
item-slot systems: ownership would be an item the player could lose, drop or dupe, which 008
forbids. Slots are the wrong abstraction for ownership.

## Options

| | A. Own code in the Arffornia mod | B. Fork Pi's Cosmetics | C. Manas Cosmetics as is | D. Curios or Accessories plus own items |
|---|---|---|---|---|
| Ownership as reward type (008) | Native: the `cosmetic` grant writes the attachment | Rewrite ownership, forked renderer stays | Bridge through its `give` command, which 008 forbids (no console strings) | Items in inventory, can be lost or duplicated |
| Pets | Written (follower, below) | Not present | Present | Not present |
| Licence | Ours | MIT, fork allowed | Cannot modify or redistribute | MIT or LGPL |
| Pipeline fit (Blockbench to GeckoLib) | Same as machines | Same | `.bbmodel` direct | Own |
| Upstream risk | None | Small project, fork drifts | Closed, single maintainer | Low |
| Effort | Highest | Medium | Lowest | Medium |

## How other servers do it

Public documentation on this is thin. The verified part: packaged servers that control the
client (like ours, through the launcher) do not need resource-pack tricks. Plugin-only servers
on vanilla clients get cosmetics from resource-pack custom model data and display entities,
which cannot do animated GeckoLib models and is not our situation. I found no primary source
describing how Hypixel, Wynncraft or Origin Realms deliver theirs, so this report does not
claim it.

## Design for option A

**Ownership and equip state.** A NeoForge data attachment on the player holds
`owned: Set<ResourceLocation>` and `equipped: Map<Slot, ResourceLocation>`, persisted with the
player. Sync of `equipped` to tracking clients uses the attachment sync support; confirm the
exact API on the target NeoForge build before the spec. `owned` stays server-side and syncs to
its owner only, for the wardrobe screen.

**Delivery.** The `cosmetic` grant in 008 (`arffornia:pet/kitten`) adds the key to `owned`.
Same exactly-once claim path as items. Crates (020) roll a `cosmetic` grant. Duplicate key: the
reward converts to currency, set in the reward data, not in code.

**Rendering of other players.** A GeckoLib layer on the player renderer draws each equipped
hat or clothing piece, attached to a head, body or arm bone. Only the id travels over the
network, models load from the client's pack. Clients without the model fall back to nothing.
Cost to watch: one extra model per visible player, so cap equipped slots (for example 1 hat,
1 outfit, 1 pet) and skip rendering beyond a distance.

**Pets.** Two designs:

- Cosmetic follower: a client-side render of a GeckoLib model that trails the owner, no entity
  on the server, no AI, no damage. Cheap and cannot grief. Needs the owner's position and
  state only, which the client already has.
- Real entity: server-side mob with AI. Costs ticks, collisions and chunk loading for little
  gain.

Recommended: cosmetic follower, animated by speed and state (idle, walk, sit when owner is
idle, fly for flying pets).

## Pipeline

Reuse the machine pipeline, from the `machine-model` skill
(`Arffornia_Assets/docs/MACHINE-PIPELINE.md`):

| Step | Machines today | Cosmetics and pets |
|---|---|---|
| Concept | Image lab, Brian picks | Same, one round per set |
| Model | Code-built cubes and pixel art in `tools/pix` (`build.mjs`, `parts.mjs`, `palettes.mjs`), exported to Blockbench | Same. Add part helpers for head-mounted hats and body-mounted outfits |
| Animation | Keyframes in code, GeckoLib | Pet idle, walk, sit, fly. Hats mostly static or a loop |
| Lint | Physics and mechanics proven by `tools/lint` | New rules: bounds against the player model (no clipping into the head), cube budget per slot, no floating parts |
| Review | Interactive 3D viewer | Add a player model in the viewer to judge fit |
| Ship | Model to the mod | Model plus a cosmetic JSON (slot, bone, offset) in the mod's data |

Pets follow the Minecraft-style animal skill: blocky proportions, few cubes, a readable
silhouette, quadruped walk cycle. I could not locate that skill in the repos from here, so the
rules it adds to the lint are to be confirmed when the work starts.

Pipeline risks: the lint assumes machines (gears, drive chains), so cosmetics need a
fit-oriented rule set. `geo2bb.mjs` already converts GeckoLib geo to `.bbmodel` for reference
renders, so Manas or Pi's assets can be inspected but not shipped.

## Decisions for Brian

| # | Decision | Options | Proposal |
|---|---|---|---|
| D1 | Base | (a) own code in the Arffornia mod, Pi's as reference; (b) fork Pi's Cosmetics (MIT) and add attachment ownership | **(a)** |
| D2 | Pets | (a) cosmetic follower, client-side only; (b) real server entity | **(a)** |
| D3 | Equip limit per player | (a) 1 hat, 1 outfit, 1 pet; (b) more slots (back, wings, aura) later | **(a)**, extra slots as data later |

## Next steps if D1 to D3 are accepted

1. Spec 021 in `docs/specs/` with the attachment, the wardrobe screen and the `cosmetic` grant handler.
2. Mods issue for the renderer layer and the pet follower, behind a single test cosmetic.
3. Assets issue for the cosmetic part helpers and lint rules.

## Sources

- [Pi's Cosmetics](https://modrinth.com/mod/piscosmetics), [README](https://raw.githubusercontent.com/Pi-Eta/PisCosmetics/main/README.md)
- [Manas Cosmetics](https://www.curseforge.com/minecraft/mc-mods/manas-cosmetics)
- [Weaver's Cosmetics](https://modrinth.com/mod/weavers-cosmetics), [CosmeticsLite](https://www.curseforge.com/minecraft/mc-mods/cosmeticslite-neoforge-1-21-1), [Cosmetica](https://modrinth.com/mod/cosmetica), [Accents](https://modrinth.com/mod/accents)
- [Cosmetic Armor Reworked Forked](https://modrinth.com/mod/cosmetic-armor-reworked-forked), [CosmeticArmours](https://modrinth.com/mod/cosmeticarmours)
- [Curios API](https://modrinth.com/mod/curios), [Accessories](https://modrinth.com/mod/accessories), [GeckoLib](https://modrinth.com/mod/geckolib)
