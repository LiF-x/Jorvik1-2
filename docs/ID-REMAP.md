# Object-id remap (2.2.0)

## What changed

The JorvikModv2 script in this pack registers its objects under the ids in the
"Script id" column below (for example "Flag PvP" = 2452). Up to 2.1.0,
`data/cm_objects.xml` still defined those objects under older ids. As a result:

- ids 2401–2413 each had **two** definitions in `cm_objects.xml`: the JorvikMod object the script registers
  under that id, and a JorvikModv2 object (for example 2401 "Wooden Bridge" and "Flag PvP");
- 18 JorvikModv2 objects had their definition under an id the script does not register them under.

2.2.0 moves those 18 definitions to the ids the scripts register. JorvikMod keeps 2400–2413 unchanged.
Nothing else in the shipped data references the moved ids: `skill_types.xml` refers to 2404, 2409
and 2410, which are JorvikMod objects and keep their ids.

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

## Not changed: needs the authors

- **2519 "Horse cart"**: defined in `cm_objects.xml`, but no script registers 2519. The script's cart
  is 3016 "Wood Cart", which has its own entry ("Horse cart LOG/wood"). Left as it was.
- **No `cm_objects.xml` entry**: 2403 "Small wooden shed" and 2407 "Wooden Barricade" (JorvikMod),
  2501 "Wall Torch" and 2503 "Small Candle" (JorvikModv2, parent 1902). The category ids (2473, 2480)
  and the inventory items (books, kits, sheets, blanks, scissors, stamp) are not placed in the world
  and do not need an entry.
- `skill_types.xml` in this pack does not carry several ability additions that the standalone
  JorvikModv2 makes for its modular pieces and carts. Not changed here.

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
