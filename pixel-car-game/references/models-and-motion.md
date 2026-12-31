# Models and motion

## Cars in Sculta

[Sculta](https://github.com/wrong-nebula/sculta) turns a text file into a watertight model. It suits cars, tools and furniture. It doesn't suit faces or cloth.

- **Body:** a side profile, extruded, bevelled, then cut. Cut the wheel arches, windows, door gaps and light recesses as real holes.
- **Cabin:** a loft that narrows towards the roof, with a smaller loft cut out of it, then the windows.
- **Bevel every edge** by 1–3 cm. Bevels are what catch the light at low resolution.
- **Keep parts separate and named:** lamps, rack, spoiler, scoop, flaps. Switching them on and off with a new paint colour turns one car into eight.
- **Lamps and bars:** keep the headlights outside any bar in front of them, and check from low three-quarter angles, not only head on.
- Model the underside. Worm's-eye shots and jumps show it.
- Axes: Sculta is z-up and exports y-up. A wheel's axle needs laying on its side.

Check the licence before shipping any of Sculta's own code: the npm package and the GitHub page have disagreed (MIT and GPL-3.0).

## Edge wear

Bevels are made of very thin triangles. For each triangle, area divided by its longest side gives its thickness; under 19 mm, mark it as an edge. In the shader, multiply that mark by two sizes of noise and mix towards bare metal. Add chips and road salt low on the body. Full strength on paint, about a third on plastic.

## Procedural extras

- **Snow caps:** a box whose top rounds off near the edges, with noise on top and a ragged lower lip.
- **Trees:** six layers of cones, each with a slightly smaller snow cone on top.
- Build a small set of helpers (rounded box, cylinder, sphere, ring, tube along points, tapered limb, lathe) and make everything from those. Low segment counts are fine; at this size nobody sees them.

## People

- Head, brows, eyelids, pupils and mouth stay separate pieces. Everything else can be merged.
- **Eyelids carry the emotion.** Calm: lids a fifth down. Sad: two fifths down, inner brows up. Glad: a third down, brows up, mouth curved. Wide-open eyes always read as shock.
- Blink every 1.6 to 4.6 seconds, breathe, and let the eyes wander now and then.
- Skin fully rough with weak reflections, or it goes metallic in the palette.
- Shoot conversations as close-ups from about 1.15 m, slightly off to one side. Check nothing in the background grows out of their head.

## Rigging and motion

- **Two-bone IK** for every arm: shoulder, target, and a point that says where the elbow goes. Drivers' hands follow the wheel rim; standing people rest hands on hips, or wave.
- **Springs for the body:** pitch from acceleration, roll from cornering, a little road buzz. Stiffness 130–170, damping 8–9. A bad shock absorber is just less damping.
- **Anticipation:** squat before launching, dip before waving. About .3 to .4 s.
- **Secondary motion:** luggage on its own spring, an antenna as a chain of nine points. Carry the chain along with the car and let only the *change* in motion bend it, or it streams out flat at speed.
- People step at 12 fps in cutscenes if you want the sprite feel. Driving always runs at full rate.

## Camera

- **Worm's eye:** 20–30 cm off the ground, looking up, wide lens. The title shot and any car you want to look heroic.
- **Chase:** 6 m back, 2.1 m up, following the direction of **travel** more than the nose (62% of the slide angle), so a drift shows the car's side.
- Set the lens by the width it must fit, then work out the height from the screen shape. That one rule makes the same shots work on phones.
- Portrait phones: move back to 7.6 m, up to 2.9 m, and aim lower, so the car sits above the thumbs.
