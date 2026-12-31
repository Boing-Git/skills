---
name: pixel-car-game
description: Jot's recipe for a 3D game that reads as pixel art, built around cars, repairs, drifting and weather. Covers the pixel pipeline (low resolution, per-weather palettes, dithering, outlines) over real lighting (PBR, shadows, image-based and volumetric light), drift physics with tested numbers, snow, rain and slope-masked terrain, GPU instancing and particles, Sculta and procedural models with bevels, booleans and edge wear, rigs with inverse kinematics and secondary motion, steering wheel, gamepad and touch input, faults that change handling, and jobs that combine into long play time. Use it when building, changing or planning Jot's car game, or any game that needs a pixel-art look on 3D, drifting, a drivable car, weather, breakable car parts, wheel support, or a story told through objects, even if only one of these is asked for.
---

# Pixel car game

A small 3D game that looks hand-pixelled, drives like it means it, and tells its story through what people leave in their cars. Everything here was built and tested in a working Three.js prototype; the numbers are the ones that survived.

## The rules that matter most

1. **Light it properly, then pixelate.** Do real lighting in high dynamic range and quantise only the final picture. Pixelating flat-lit models looks cheap.
2. **Spend effort on shapes, not textures.** At 216 pixels tall, silhouettes, bevels and strong shadows show. Fine texture and small displacement do not.
3. **A repair must be felt.** If a fault doesn't change how the car drives, sounds or looks, cut it.
4. **The object tells the story first.** People only confirm it.
5. **Prove the car is finishable with a robot driver** before drawing anything. Rerun it after every handling change.
6. **Faces and clues need close-ups.** At driving distance nobody can read an eye or find a boot.

## Which file to read

| Job | Read |
| --- | --- |
| The look: pixels, palettes, light, fog, snow, particles, performance | `references/rendering.md` |
| Handling, drifting, grip, faults, wheels and other controls | `references/driving.md` |
| Cars, props, people, rigs, motion, camera shots | `references/models-and-motion.md` |
| Story, jobs, repairs, combinations, pacing | `references/story-and-jobs.md` |

`scripts/palette.py` picks a palette from real frames of the game.

## Order of work

1. **Drive it blind.** Track, physics and robot driver in plain code, no graphics. Every lap finishes, in every weather, with every fault.
2. **One place, one car.** The garage and the car in the final pixel look. Check it at phone size as well as desktop.
3. **One full job.** Arrive, inspect, repair, find something, choose, drive, hand over. Play it start to finish before adding a second.
4. **All the weathers**, then a palette for each, taken from real frames that include faces.
5. **More jobs from the same parts.** New faults and looks before new models.
6. **Test every control for real:** keys, multi-touch, gamepad, and a wheel (a fake one will do for the code path; force feedback needs a real one).

## What to use, and when

| Technique | Verdict | Why |
| --- | --- | --- |
| PBR materials, shadow mapping, image-based lighting | Always | They make the pixels look rich |
| GPU instancing | Always | 600 trees in three draw calls |
| Slope masking | Always | Cheap, and it makes every weather believable |
| GPU particles | Always | Snow and rain cost almost nothing |
| Volumetric light by ray marching | Yes, for headlight beams only | Twelve steps are enough at this size. Solve lamp halos with a formula instead |
| Displacement | Terrain and yard snow | Tyre ruts can be drawn as marks; true deformation is for close-up shots |
| Procedural destruction | Small things | Poles and snowmen that burst are fun. Fracturing a car is a lot of work that doesn't show |
| Bevels and booleans | Always | Bevels catch the light, cut arches and windows give the silhouette |
| Edge wear | Yes | One extra attribute, and cars stop looking new |
| IK, anticipation, secondary motion | Yes | They are what makes it feel alive |
| Atmospheric perspective | Always | Depth, for the price of fog and three painted ridges |

## Before calling it done

- Every lap finishes with every fault, in every weather.
- The whole first job plays through on a 390 px wide phone with no errors, and every marker can be tapped.
- Numbers are readable in the pixel font. Check 2, 5, 6 and 8 side by side; some pixel fonts make them identical.
- Sad looks sad: brows and eyelids, checked in a real frame.
- Reduced motion turns off camera shake and typewriter text.
- Say plainly what wasn't tested, such as a real wheel or a real phone's frame rate.

Good company: `game-expert` for levels, HUD and rewards, `lively-ux` for motion in menus.
