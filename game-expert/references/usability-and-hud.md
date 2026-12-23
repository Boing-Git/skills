# Usability pillars, HUD and menu craft

## The 7 usability pillars (Hodent, *The Gamer's Brain*)

Players have limited perception, attention and memory. Each pillar compensates for one of those limits.

1. **Signs & feedback**: Every interactive thing looks interactive; every action gets a response. Questions: Does the player know what they can touch? Does each press/hit/pickup produce visual + audio feedback? Are states (hover, pressed, disabled, cooldown, locked) distinguishable?
2. **Clarity**: Signs are legible and unambiguous. Text contrast, icon readability at actual size, visual hierarchy (one focal point per screen), no clutter in the centre of action. Test icons at real size on the real device, not in a design tool at 400%.
3. **Form follows function**: An element's look tells you what it does. Dangerous things look dangerous, collectibles look collectible, buttons look pressable, decoration doesn't look like a button. Reuse genre conventions unless you have a reason not to.
4. **Consistency**: Same colour/shape/sound means the same thing everywhere in the game and, where possible, matches genre conventions (red = damage/danger, green = good/heal, gold = reward/rare). Confirm/back on the same keys/buttons on every screen. The pause menu should share components and order with the main menu.
5. **Minimum workload**: Reduce both cognitive load (things to remember, text to read, choices at once) and physical load (taps, button holds, travel distance). Teach one thing at a time. Don't make players memorise what the UI could show.
6. **Error prevention & recovery**: Make destructive actions hard to trigger by accident (spacing, confirm on irreversible actions only), and make recovery cheap: quick restart, undo where possible, checkpoints. Separate menu confirm/cancel from in-game action buttons so a frantic tap doesn't skip a results screen.
7. **Flexibility & accessibility**: Settings for volume (separate music/SFX), text size, colour-blind safe palettes, remapping, reduced motion. See `touch-and-accessibility.md`.

## HUD design

