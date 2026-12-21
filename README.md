## DAWNLIKE RPG (WIP)
Party-based RPG.

Exploration consists of real-time wandering, while your party follows behind you.

Combat consists of turn-based tile-based encounter.

No AI was used in the making of this toy.

### TODO LIST
**Milestones**
- Zone event triggers
    - Walking near an enemy triggers combat
- NPC AI
    - Combat AI
    - Patrolling NPC enemies
- Mouse controls
- Level editor
    - Investigate using Tiled for this rather than writing our own
- Combat Overhaul
- Field of view & memory of what has been seen
- Everything else

**Explore Mode**
- Allow creatures to halfway intersect with walls directly above them to give impression of 3 dimensions
- Account for creature sprite size for collisions, as sprites can have blank space on the sides that should not cause a collision
    - Probably easiest to do a range of sizes for creatures, not strictly the same size as each tile and each other
- Mouse click to walk

**Combat Mode**
- Combat ends when all enemies are dead

**Cleanup**
- Make our colour constants fit the DawnBringer palette
- Debug logging

### Credits
- [Tiled Map Editor](https://www.mapeditor.org/)
- [DawnLike Tileset by DragonDePlatino and DawnBringer](https://opengameart.org/content/dawnlike-16x16-universal-rogue-like-tileset-v181)
- [BoldPixels Font by Yūki](https://yukipixels.itch.io/boldpixels)
