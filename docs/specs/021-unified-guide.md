# 021 · Unified guide: one source, in-game book and website wiki

| | |
|---|---|
| **Status** | Implemented as of 2026-12-24: the in-game guide and the website's `/wiki` render the same files · The Crafter Block is retired (owner decision 2026-12-09, [decisions log](../decisions/log.md)): its mentions below are historical |
| **Milestone** | M3 · Gameplay foundations |
| **Repos** | Arffornia_Mods (guide source, datagen), Arffornia_Website (`/wiki`), docs |
| **Related** | [002](002-machine-framework.md) (multiblock templates) · [017](017-progression-model/spec.md) (snapshot) · [018](018-ui-framework.md) (one visual identity) · initiative [#31](https://github.com/Arffornia/docs/issues/31) |

## Summary

Players need a guide for machines, multiblock structures and recipes. Today there is none, in game
or on the website. This spec writes it once, as Markdown, and shows it twice: as an in-game book
([GuideME](https://guideme.appliedenergistics.org), already in the pack) and as a wiki page on the
website. Pages about data (multiblocks, recipes, milestones) are generated from the same files the
game runs on, so they cannot drift from the code.

A prototype follows in Arffornia_Mods and Arffornia_Website: the guide index, the Crafter page, one generated page per
multiblock (the Smelter today), and a `/wiki` route that renders the same files.

## Goals

- One source of truth per page. No page is written twice, in two formats.
- Multiblock pages show the structure layer by layer with block counts, from the template the server
  matches.
- Recipes and milestones come from data, not from copy and paste.
- English and French, with English as fallback.
- Both renderers are tested, so a page that breaks one of them fails CI.

## Non-goals

- Replacing the progression viewer ([018](018-ui-framework.md)). The guide links to it.
- Full parity of GuideME features on the web. The website renders a documented **subset** (below).
  Interactive 3D scenes stay in game; the web shows layer grids.
- Player-written pages or a wiki editor.

## Design

### Source format

GuideME Markdown, as a **data-driven guide** `arffornia:guide`. It needs no Java registration.

| Piece | Path in Arffornia_Mods (`src/main/resources`) |
|---|---|
| Guide definition | `assets/arffornia/guideme_guides/guide.json` |
| Hand-written pages | `assets/arffornia/guides/arffornia/guide/<path>.md` |
| French pages | `assets/arffornia/guides/arffornia/guide/_fr_fr/<path>.md` |
| Generated pages | `src/generated/resources/assets/arffornia/guides/arffornia/guide/...` (datagen, committed) |

Rules for pages:

- Front matter carries `navigation` (title, parent, icon, position) and `item_ids` for the item the
  page documents, so `<ItemLink>` and "hold G" land on it.
- Item names, icons and recipes are tags, never copied text: `<ItemLink id>`, `<ItemImage id>`,
  `<RecipeFor id>`.
- A page uses only the **subset** below. A test fails on any other tag, so a page never works in game
  and breaks on the web.
- A default page has a French twin with the same path; a test lists the missing ones.

### The shared subset

| Element | In game (GuideME) | On the website |
|---|---|---|
| Headings, paragraphs, lists, tables, bold, italic, links, inline code | native | CommonMark |
| Link to another page `[x](multiblocks/smelter.md)` | native | `/wiki/multiblocks/smelter` |
| `<ItemLink id>` | name, tooltip, link to the page owning the item | icon, name, link to the page owning the item |
| `<ItemImage id>` | item render | icon |
| `<RecipeFor id>` | recipe view | crafting grid from the recipe JSON |
| `<GameScene>` with `<Block id x y z>` | 3D scene | one grid of icons per `y` layer |
| `<SubPages>` | list of child pages | the same list |
| Front matter | navigation tree | sidebar and breadcrumb |

New tags enter the subset only with a web renderer and a test. `<Block>` coordinates are the
contract for structures: `x` west to east, `z` front to back, `y` up.

### Generated pages

| Page | Generated from | Where |
|---|---|---|
| Multiblock, one per structure | the layer patterns of `MultiblockStructureProvider` (the same source as the NBT template and the formed model) | datagen writes `multiblocks/<id>.md` in EN and FR: block count table sorted by count, the whole structure, then one scene per layer |
| Machine recipes | the recipe JSON in `data/arffornia/recipe` | `<RecipeFor>` on hand-written machine pages; the web reads the same JSON |
| Milestones | the [017](017-progression-model/spec.md) published snapshot | a generator reads the snapshot and writes one page per milestone graph, with stage, requirements and unlocks. Run by the release job, not by hand |

Generated pages are committed, so a review sees what players will read and CI fails when datagen and
the repo disagree (`runData` then `git diff --exit-code`). Block names in the pages come from the lang
files, never from the datagen code.

Milestone pages depend on the snapshot of the moment. They are regenerated at each publish of a
snapshot ([017](017-progression-model/spec.md)) and ship with the next pack, not with the website
deploy, so the book and the wiki always show the same tree.

### Website export

- **Route:** `GET /wiki/{path?}`, public, no login. `/wiki` is the guide index. A page is
  `/wiki/multiblocks/smelter`. A missing page returns 404.
- **Source on the website:** `resources/wiki/` holds a synced copy of the guide pages
  (`guide/`, `guide/_fr_fr/`), the recipe JSON and the lang keys for item names. A script
  (`scripts/wiki-sync.sh <mods-checkout>`) copies them; a CI job on the website checks that the copy
  matches the mod release pinned in `config/wiki.php`. The pack release is the only thing that moves
  the pin, so the wiki never shows content that no player has in game yet.
- **Rendering:** CommonMark with raw HTML disabled. The GuideME tags are replaced by tokens before
  parsing and expanded after, from a fixed allow-list. An unknown tag is a visible error block in
  development and a test failure in CI.
- **Icons:** `https://<site>/icons/128/<namespace>/<path>.png`, the contract of
  `scripts/icons/README.md`. The prototype links icons directly. Showing `_fallback.png` for an id missing from the
  manifest needs the manifest cached server side (work item 7).
- **Layers:** each `y` of a `<GameScene>` becomes a grid of icons with the block count of the layer.
  A reader without 3D still builds the structure.
- **i18n:** the page language is the site locale (`fr` cookie, then `Accept-Language`), then English.
  A French page is `_fr_fr/<path>`, as GuideME expects. The wiki's own labels (breadcrumb, "on this
  page") are in `lang/{en,fr}/wiki.php`, covered by the parity test.
- **SEO:** pages get a title and description from front matter and join `sitemap.xml`.

### Alternative considered: GuideME's own website generator

GuideME can export a static site (`guideme.web.WebSiteGenerator`), including 3D scene renders. It
needs a game run to export, produces a separate static site with its own look, and cannot show the
site's header, login state or locale cookie. It also ties the wiki to a Minecraft run in CI. The
`/wiki` route costs a renderer for a small subset but keeps one visual identity ([018](018-ui-framework.md)),
the site's i18n and its icon service. It is the recommended path (D1).

## Testing

| Layer | Test |
|---|---|
| Mods, unit | Multiblock page generation: counts, ordering, one scene per layer, FR text. French twin exists for every hand-written page. Front matter present |
| Mods, datagen | `runData` leaves no diff |
| Mods, subset | A test scans every page for tags outside the subset |
| Website, feature | `/wiki` renders the index; a page renders item links with `/icons/` URLs, a recipe grid and layer grids; French is chosen by cookie; missing page is 404; raw HTML in a page is escaped |
| Website, parity | The renderer's tag list equals the subset table (a test reads both) |
| In game | Open the guide, check the pages by eye. Needs Brian once per batch ([GuideME live preview](https://guideme.appliedenergistics.org/) helps) |

## Migration

None: no guide exists yet. The prototype adds the index, Crafter page and generated multiblock pages.
Each new machine adds one page and one `item_ids` entry.

## Decisions needed

| # | Decision | Recommendation |
|---|---|---|
| D1 | Web rendering: own `/wiki` route on the subset, or GuideME's static site export | `/wiki` route. Same look, locale and icons as the site, no game run in CI. Cost: a small renderer to maintain |
| D2 | How the website gets the pages: synced copy pinned to the pack release, or fetched from the mod repo at request time | Synced copy pinned to the release. The wiki never runs ahead of the pack, and the site has no runtime dependency on GitHub |
| D3 | Who owns milestone pages: generated from the 017 snapshot, or hand-written descriptions per graph | Generated, with one optional hand-written intro per graph. Milestones change with every snapshot; prose goes stale |

## Work breakdown

| # | Title | Repo | Acceptance criteria | Effort |
|---|---|---|---|---|
| 1 | Prototype: guide index, Crafter page, generated multiblock pages | Mods | Datagen writes EN and FR pages; unit tests above | S |
| 2 | Prototype: `/wiki` route and renderer for the subset | Website | Feature tests above | M |
| 3 | Subset lint: fail on tags outside the table | Mods, Website | Both repos fail on an unknown tag | S |
| 4 | `wiki-sync.sh` and the pin of the pack release | Website | CI checks the copy against the pin | S |
| 5 | Machine pages for each machine and its recipes | Mods | One page per machine, EN and FR | M |
| 6 | Milestone pages from the snapshot | Mods | Generator reads the published snapshot; one page per graph | M |
| 7 | Wiki sidebar, breadcrumb, search, sitemap | Website | Feature tests; page titles in `sitemap.xml` | M |
| 8 | In-game check and the "hold G" link on machines | Mods | Seen by Brian | S |