**Four kinds of game UI** (two axes: is it in the story world? is it in the 3D/game space?):
- *Non-diegetic*: classic overlay (score, timer). Most legible; best when clarity beats immersion.
- *Diegetic*: exists in the world (a health bar on the character's back, a watch on the wrist). Immersive but harder to read under pressure.
- *Spatial*: placed in the game space but not part of the fiction (outlines, floating markers, waypoints). Great for "where is the thing".
- *Meta*: fiction-aware effects on the screen plane (red vignette on damage, rumble).

Mix them: put location info in spatial UI, state/urgency in meta effects, and only what the player checks deliberately in the overlay HUD.

**HUD rules of thumb**
- **Show as little as possible.** Every element earns its pixels. Hide things that aren't relevant right now (contextual HUD). Ask of each element: does the player need this *this second*?
- **Essential temporary info goes in the eye-line**, near the action, not in a corner. Corners are for things the player glances at deliberately.
- **Respect safe areas** (notches, rounded corners, TV overscan, home indicators). On web, use `env(safe-area-inset-*)`.
- **Rank by priority**: one primary readout (the thing that decides win/lose), then secondary. Size and contrast should follow that ranking.
- **Animate changes, not constants.** A number that ticks up, pulses or flashes on change draws the eye exactly when it matters; a constantly animated element is noise.
- **Timers and danger**: change colour/pulse/sound as time runs low (e.g. last 10 s), but never by colour alone.
- **Legibility over busy backgrounds**: text shadow/outline, a translucent backing plate, or a solid panel. Check against the brightest and darkest game scenes, not a mockup background.
- **Numbers**: use tabular (monospaced) digits for anything that changes, so it doesn't jitter.

## Words: three per container

Players don't read; they glance. So every container says its thing in **three words or fewer**: a button ("Play level 12"), a box head ("Time"), a toast ("Run restored"), a dialog title ("Out of energy"). A dialog with three parts gives each part three words, and the dialog itself (its title) three more; it never adds a paragraph to explain itself. If it needs more, the picture, icon or number should be saying it instead (an hourglass and "0:34" beat "You solved it in 34 seconds").

- **The one exception is the mascot's moment.** Where the mascot's job is to motivate (the results screen: Duolingo's owl, aMAZEd's Pip), it may say **two short sentences**: a cheer and a line in its own voice ("Perfect route! I couldn't have done it better."). Nowhere else.
- **Count it on the screenshot**, not in the code: every visible run of text in a container, numbers excluded. Over three words is a finding (Sev 2 Clarity) with the three-word rewrite as its fix.
- **Cut, don't shrink.** A long label in small type is still a long label. Drop the explanation, keep the verb and the object ("Refill energy", not "Tap here to refill your energy now").

## Buttons: depth and glare say "tap me"

A button reads as pressable when it looks like an object: **a drop shadow or a darker lip under it** (it stands up off the page) and **a glare** (a soft white highlight across its top, like light on a sweet). Make the glare the game's signifier for "you can tap this":

- Everything tappable gets the glare: buttons, level circles, chests, the profile picture, tabs.
- Things you can't tap never get it: read-outs, labels, locked items (a locked level shows its lock, no glare), backgrounds.
- **Drop-down menus are the exception**: the list items inside an open menu are choices, not objects, so they stay flat (a state layer on hover and press is enough).
- Pressed, the button sinks onto its lip (the shadow shrinks) and the glare dims, so the press is felt.
- Check it as a list from a screenshot: every element with a glare (each must act) and every element that acts (each needs the glare unless it's a menu item).

## Level maps: a world, not a form

A level map is where the player chooses to play again, so it should make them want to (Duolingo's path, Candy Crush's saga map):

- **Big, tappable stops** (64 px or more on a phone), each showing in its circle what kind of level it is (an icon), not a number in a small disc with a badge stuck on. Locked stops show a lock, done stops look done, the next one is the brightest thing on the map.
- **Nothing between the stops that isn't saying something.** Decoration that competes with the stops (forests, houses, roads drawn as lines) is clutter; the stops' own layout is the path.
- **One character per phase (world or unit)**, big and doing something goofy that fits that phase (Duolingo's bear licks an ice cream; a character on a scooter for "moving house"). It's the map's personality and a landmark that tells the player which phase they're in. Things still never get faces (no faces on chests, coins or buttons).
- **The phase name is a big banner** at the top, not a small chip; the map doesn't repeat counts the player didn't ask for.

## Menus

- **Get to play fast.** Fewest possible layers between launch and gameplay. The "Play" button is the largest, most prominent element and has default focus.
- **Focus must be obvious** (for keyboard/gamepad), and visible from across the room on TV.
- **Pause** should stop the game instantly, make "Resume" the most prominent/default option, and contain settings (the same settings screen as the main menu). Include restart and quit-to-menu.
- **Settings** reachable before the first game starts. Changes apply live where possible (volume preview).
- **Back always works** and is always in the same place / on the same button.
- **Hover/press feedback on every button**; transitions under ~0.3–0.5 s. Menus that animate slowly feel broken on the 10th visit.
- **Avoid deep nesting** for common actions. If players use it every session, it's at most one level down.
- **Correct input prompts**: show gamepad glyphs to gamepad players and touch hints to touch players. Swap dynamically on last input used.

## Results / game-over screens

This is the most underrated screen for retention: the player is deciding right now whether to play again.
- **Retry is the primary button**, focused by default, one tap. Under 2 seconds from death to playing again for short-session games.
- **Celebrate the win proportionally**: count-up animations, stars/medals popping in sequence with sound, a new-best callout. Don't make players wait through it; let a tap skip/fast-forward.
- **Reframe losses as progress**: "New best distance!", "3 seconds faster than your average", "You found 2 new things". Compare the player to their own past, not just to the world.
- **Show the next goal**: what the next star/medal/unlock needs. That creates an open loop that pulls them into another run.
- **Guard against accidental skips**: ignore input for ~300–500 ms after the screen appears so a held/mashed button doesn't dismiss it.
- **Where the primary button goes depends on the game's shape.** A short-session arcade game retries in place. A game with a level map (Duolingo, saga maps) sends the player back to the map, where the next stop is the brightest thing and one tap away: choosing it is the "play again", and the map shows the progress the win just made. Don't offer both a "next" button and a "map" button: one primary action.
- **The mascot carries the feeling, not the text.** Duolingo's lesson end: full screen, the mascot big in the middle reacting to how it went (and over the top about it), a coloured title, one or two sentences in the mascot's voice, then three stat boxes (head in the box's colour with a label, an icon and a number inside, thick border), and the buttons at the bottom. No XP bar, no footnotes, no "next star at 70%" lines: the boxes are the numbers.
- **Particles match the result.** A great run gets the big burst; an ordinary one a few sparkles; a poor one (well under par, say 20%) none at all. Celebrating every result equally teaches the player the celebration means nothing.
