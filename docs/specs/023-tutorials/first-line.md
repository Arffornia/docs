# 023 · The first line: teach a player to link two machines

| | |
|---|---|
| **Status** | Built in [Mods#273](https://github.com/Arffornia/Arffornia_Mods/issues/273). Choices: agent, under the owner's delegation of 2026-12-21, reversible |
| **Part of** | [023 Tutorials](../023-tutorials.md). Same engine, same kind of private room |

## Why

After **First power**, the next goal asks for Tarred Planks. They need two machines: a Smelter that cooks logs into charcoal
and wood tar, and an Assembler that joins tar and planks. Nothing taught that. The tour stops at one Smelter.

## What the player must understand

| Idea | How the lesson shows it |
|---|---|
| A **port** is the only way in or out of a machine | The Smelter has a hole where its Fluid Output Port goes. Without it, no tar comes out |
| The **side** matters | The Smelter's output and the Assembler's drive face each other. That is why the Smelter stands one block higher |
| A machine needs **power** | The player puts a Firebox at the drive end of the Assembler |
| A **link** carries things without the player | A hopper under the Smelter's output drops its charcoal into the Firebox |
| A hopper **points** where you click | A hopper that points elsewhere is refused, with the reason |
| Fluids travel by **bucket or pipe** | The lesson uses a bucket: it needs no other mod and no unlock |
| Take the **result** | The Assembler's screen outlines it |
| Where a machine's **block list** is | The player opens it once in the room, before they need it at home |

## The lesson, `first_line`: about 6 minutes, 10 short steps

1. Place the Fluid Output Port in the gap.
2. Wrench on the Smelter.
3. Cook 16 logs. The Smelter goes on alone while the player works on the rest.
4. Place the Firebox in the Assembler.
5. Place the hopper against the Firebox.
6. Wrench on the Assembler. The charcoal now runs it.
7. Fill a bucket at the tar port.
8. Pour the tar, add planks, take the first Tarred Plank.
9. See the blocks a Smelter is made of: JEI's "uses" key on its controller.
10. Confirm, then home.

No camera move. No reward: the parts of the next goal are the reward. Items are given, and the player's own inventory waits at home.

## Why a hopper and a bucket

In the small pack, Create's pipes open at stage 2 and Mekanism's pipe must be set to pull. A Create belt needs rotation. A hopper and a
bucket work on the first evening, in every pack. The last text says that pipes, cables and shafts plug into the same ports.

## When the player does it another way

- **In the room**, the pieces have one place, because later steps point at them. A piece put elsewhere is refused with a short
  reason and is not lost. Order is free where it can be: tar or planks first, coal by hand or by hopper.
- **Tar cannot be spilled** in the room. A bucket used too early says how much the tank holds, in the room and at home.
- **At home only the result counts**: the Smelter made something, then the Assembler made something. Any fuel, pipe or layout passes.
- If only the tar is missing, the Assembler's screen says so. In a machine left open after its step, the panel says to go back outside.
- A step can be skipped, and Previous step rebuilds the room, as in every tutorial.

## How they take it home

`first_line_home` starts by itself after the lesson: build the Smelter, then the Assembler. Its texts send to the machine sheet (JEI's
"uses" key on a controller), which lists the blocks and pins them on screen.

## How a player finds it

| Moment | What says it |
|---|---|
| First power is delivered | A tip names the menu and the lesson |
| "What now?" (help key) | The lesson is proposed until the player tries it or holds a Tarred Plank |
| "How do I...?" | "Link two machines" |
| Tutorial menu | A line, to replay it at any time |

## What it adds to the engine

- Trigger `item_held` (`item`, `count`): the player has the item, however it came. No game event says that a stack left a machine.
- Argument `facing` of `place_block`, in a trigger and in a solution: the block must point that way.

## How it is proven

- Unit tests read the recipes: the logs given fill exactly the bucket the text promises, and the planks are enough.
- GameTests play it on a real server. The Assembler is fuelled only by the hopper's charcoal.
- A robot plays it with keys and mouse on every pull request, without a skip (`make playthrough TUT=first_line NO_SKIP=1`).
