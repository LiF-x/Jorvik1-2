# Object-id remap (2.2.0)

## What changed

The JorvikModv2 script in this pack registers its objects under the ids in the
"Script id" column below (for example "Flag PvP" = 2452). Up to 2.1.0,
`data/cm_objects.xml` still defined those objects under older ids. As a result:

- ids 2401–2413 each had **two** definitions in `cm_objects.xml`: the JorvikMod object the script registers
  under that id, and a JorvikModv2 object (for example 2401 "Wooden Bridge" and "Flag PvP");
- 18 JorvikModv2 objects had their definition under an id the script does not register them under.

2.2.0 moves those 18 definitions to the ids the scripts register. JorvikMod keeps 2400–2413 unchanged.
Before the change nothing else in the shipped data referenced the moved ids (`skill_types.xml` named
only JorvikMod's 2404, 2409 and 2410). The JorvikModv2 abilities copied into `skill_types.xml` in 2.2.0
use the new ids (see below).

Matching rule: by object name from each script's `ObjectsTypes` registration, and for the modular pieces
by name plus level (the script files base pieces under parent 2473 "Modular Constructions" and "lvl 1"
pieces under 2480 "Modular Constructions lvl 1"). Never by position.

## Mapping

| Old id in cm_objects.xml | Name in cm_objects.xml | New id | Script object | Basis |
|---|---|---|---|---|
| 2401 | Flag PvP | **2452** | Flag PvP | name |
| 2402 | Flag PvE | **2453** | Flag PvE | name |
| 2404 | Stone Gate 2x1 | **2554** | Stone Gate | name prefix (only stone gate in either file) - please confirm |
| 2405 | Small Wooden Bridge | **2455** | Small Wooden Bridge | name |
| 2406 | Small Stone Bridge | **2456** | Small Stone Bridge | name |
| 2407 | Large Wooden Bridge | **2457** | Large Wooden Bridge | name |
| 2408 | Large Stone Bridge | **2458** | Large Stone Bridge | name |
| 2409 | Large Stone Bridge End | **2459** | Large Stone Bridge End | name |
| 2410 | Small Stone Bridge End | **2460** | Small Stone Bridge End | name |
| 2412 | Small Log Wall | **2561** | Small Log Wall | name + base level (parent 2473) |
| 2413 | Small Wooden Pillar | **2562** | Small Wooden Pillar | name + base level (parent 2473) |
| 2414 | Small Log Corner Wall | **2563** | Small Log Corner Wall | name + base level (parent 2473) |
| 2415 | Small Log Wall with Window | **2564** | Small Log Wall With Window | name + base level (parent 2473) |
| 2416 | Small Log Wall With Shutters | **2565** | Small Log Wall With Shutters | name + base level (parent 2473) |
| 2417 | Small Log Wall With Entrance | **2566** | Small Log Wall With Entrance | name + base level (parent 2473) |
| 2418 | Small Log Wall With Door | **2567** | Small Log Wall With Door | name + base level (parent 2473) |
| 2419 | Small Wooden Floor Entrance | **2568** | Small Wooden Floor Entrance | name + base level (parent 2473) |
| 2473 | Small Wooden Floor | **2569** | Small Wooden Floor | name + base level (parent 2473); 2473 is the script's "Modular Constructions" category |

All other Jorvik entries in `cm_objects.xml` already used the id the script registers (including all
"lvl 1" pieces 2481–2484, 2495–2499, 2544–2548) and are unchanged.

## Other data changes in 2.2.0 (owner decisions)

- **2404 "Stone Gate 2x1" → 2554 "Stone Gate"**: confirmed by the authors.
- **2519 "Horse cart" removed** from `cm_objects.xml`. No script registers 2519; the scripts' cart is
  3016 "Wood Cart", which keeps its own definition.
- **Definitions for objects that had none**:
  - 2403 "Small Wooden Shed" (JorvikMod): already defined in this pack's `cm_objects.xml` at 2403.
    It was miscounted as missing in an earlier revision of this note; no change was needed.
  - 2407 "Wooden Barricade" (JorvikMod, parent 1902), 2501 "Wall Torch" and 2503 "Small Candle"
    (JorvikModv2, parent 1902): **no definition exists** for these ids in this pack, in the standalone
    JorvikMod or in the standalone JorvikModv2. Their parent-1637 counterparts (2406, 2500, 2502) are
    defined. Nothing was invented; they remain without a `cm_objects.xml` entry until the authors provide
    one.
  - The category ids (2473, 2480) and the inventory items (books, kits, sheets, blanks, scissors,
    stamp) are not placed in the world and do not need an entry.
- **`skill_types.xml`: JorvikModv2's ability additions copied in**, as the standalone JorvikModv2 makes
  them: the "Metal Tools" ability renamed to "Metal Tools and Coins" with the metal scissors and stamp as
  tools (2536, 2537); ability 144 renamed "Open/Close"; and the object-type lists for the modular pieces, roofs, carts, siege tower, torches,
  candles, gate, longhouse, church and sanctum. One id was translated: the standalone data names the base
  Small Wooden Floor by its old id 2473, which this pack writes as **2569** (see the table above).
  Every object id now referenced in `skill_types.xml` is either vanilla or registered by the scripts.

## 2.2.1: NPC statue ability removed

2.2.0 also copied the standalone JorvikModv2's "NPC's" creation ability for the animal and NPC statues.
That ability uses **id 23, which vanilla already uses** for "a Camp". The client refuses to start on a
duplicate ability id ("Can't startup: failed to load skills/abilities"; the game log says
`AbilityManager::_parseXmlAbilityNode() - ability already initialized (id=23)`).

2.2.1 removes that one ability. Every other JorvikModv2 ability addition stays. The statue objects
(2504–2515, 2521–2523, 2534) are still registered and defined; only the ability to build them in game
is left out until it has an ability id that is free in vanilla and that the authors confirm. Neither
script references ability 23 or any ability id: the only "SkillTypeID" mentions in
`mods/JorvikModv2/mod.cs` are commented-out recipe SQL, so choosing a new id needs no script change.

`tools/check_data_ids.py` now fails on any duplicate ability id, skill id, or pack-range object id in
the shipped data. Run it before every release.

## 2.3.0: NPC statues removed (client datablock ceiling)

**The ceiling.** The client gives every object type a `ShapeBaseImageData` datablock. Types without an
explicit id are numbered automatically, counting up, and the count must stay **below 1016**: vanilla
uses explicit datablock ids from 1016 (`revoke_ritual`, an `SFXProfile`) to 1023, and 1023 is the
highest id a datablock can have. Going past it crashes the client while joining:

```
SimObject::setId() - trying to register SimObject with the same mId [0] two times!
Previous obj: SFXProfile(revoke_ritual)
```

This happened with 2.2.1 together with the Containers mod. The last automatic id was 1015, for
object type 2520, and 12 more types were still waiting (2521–2529, 2485, 2534, 3016), so that set
needed ids up to about 1027.

**The change.** 2.3.0 removes the 15 NPC statue object types, the ones the removed "NPC's" ability built
(2504–2506, 2508–2515, 2521–2523, 2534):
- their registrations, recipe callbacks and functions in `mods/JorvikModv2/mod.cs`;
- their `cm_objects.xml` definitions;
- their 2D icons in the client modpack;
- their ids in the manifest's `objectTypeIds`.

Their 3D models are base-game models and were never shipped by this pack.

| | before (2.2.1) | after (2.3.0) |
|---|---|---|
| Object types the scripts register | 102 | **87** |
| Pack object definitions in `cm_objects.xml` | 84 | **69** |

**Correction (2.4.0): this did not help.** The statues never took an automatic `ShapeBaseImageData`
id, so removing them freed none, and the margin estimated here was wrong. The measured budget and the
fix are in the 2.4.0 section below.

**Adding objects later.** Every new object type, in this pack or in any mod installed alongside it, uses
one id from that budget. Before adding objects, check the client log of a join with the full intended mod
set: the highest automatic `ShapeBaseImageData` id must stay below 1016.

**Not regenerated here.** The framework export files under `data/` (`objects_types.xml`,
`recipe.xml`, `recipe_requirement.xml`) and under `yolauncher/modpack/data/` are not shipped by the
manifest, and they still list the statues. A host that builds its client modpack from them needs to
re-export after updating; hosts that generate the client tree on the server, as Rampart does, are
unaffected.

## 2.4.0: eight more object types removed (measured datablock budget)

**Measured budget.** Vanilla's 310 object types that take an automatic `ShapeBaseImageData` id end at
id **975**. The ceiling is vanilla's explicit id **1016** (`revoke_ritual`), so a server's mods have
**40 automatic ids (976–1015)** in total.

**Which Jorvik objects take one.** Only the building pieces with a placeable model take an automatic
id: 2403, 2406, 2474–2484, 2493–2502, 2518, 2520, 2544–2551 and 2561–2569. That's 42 registered ids,
of which **40** are defined in `cm_objects.xml`; 2480, the "Modular Constructions lvl 1" category, and
2501, a parent-1902 variant, have no definition. Statues, inventory items and categories don't take one.

**What overflowed.** 2.3.0 needed 48. The client log stopped at id 1015 (object type 2520) with eight
objects still waiting, so 2.4.0 removes them completely:

| id | object |
|---|---|
| 2524 | Small Wooden Pier |
| 2525 | Small Wooden Pier T |
| 2526 | Small Wooden Pier L |
| 2527 | Wattle Wicket |
| 2528 | Idol Cross |
| 2529 | Wooden Church (JorvikModv2; JorvikMod's own Wooden Church 2410 stays) |
| 2485 | Sanctum of the Sleeper (this also ends the id clash with the Church mod) |
| 3016 | Horse cart LOG/wood |

For each one, the change removes:
- the script registration, recipe callback and functions in `mods/JorvikModv2/mod.cs`;
- the `cm_objects.xml` definition;
- its ids in the `skill_types.xml` ability lists (18 tokens; no list became empty that vanilla doesn't
  already leave empty);
- the client models and icons only these objects used (5 model folders, the pier models and 21 icons);
- the manifest ids.

The Horse cart's client datablock `HarnessedWoodHorseCart` (explicit id 702, object type 3016) is
removed from `Transport.cs` with it. `MountedCart` (691, a vanilla cart) and `HarnessedSiegeTower`
(703, object type 2520) stay.

| | 2.3.0 | 2.4.0 |
|---|---|---|
| Object types the scripts register | 87 | **79** |
| Pack object definitions in `cm_objects.xml` | 69 | **61** |
| Objects taking an automatic image id | 48 | **40** |

**Margin: none.** The 40 remaining pieces fill ids 976–1015 exactly, so the pack uses the whole
budget by itself. Any other mod on the same server that adds an object type with a placeable model will
push the client past 1015 and crash it while joining. Before combining this pack with such a mod, or
adding objects to it, a placeable object has to go for each one added, and a client join with the full
mod set should confirm that the highest automatic id stays at or below 1015.

## 2.4.1: carried-object images declared in script (removes the budget)

**Correction to 2.3.0 and 2.4.0.** The crash is not a datablock ceiling the pack has to fit under. The
client gives every movable object type an image datablock for carrying it, and for each type with no
image declared in script it generates one, numbered by a counter that starts at 800 and does not skip
taken ids. Vanilla's 176 generated images take 800-975; vanilla's explicit id 1016 (`revoke_ritual`)
is the first id the counter cannot use. The 40 ids measured in 2.4.0 are that gap, and every mod on the
server shares it.

**The fix.** `yolauncher/modpack/mods/Jorvik2/carryImages.cs` declares the 40 images itself, without an
id, so the engine gives them ids from its general object range instead and skips generating its own.
The file is generated by
[`ClientAutoloader/tools/gen_carry_images.py`](https://github.com/LiF-x/ClientAutoloader/blob/main/docs/carry-images.md),
which uses the client's selection rule and fields; for this pack it selects exactly the 40 types a
client numbered 976-1015. `cmod.cs` loads it on `onDatablockLoad`.

With it, this pack takes **none** of the shared range, and stacking it with other mods no longer
overflows it. Re-run the tool after adding or re-modelling a movable object.

**Still to confirm in a running client:** a join with this pack plus Knool-Pack must show no
`ShapeBaseImageData id=` line above 975 and no crash. Once confirmed, the object types removed in 2.3.0
and 2.4.0 can come back.

## 2.5.0: removed content restored

2.4.1 moved this pack's carried-object images out of the client's shared id range, and a client join
confirmed it. 2.5.0 brings back what 2.3.0 and 2.4.0 removed to fit that range:

| ids | objects |
|---|---|
| 2504-2506, 2508-2515, 2521-2523, 2534 | the 15 NPC and animal statues |
| 2524-2526 | Small Wooden Pier, Pier T, Pier L |
| 2527 | Wattle Wicket |
| 2528 | Idol Cross |
| 2529 | Wooden Church (JorvikModv2's; JorvikMod's 2410 also stays) |
| 2485 | Sanctum of the Sleeper |

Restored as they were before removal: script registrations, recipes and functions in
`mods/JorvikModv2/mod.cs`, `cm_objects` definitions, `skill_types` ability-list tokens, models, icons
and manifest ids.

**None of them ever used the shared range.** All 22 are registered with `IsMovableObject = 0`, so the
client never generated an image for them, and `carryImages.cs` is unchanged (40 images). Of everything
2.3.0 and 2.4.0 removed, only the Horse cart (3016) was movable. 2.3.0's set overflowed by that one id,
so the 2.3.0 estimate and 2.4.0's "measured budget" both overstated what had to go.

**The statues' build ability is back as id 359.** It was dropped in 2.2.1 because it reused vanilla's
ability id 23 ("a Camp"), which stops the client from starting. 359 is the first id above vanilla's
highest (358); no LiF-x mod adds abilities. Same definition otherwise: "NPC's", level 90, pray
animation, 50 stamina, builds the 15 statues. `tools/check_data_ids.py` passes (323 unique abilities).

**Church is declared incompatible.** The Church mod adds the same building as the Sanctum of the
Sleeper under the same id, 2485. The manifest now has `"incompatibleWith": ["LiF-x/Church"]`, so
Rampart refuses the pair with a clear message rather than an id collision.

**Not restored: 3016 Horse cart LOG/wood** and its `HarnessedWoodHorseCart` datablock (702). Id 3016
belongs to the LogCart mod's cart, which provides the log cart; bringing Jorvik's back would make the
two mods impossible to install together.

**Checked:** the transforms reproduce `data/cm_objects.xml` exactly (576 objects) and `data/skill_types.xml`
in every ability (323), with the one requirement-order difference in ability 97 that `main` already
had.

**Existing servers:** the restored ids are the same ids these objects had before 2.3.0/2.4.0, so a
server's earlier data refers to the same objects. Whether pieces placed before their removal survived
it depends on the server; see "Existing servers" below for how to check.

## 2.5.1: the statues' ability removed again (servers would not start)

**2.5.0 stopped servers from starting.** The server log ended with:

```
AbilityManager::_parseXmlAbilityNode() - using of unregistered ability (id=359)
Fatal: Can't load skills/abilities. Terminating.
```

Ability ids are not free numbers. The game engine has a fixed set of ability ids, and
`skill_types.xml` can only configure abilities from that set; an id the engine doesn't know stops the
server. So a mod cannot add a new ability, and 2.5.0's "NPC's" ability under id 359 was invalid. (The
original used vanilla's 23, which the engine knows, but that duplicates "a Camp" and stops the
client.)

2.5.1 removes that ability again. Everything else from 2.5.0 stays, including the 15 statues, which
are registered and defined but, as in 2.2.1 to 2.4.1, cannot be built in game yet. Making them
buildable means adding their ids to an existing vanilla ability's object list rather than adding an
ability; that needs a choice of ability and a test on a server.

`tools/check_data_ids.py` checks for duplicate ids; it cannot see the engine's set. Treat any ability
id that vanilla's `skill_types.xml` does not already contain as invalid.

## 2.5.2: recipes get their materials, Wood Cart back, tools, messages, heraldry, rules

**Recipes without materials (2.5.1 and earlier).** Each recipe was registered with an asynchronous insert,
and its materials in a callback. On a test boot, 162 material inserts landed after the game had already loaded
its recipes (`CmRecipesManager::_loadRecipesSql`), so about 40 recipes had no materials in game: statues,
piers, the Sanctum, decorator kits, sheets and tools. 2.5.2 registers all 100 recipes one after another, each
with its materials, so nothing lands after the load. **On an existing server, Jorvik recipe ids may reorder
once on the first boot.** A construction site or blueprint on a Jorvik recipe is the thing to check before
updating.

**Silver Sheet:** its callback was named `"Silver SheetRequirements"`, with a space, so it never ran.

**Wood Cart:** back as object type **3017**, with its harnessed-cart datablock **707**. Its old id 3016 belongs
to LogCart, and 702 is Knool-Pack's. Both new ids are unused across vanilla and the LiF-x mods. It is movable,
so `carryImages.cs` now declares 41 images.

**Tools:** equip entries for the Health Book (2517), Metal Scissors (2536) and Metal Stamp (2537), so they can
be used.

**Messages 5201–5207** are shipped to clients (`transforms/cm_messages.xdt.xml`). Without them, the Server Rules
button and the heraldry symbol names were blank. An operator's own text on those ids is replaced.

**Heraldry** images are copied from the folder the pack actually ships.

**Server rules:** the rules command reads `server_rules.txt` at the server root first, then the shipped file.
Operators keep their rules there, and reinstalling the mod no longer resets them.

**Checked:** the transforms reproduce `data/cm_objects.xml` exactly (577 objects) and `data/skill_types.xml`
in all 322 abilities (except the existing requirement-order difference in ability 97);
`tools/check_data_ids.py` passes; `carryImages.cs` is current.

## Existing servers

What is known:

- Every version of the JorvikModv2 script in this repository's history registers the ids in the
  "New id" column; none uses 2401–2419. A world that ran this pack therefore stores placed JorvikModv2
  objects under the new ids already. 2.2.0 moves their **definitions** to the ids those objects already
  use, and removes the second (JorvikModv2) definition that shadowed JorvikMod objects at 2401–2413.
- This has **not** been verified on a live world. How the game resolved the duplicate definitions
  before (which of the two it used) was not tested.

What an operator should do before upgrading a world that ran an earlier version:

1. Back up the world database and the server's `data/` folder.
2. Count placed objects per type for the affected ids and keep the numbers, for example in the world
   database: `SELECT ObjectTypeID, COUNT(*) FROM unmovable_objects WHERE ObjectTypeID BETWEEN 2400 AND 2569
   OR ObjectTypeID = 3016 GROUP BY ObjectTypeID;` and the same for `movable_objects`. Table names can
   differ by build, so check yours.
3. After upgrading, start the server, compare the counts, and look at a few objects of the moved types
   (bridges, flags, modular walls and floors) in game.
4. A world that ran the **standalone** JorvikMod or JorvikModv2 rather than this pack is a different case:
   those packs are incompatible with each other and with this one. Do not switch such a world to this pack
   without checking which ids its placed objects use.

## 2.5.2: gaps that made the pack worse than the standalone mods

- **Wood Cart back, as 3017.** 2.4.0 removed JorvikModv2's Wood Cart (3016) because 3016 is LogCart's.
  It is back under **3017**, next to its old id; no LiF-x mod registers or declares 3017 (checked across
  every repository's scripts and manifests; reserve it on the lifxmod id list). Same registration, recipe (Carpentry 90),
  materials, models and icons as JorvikModv2's 3016, plus its ability-list tokens (Harness, Unharness,
  Look in Inventory, Put in / Pull from Cart, Get On, Lift, Rename). The harnessed shape is
  `AttachedShapeData(HarnessedWoodHorseCart)` with **id 707** (702 is Knool-Pack's now) and
  `objectTypeId = 3017`; without it a client draws only the horse and cannot target the cart.
  `carryImages.cs` regenerated (41 images).
- **Tools can be equipped.** `cm_equipTypes` entries for the Health Book (2517), Metal Scissors (2536)
  and Metal Stamp (2537), as JorvikModv2 ships them. Without them the "Metal Tools and Coins" ability,
  which wants 2536/2537 in hand, could not be used.
- **Silver Sheet has materials.** Its recipe callback was registered as `"Silver SheetRequirements"`
  (with a space); the function is `SilverSheetRequirements`, so the materials were never inserted
  (server log: `Can't call the function: Silver SheetRequirements`).
- **Client strings 5201-5207.** The heraldry symbol names (65-70) and the "Server Rules" button label
  live in `cm_messages.xml`, which the pack never shipped; clients showed blank labels. Now a
  `cm_messages` data patch (Remove-then-Insert, so exactly one copy).
- **Heraldry symbols reach the game.** The pack ships them at `yolauncher/modpack/Heraldry`, but
  `cmod.cs` copied from `yolauncher/modpack/mods/Jorvik2/art/Textures/Heraldry`, so symbols 65-70 were
  blank tiles. It now copies from where they are (old path as fallback).
- **Operators' server rules survive updates.** The rules window reads `server_rules.txt` at the server
  root if it exists, else this pack's default. The pack's own file is part of its overlay and was reset
  on every reinstall.
- **Statues.** Their recipes are General actions (62) recipes at level 0 with parent 1637 and
  `IsPremium = 1`, exactly like vanilla's premium decorations (altars, belfries, trophies), which vanilla
  builds with "Premium Decorations" (ability 338, row 62, no object list). They should therefore be
  buildable through 338 without any new ability; this still needs confirming in a client.
- **Recipes get their materials before the game loads recipes.** Every recipe used to be inserted with
  `dbi.Select(... "INSERT ... RETURNING ID")` and its materials added from the select callback. On a
  test server 40 of the pack's recipes (statues, piers, Wood Cart, Sanctum, kits, sheets, tools) had their
  materials inserted **after** `CmRecipesManager::_loadRecipesSql()` had loaded the recipes, so in game
  they had none. All 100 recipes are now queued as plain updates: the recipe row, then its materials,
  which find it by result type (`(SELECT MAX(ID) FROM recipe WHERE ResultObjectTypeID = …)`). The DB queue
  is first-in first-out, so the materials are in place when the game loads recipes (measured: 0 recipe
  inserts after the load, 0 mod recipes without materials). The old `…Requirements` callbacks are no
  longer called and can be deleted in a follow-up.

## 2.5.3: materials survive Rampart's composer

2.5.2 pointed each material at its recipe with `(SELECT MAX(ID) FROM recipe WHERE ResultObjectTypeID = …)`.
The game's database runs that fine, but Rampart's composer models only `(SELECT MAX(col) FROM table)` (the
LiFx framework's own form), so on a server Rampart composes, all 100 recipes came out without materials in
the exported recipe_requirement.xml that players' clients receive. 2.5.3 uses the framework's form. The
recipe and its materials are queued back to back from one function, so the newest recipe is always the one
just inserted.
