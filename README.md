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
- UI updates:
    - Turn order shown on left, stats and abilities shown on right
    - Some sort of message animation plays at the start and end of combat
- Skill: Basic skills that go on cooldown, no resource cost?
    - Basic abilities with animations

**Explore Mode**
- Allow creatures to halfway intersect with walls directly above them to give impression of 3 dimensions
- Account for creature sprite size for collisions, as sprites can have blank space on the sides that should not cause a collision
    - Probably easiest to do a range of sizes for creatures, not strictly the same size as each tile and each other
- *Stretch Goal*: Mouse click to walk breaks each tile into 4 sub-tiles for smoother movement, rather than pathing along the grid

**Potential Ideas**
- Make Camp: When no enemies are around, make camp in the current location. Add shaders to make it seem nighttime and cozy, can cook food, craft items, talk to companions, refresh more powerful skills
- Armor: Stat like DOS2, when depleted status effects are 100% effective, otherwise immune. Maybe it regenerates on some enemies after recovering from hard CC to prevent stun-lock?
- Investigate using 32x32 sprites instead, 16x16 is fairly limiting

**Small Things**
- Incremental movement: AP/Movement counts down each space of movement, instead of all at once. Also should be able to cancel movement before you have reached the goal
- Floating damage numbers
- Projectile collisions, currently they fly towards your target no matter what is in the way
- Refactor creature details boxes. Right click other non-party creatures to display a limited details box. Only show party details boxes on the side during combat

**Cleanup**
- Make our colour constants fit the DawnBringer palette
- Debug logging
- Coordinates as tuples rather than two individual values, explode them as necessary
- Change combat Movement Queues and Attack Queues to Actions
- Fix filename consistency... why did I make some camelCase and some snake_case?

### Credits
- [Tiled Map Editor](https://www.mapeditor.org/)
- [DawnLike Tileset by DragonDePlatino and DawnBringer](https://opengameart.org/content/dawnlike-16x16-universal-rogue-like-tileset-v181)
- [BoldPixels Font by Yūki](https://yukipixels.itch.io/boldpixels)
- [1-bit Pixel Icons by Nikoichu](https://nikoichu.itch.io/pixel-icons)
