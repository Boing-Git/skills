# Rendering: 3D that reads as pixel art

Numbers come from a Three.js build (WebGL 2). The ideas carry over to Unity URP and Godot.

## The pipeline

1. Render the scene at **twice** the pixel-art size into a half-float target with a depth texture. No tone mapping yet.
2. One full-screen shader does everything else, in this order: volumetric light, average 2×2, tone map, saturation, wiper dirt, outlines, dither, palette.
3. Draw to a canvas at pixel-art size and scale it by a **whole number**, with smoothing off.

**Size:** 216 pixels along the short side of the screen. `scale = round(short side in device pixels / 216)`. This works for portrait phones as well as wide screens. Menus and text are drawn at full resolution on top.

| Step | Setting |
| --- | --- |
| Tone map | ACES, exposure 1.0–1.2 |
| Saturation | × 1.22, then contrast × 1.08 |
| Dither | 4×4 Bayer, fixed to the screen. Strength .022 on objects, .052 in the sky |
| Palette | 40 colours per weather, matched in OKLab |

### Palette lookup

Matching against 40 colours per pixel is slow. Build a 32×32×32 table once per weather, store it as a 1024×32 texture with nearest filtering, and look the colour up.

Pick colours from **real frames** with `scripts/palette.py`: k-means in OKLab, weighted towards saturated colours so small bright things survive. Include garage, road and **face** close-ups. Without faces, skin turns grey and lilac.

### Outlines without a second pass

`1/z` is linear in screen space across a flat surface. So take the depth of the left and right neighbours, and compare:

```glsl
float bend = -(iz(left) + iz(right) - 2.0 * iz(centre)) / iz(centre);  // same for up and down, keep the larger
if (bend > 0.09 + z * 0.012) colour = mix(ink, colour, 0.2);            // silhouette
else if (bend > 0.028 + z * 0.004) colour *= 0.8;                       // crease
```

Flat ground gives zero however shallow the angle, so the road never fills with false lines, which plain depth differences do. Stop outlining beyond about 45 m.

## Light

- **Sun:** one directional light with shadows, 2048 map, about 30 m either side of the car while driving and 12 m in the garage. Snap the target to whole shadow texels or edges crawl.
- **Garage lamps:** three point lights without shadows. Set them to zero when away; adding or removing a light recompiles shaders and stutters.
- **Image-based light:** make one environment map per weather from the sky plus a ground disc. Strength .4, more when wet.
- **Headlights:** one spot light for the road, and the beams in the air are ray-marched: 12 steps, at most 34 m, with the start of each ray offset by the dither pattern so the steps vanish into it.
- **Lamp halos:** don't march them. Light scattered from a point along a ray has an exact answer: `(atan((dist+b)/c) - atan(b/c)) / c`.
- **Atmospheric perspective:** distance fog tinted to the horizon, and three rings of ridges, each mixed further towards the fog colour (.36, .6, .82). Move them with 80% of the camera's motion.

## Weather

One table row per mood; nothing is simulated. Each row holds: five sky colours, fog colour and range, sun colour, strength and direction, sky and ground light, snow 0–1, wet 0–1, light in the air, lamp strength, precipitation, wind, exposure.

| Preset | Fog range (m) | Snow | Wet | Light in the air |
| --- | --- | --- | --- | --- |
| Golden hour | 60–420 | .52 | 0 | .35 |
| Rain | 22–210 | .14 | 1 | .8 |
| Clear night | 40–330 | .82 | 0 | .55 |
| Fog | 5–62 | .5 | .45 | 1.5 |
| Snowstorm | 8–88 | 1 | 0 | 1.2 |
| Snow at dusk | 30–260 | 1 | 0 | .6 |

- **Slope masking:** `snow = smoothstep(0, .16, up - (1.04 - amount * .46) + noise)`, where `up` is the normal's y. Rock shows on steep ground, grass on shallow ground when there's little snow.
- **Road:** the same amount, minus two wandering ruts, plus the shoulders. Wet lowers roughness to .12 and darkens the tar; puddles come from low-frequency noise.
- **Trees:** the snow on them is its own material, so its colour fades to pine green in the rain.

## Particles

- **Snow and rain:** 2,600 points whose positions wrap around the camera in the vertex shader: `w = corner + mod(start + velocity * time - corner, box)`. No work on the processor. Hide any inside the garage roof.
- **Spray and smoke:** a pool of 240 soft points, thrown from the back wheels in proportion to slip.
- **Tyre marks:** a ring buffer of 1,100 flat quads. Start a new strip when a wheel jumps.
- **Things that break:** hide the instance, throw 5–26 chunks from an instanced pool with the car's velocity, bounce once, shrink away. Put everything back for the next job.

## Speed

- Merge everything static by material. The garage goes from hundreds of draw calls to about 25.
- Instanced trees, posts, rocks and poles.
- If 90 frames average slower than 40 fps, drop to one sample per pixel, then halve the shadow map.
- The whole scene is about 290 draw calls and 480,000 triangles, shadows included.
