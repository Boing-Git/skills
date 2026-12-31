# Driving: drifts that are easy to start and hard to ruin

## The model

Two axles, real slip angles, fixed steps at **120 Hz**. Work in accelerations, so mass drops out.

- Front slip: `atan2(v - a*r, |u|) + steer`. Rear slip: `atan2(v + b*r, |u|)`. (`u` forward, `v` sideways, `r` yaw rate.)
- Side force: `grip * load * sin(1.45 * atan((5.2 + 4 * grip) * slip))`. It peaks, then falls away gently, which is what makes a slide controllable.
- **Friction circle:** drive or brake force used up at the rear leaves less for cornering. Keep at least a third, or the car snaps.
- **Rear-wheel drive.** Power past the limit spins the wheels and loosens the tail.
- **Handbrake:** rear drag at 75% of grip, and rear side force down by 62%.
- Below about 4 m/s, blend to a car that simply rolls where it points. Slip angles are noise at walking pace.

| Setting | Value |
| --- | --- |
| Wheelbase | 2.52 m |
| Top acceleration | 6.4 m/s², falling as 74 / speed |
| Steering lock | .62 rad, divided by (1 + speed × .028) |
| Steering speed | 4.2 rad/s |
| Rear grip over front | 1.12 to 1.05, so it's stable until provoked |

**Assists that make it feel good:** turn the front wheels into the slide by 62% of the slide angle, and damp the yaw only once the slide passes about 30°. The first makes drifts holdable, the second stops spins. Without them, touch players spin on every bend.

**Rails** cancel the speed into the wall, keep the speed along it, and nudge the nose back to the road. Never stop the car dead.

## Grip

| Golden | Fog | Night | Rain | Snow | Storm |
| --- | --- | --- | --- | --- | --- |
| 1.02 | .84 | .80 | .74 | .60 | .55 |

Tightest bend about 15 m radius, road 7.8 m wide, one lap about 800 m: 55 seconds in the dry, 70–80 in snow.

## The robot driver

Aim at a point `5 m + .62 × speed` ahead. Limit speed to `sqrt(.72 × grip × 9.8 / curvature)`. Brake above it. For a drift run, use .95 and pull the handbrake for .35 s on entry to a bend.

Run it without graphics for every weather and every fault, and fail the build if a lap doesn't finish. Watch three numbers: rail hits, largest slide, longest drift. Good values: 0–1 hits, 35–45°, 3–5 s.

## Faults

A fault is a name, a place on the car, a line about what you see, a line about what you feel, a repair, and **one change to a number**:

| Fault | Change |
| --- | --- |
| Bent alignment | constant steer of .075 rad |
| Bald tyres | grip × .78 |
| Tired shocks | damping × .28, grip × .95 |
| Worn pads | braking × .45 |
| Slack handbrake | handbrake × .25 |
| Fouled plugs | engine cuts out in short bursts |
| Coolant leak | power fades up to 60% as it heats |
| Worn diff | traction × .68 |
| Weak battery | headlights × .45, worse off the throttle |
| Dead headlight | headlights × .5 |
| Dead wipers | the screen slowly fills with muck |
| Loose exhaust | power × .86, and loud |

New faults should touch a number that nothing else does, or combine with one: a weak battery matters more at night, bald tyres more in rain.

## Controls

Turn everything into four numbers: steer, gas, brake, handbrake.

- **Touch:** drag anywhere on the lower left to steer. Go, Drift and Brake on the right. **Drift also holds the gas**, because one thumb can't press both.
- **Gamepad:** triggers and left stick, dead zone .12, response curve 1.5.
- **Wheel:** recognise it by name (Logitech, Thrustmaster, Fanatec, Moza and so on), but axes differ between models. Always offer a setup that asks for a right turn, the throttle, the brake and a button, and takes whichever axis moved most. Save it per device.
- **Force feedback:** browsers only offer rumble. Real wheel forces need a desktop build using SDL3 haptics.
- Restart from the middle of the road after two seconds stuck, or on R.
