# 035 · Gas port

| | |
|---|---|
| **Status** | Proposed. Design only, no code |
| **Milestone** | M3 · Gameplay foundations, with the first recipe that uses a gas |
| **Repos** | Arffornia_Mods, Arffornia_Assets (model) |
| **Related** | [002](002-machine-framework.md) (ports) · [029](029-cross-mod-alternatives.md) M2 · [034](034-voltage-tiers.md) |

## Summary

The owner asked on 2026-12-24: is there a universal gas, like RF for energy? If yes, use it.

**Yes in this pack, but it belongs to Mekanism, not to NeoForge.** Mekanism calls it a *chemical*, and the pack's
other pipe and storage mods use that same interface. The gas port should use it too, as an optional dependency.

## Facts

| Question | Answer | Source |
|---|---|---|
| Does NeoForge have a gas capability? | No. `Capabilities` has energy, fluids and items only | NeoForge 21.1.172 sources |
| Does it know gases at all? | Only a tag, `c:gaseous`, for fluids that are gases, such as steam. They move through fluid pipes | `Tags.Fluids.GASEOUS` |
| Is Mekanism in the pack? | Yes, 10.7.14.79, in the full and the demo pack, server and launcher | Arffornia_Provisioning mod lists |
| What is its interface? | Block capability `mekanism:chemical_handler`, type `mekanism.api.chemical.IChemicalHandler` | Mekanism jar |
| Who else uses it? | Pipez, LaserIO, Ender IO, XNet Gases, Applied Mekanistics, Refined Storage Mekanism Integration, Super Factory Manager, Extreme Reactors | Reference found in each jar |
| May it be optional? | Yes. Pipez and LaserIO declare Mekanism optional and create the capability from its name. Our `neoforge.mods.toml` already lists it as optional | Jars, Arffornia_Mods |
| License | MIT | Mekanism `neoforge.mods.toml` |

PneumaticCraft's compressed air is a pressure system of its own, not this interface.

## Design

| Subject | Choice |
|---|---|
| Blocks | `chemical_input_port` and `chemical_output_port`, shown to players as "Gas Port". Registered only when Mekanism is loaded, as the kinetic port is with Create |
| Code | Classes under `compat/mekanism/`, compile-only dependency. The rest of the mod never names a Mekanism class |
| Port kinds | `CHEMICAL_INPUT`, `CHEMICAL_OUTPUT`, faces switched with the Wrench as on the other ports |
| Machine | One tank per direction, 4,000 mB as the fluid tanks |
| Recipes | New optional lists of chemical id and amount. The id is plain text, so the recipe format works without Mekanism |
| Rule M2 of spec 029 | A gas appears in an **alternative** recipe only. A base recipe never needs Mekanism |
| Radioactive chemicals | Refused (`Chemical.isRadioactive`), so breaking a machine cannot spill any |
| Steam and other gaseous fluids | Stay on the fluid port. Mekanism's Rotary Condensentrator converts for those who need it |

## Testing

GameTests with Mekanism, already in `gameTestPackMods`: fill through a face, refuse a wrong or radioactive
chemical, drain at craft, save and load, server start without Mekanism.

## Decisions needed

| # | Question | Recommendation |
|---|---|---|
| D1 | Code the port now or with its first recipe? | **With its first recipe** (agent). No Arffornia recipe uses a gas today, so a port alone would do nothing |

## Work breakdown

| # | Task | Repo | Effort |
|---|---|---|---|
| 1 | Capability, two ports, tanks, save data, GameTests | Mods | M |
| 2 | Recipe fields, processor, JEI, machine screen gauge | Mods | M |
| 3 | Model of the port | Assets | S |
| 4 | First alternative recipe that uses a gas | docs, Mods | S |
