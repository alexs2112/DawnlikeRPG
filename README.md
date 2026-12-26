## DAWNLIKE RPG (WIP)
Party-based RPG.

Exploration consists of real-time wandering, while your party follows behind you.

Combat consists of turn-based tile-based encounter.

No AI was used in the making of this toy.

### TODO LIST
**Milestones**
- Mouse controls
- Combat Overhaul
- Field of view & memory of what has been seen
- Everything else

**Explore Mode**
- Allow creatures to halfway intersect with walls directly above them to give impression of 3 dimensions
- Account for creature sprite size for collisions, as sprites can have blank space on the sides that should not cause a collision
    - Probably easiest to do a range of sizes for creatures, not strictly the same size as each tile and each other
- *Stretch Goal*: Mouse click to walk breaks each tile into 4 sub-tiles for smoother movement, rather than pathing along the grid

**Cleanup**
- Make our colour constants fit the DawnBringer palette
- Debug logging
- Coordinates as tuples rather than two individual values, explode them as necessary

### Credits
- [Tiled Map Editor](https://www.mapeditor.org/)
- [DawnLike Tileset by DragonDePlatino and DawnBringer](https://opengameart.org/content/dawnlike-16x16-universal-rogue-like-tileset-v181)
- [BoldPixels Font by Yūki](https://yukipixels.itch.io/boldpixels)
