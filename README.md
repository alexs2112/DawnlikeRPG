## DAWNLIKE RPG (WIP)
Party-based RPG.

Exploration consists of real-time wandering, while your party follows behind you.

Combat consists of turn-based tile-based encounter.

No AI was used in the making of this toy.

### TODO LIST
**Milestones**
- Combat Overhaul
- Field of view & memory of what has been seen (store this as a binary string per area)
- Everything else

**Combat**
- Actions: Move, Attack, Skill
- Movement: Use AP to gain several movement points (1 AP ~ 3 tiles)
- Attack: Weapon attack an enemy in range
- AI: For now, basic AI (run directly at player, attack them if able)
- Skill: Basic skills that go on cooldown, no resource cost?
    - Basic abilities with animations
    - Special skills that can only be refreshed on rest?
- UI updates:
    - Turn order shown on left, stats and abilities shown on right
    - Show small sword or something over an enemy to indicate attacking them
    - Floating damage numbers and healthbars showing under creatures
    - Bump-attack animations
    - Some sort of message animation plays at the start of combat

**Explore Mode**
- Allow creatures to halfway intersect with walls directly above them to give impression of 3 dimensions
- Account for creature sprite size for collisions, as sprites can have blank space on the sides that should not cause a collision
    - Probably easiest to do a range of sizes for creatures, not strictly the same size as each tile and each other
- *Stretch Goal*: Mouse click to walk breaks each tile into 4 sub-tiles for smoother movement, rather than pathing along the grid

**Potential Ideas**
- Make Camp: When no enemies are around, make camp in the current location. Add shaders to make it seem nighttime and cozy, can cook food, craft items, talk to companions
- Armor: Stat like DOS2, when depleted status effects are 100% effective, otherwise immune. Maybe it regenerates on some enemies after recovering from hard CC to prevent stun-lock?

**Small Things**
- Incremental movement: AP/Movement counts down each space of movement, instead of all at once. Also should be able to cancel movement before you have reached the goal

**Cleanup**
- Make our colour constants fit the DawnBringer palette
- Debug logging
- Coordinates as tuples rather than two individual values, explode them as necessary

### Credits
- [Tiled Map Editor](https://www.mapeditor.org/)
- [DawnLike Tileset by DragonDePlatino and DawnBringer](https://opengameart.org/content/dawnlike-16x16-universal-rogue-like-tileset-v181)
- [BoldPixels Font by Yūki](https://yukipixels.itch.io/boldpixels)
- [1-bit Pixel Icons by Nikoichu](https://nikoichu.itch.io/pixel-icons)
