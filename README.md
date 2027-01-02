## DAWNLIKE RPG (WIP)
Party-based RPG.

Exploration consists of real-time wandering, while your party follows behind you.

Combat consists of turn-based tile-based encounter.

No AI was used in the making of this toy.

### TODO LIST
**Milestones**
- NPC Dialogue
- Transition between zone tiles in a larger map
- Field of view & memory of what has been seen (store this as a binary string per area)
- Everything else

**Dialogue**
- Using ink/inky for writing dialogue trees
- Both mouse and number keys for selecting choices
- Dialogue can be triggered by clicking NPCs/Entities (signs) or can be triggered by walking over an event
- Allow dialogue to be triggered in combat, essentially pausing combat until it is resolved.

**Potential Ideas**
- Make Camp: When no enemies are around, make camp in the current location. Add shaders to make it seem nighttime and cozy, can cook food, craft items, talk to companions, refresh more powerful skills
- Armor: Stat like DOS2, when depleted status effects are 100% effective, otherwise immune. Maybe it regenerates on some enemies after recovering from hard CC to prevent stun-lock?
- Character portraits in dialogue
- The little high-pitched rapid-fire beeping noises when dialogue is being spoken
- Better smooth movement handling: Creatures intersect with walls above them to give illusion of 3D, give tighter collision maps as sprites do not fill a full 16x16 rect and look like you are colliding with air
- *Stretch Goal*: Mouse click to walk breaks each tile into 4 sub-tiles for smoother movement, rather than pathing along the grid
- Show speech bubbles or something over an NPC head when they have something important to say

**Small Things**
- Incremental movement: AP/Movement counts down each space of movement, instead of all at once. Also should be able to cancel movement before you have reached the goal
- Floating damage numbers
- Projectile collisions, currently they fly towards your target no matter what is in the way
- Refactor creature details boxes. Right click other non-party creatures to display a limited details box. Only show party details boxes on the side during combat
- Animate the start and stop of combat (message animation at the start, left and right bars should slide in from off screen rather than appear)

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
- [Ink narrative scripting](https://www.inklestudios.com/ink/)
