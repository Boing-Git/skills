# Lessons from redesigns: questions, copy and craft

Three video breakdowns (A/B tests, junior → senior redesigns, the four career levels), boiled down to rules you
can check on a screen. The one idea under all of them: **every element on a screen asks the user a question,
and the screen that wins is the one whose questions are easier and lower-risk to answer.**

## 1. Every element asks a question (three A/B tests)

Before changing a screen, write down the question each element puts in the user's head, then rewrite the element
so the question gets easier, cheaper or safer to answer.

| Test | Screen A asked | Screen B asked (and won) | The move |
|---|---|---|---|
| Paywall | "Is this worth $19 a month?" | "Can I try this for free?" | Lead with the free trial; a reminder before charging (day 5) so trying feels safe (transparency bias); "Start my free trial" instead of "Subscribe"; the step count ("in two taps"); real product visuals instead of decorative art |
| Ride-hailing | "Which of these price ranges will I really pay?" | "Is this price OK?" | One upfront price per option (a range anchors on the top number); arrival time as quick context; a single "cheaper" label; the destination already set (commitment and consistency) |
| Booking | "Is this form worth filling in?" | "Do I want to be there?" | A big photo and sensory words make it a preview, not a listing; day names and a night count instead of dates; the old price crossed out next to the new one (positive anchoring); the total shown upfront; free cancellation before a date (a change of plan costs nothing) |

**Rules**
- **Lighter verbs, fewer steps.** Name the first small step ("Try it free", "Refill in 1 tap"), never the commitment ("Subscribe", "Purchase"). Say how short it is when it's short.
- **One number, decided for them.** Show the one price, time or total the user will actually pay or wait. Ranges, fine print and "from" prices make the user do the work.
- **Lower the risk out loud.** Say what makes it safe: free until a date, a reminder before anything is charged, undo, nothing lost by waiting.
- **Show the real thing.** A real screenshot, the real level, the real reward beats decorative art: it answers "what do I get?".
- **Anchor honestly.** A crossed-out old price or "2 more than yesterday" helps only when it's true.

**Check:** list each element and the question it asks; any question that is hard (needs maths, memory or trust)
or risky (costs money, time or progress with no way back) gets rewritten until it's easy and safe.

## 2. Junior → senior: the same screen, made kinder (three redesigns)

**A daily log (sleep tracking)**
- **Talk like a person.** "Hi Emily, how long did you sleep last night?" beats "How long would you say you slept yesterday?": the user's name, plain words, the real time frame.
- **What matters first.** The main answer (hours) comes before the secondary one (quality).
- **Follow the reading path (F-pattern).** Choices on the left, where the eye starts each line, not right-aligned radio buttons.
- **Emotion as feedback.** A face or emoji that changes with the answer; the picked one grows and its text recolours, so the choice is felt, not just ticked.
- **Touch-native input.** A curved or swipeable slider for a value, with the reaction in the middle, and a comparison with last time ("2 hours more than yesterday") as the reward.

**Sending money**
- **Cut interaction cost.** One search field plus recent people replaces separate buttons for each way to start and a separate history page.
- **The task in front.** The amount is the biggest thing; the currency choice tucks into the amount field.
- **Recognition over recall.** A photo or icon by each name, so the right person is recognised, not remembered.
- **Show the outcome before it happens.** The new balance right under the amount; both the from and the to account shown, so a mistake can't happen quietly.

**Onboarding (a job title)**
- **Pick, don't type.** Tappable common choices with icons, plus "Other": no blank box to hesitate over or misspell.

**Check:** read each screen aloud. Anything that sounds like a form ("Please enter…") becomes a question a person would ask; anything the user must remember becomes something they can see; anything they must type, where a pick would do, becomes a pick.

## 3. The four career levels (one screen, redesigned four times)

| Level | Common mistake | The fix |
|---|---|---|
| Beginner (< 1 year) | Wordy, mislabelled copy; gradients and blurs everywhere; the brand colour flooding the screen; many type sizes; random spacing | Say it plainly and correctly; simple over flashy; colour by **60-30-10** (60% neutral, 30% complementary, 10% brand); **4 sizes, 2 weights**; an **8-point grid** (spacing in 4s and 8s) |
| Junior (1-3 years) | Extra words, confusing labels; heavy skeuomorphism; a dull screen from over-correcting | Cut words (an AI tool with the project's context can draft shorter copy); visuals that mean something (one red dot among grey bars); enough accent that it isn't dull |
| Mid (3-6 years) | Visual flourishes added because they can be; unrelated colours | User-focused copy; tints and shades of one core colour (Erik D. Kennedy's HSB approach); grouping by spacing |
| Senior (7+ years) | The same word repeated in a heading and its labels; unrelated parts that should look related; numbers that jiggle | Remove repeated words; connect related parts with one visual pattern (a pulsing dot that means "live" everywhere); flat, targeted accents; **tabular (monospace) numbers** with smaller decimals; deliberate alignment |

**The hidden mistake:** stopping at static screens. A product is a film, not a set of posters: design the
states and the transitions between them (how a number arrives, how a screen hands over to the next), the way
Phantom, Airbnb and Duolingo do.

**Check:** count type sizes and weights on the screen (≤ 4 sizes, ≤ 2 weights); measure the colour areas
(≈ 60/30/10, see law 6); spot-check spacing is a multiple of 4; look for any word said twice on one screen;
and for every state change, say how it animates from the old state into the new one.

## Applying it to a game

- **Shops and refills are paywalls.** "Out of energy" asks "is it worth it?"; make it "can I keep playing?": one price, a light verb with the step count ("Refill · 1 tap"), what you get shown as the real thing (the full energy bar), and the free way next to it (wait time, or play well to earn it back).
- **Results screens are the booking preview of the next level.** Show where the next one is and make it look inviting, not a form of numbers.
- **Quests are the money transfer.** Show the outcome before it happens (the chest you'll get) and progress as a bar with the real numbers ("1 / 3").
- **Text in a game is a tax.** Pair these rules with game-expert's three-words-per-container rule.
