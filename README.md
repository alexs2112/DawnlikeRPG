## DAWNLIKE RPG (WIP)
Party-based RPG.

Exploration consists of real-time wandering, while your party follows behind you.

Combat consists of turn-based tile-based encounter.

No AI was used in the making of this toy.

### TODO LIST
- Decouple screen view with map and player coordinates
- Allow creatures to halfway intersect with walls directly above them to give impression of 3 dimensions
- Account for creature sprite size for collisions, as sprites can have blank space on the sides that should not cause a collision
    - Probably easiest to do a range of sizes for creatures, not strictly the same size as each tile and each other
- Level editor
    - Investigate using Tiled for this rather than writing our own
- Everything else
