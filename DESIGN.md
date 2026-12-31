# WeDO Glass: the design system

Locked by Moody, 22 Dec 2026. This file is the contract. A build that breaks it does not ship.

## Never remove

Amber glass, glow, layered shadows, 3D depth and animation stay on every tab, in day and in night. "Consistent" means one glass recipe everywhere. It never means flatter, quieter or fewer effects. If something has to go for a real reason (speed on the phone, legibility), name it and Moody decides.

Also fixed: the logo as supplied; lilac is Moody, coral is Rae; lime `#7ED321` is done only, as the logo's Brush tick on a dark orb (never a green disc, never a typed check); photos full bleed on Today, with cream shades and ink words by day, dark shades and cream words by night; theme Auto, with day and night each drawn on purpose (no colour-flipped night); the + button stays the app's own.

## Tokens

All in `<style id="wg-tokens">`, as `--wg-*` on `html.wg`, with day values on `html.wg[data-mode="light"]`. Use the tokens. Do not hard-code a colour, radius or shadow.

| Role | Token | Notes |
|---|---|---|
| Card | `--wg-fill`, `--wg-bd`, `--wg-sh`, `--wg-blur`, radius `--wg-r-card` (30) | Six layers: fill, grain, rim light, moving glare, tight shadow, soft shadow with a warm glow |
| Pop-up | `--sg` in `#b325-css` | The card recipe with the glow painted inside. Never a backdrop blur: it breaks on iPhone |
| Inset | `--wg-in`, `--wg-in-bd`, `--wg-in-sh`, radius `--wg-r-in` (20) | Rows and tiles inside a card. No blur of its own |
| Pill | radius `--wg-r-pill` | Controls, chips, the done row |
| Main button | `--wg-btn`, `--wg-btn-ink`, `--wg-btn-sh` | Parchment at night, ink by day, lit from above with a glow under it |
| Second button | `--wg-btn2`, `--wg-btn2-bd`, `--wg-btn2-sh` | Glass |
| Well | `--wg-well` | Fields and tracks, pressed in |
| Ink | `--wg-ink`, `--wg-ink2`, `--wg-ink3` | Three tiers of text |
| People | `--wg-lilac`, `--wg-coral` | Meaning, not decoration |
| Done | `--wg-done`, `--wg-orb`, `--wg-orb-sh` | The tick orb |
| Ground | `--wg-glow`, `#wgGlow` | Slow drifting glow behind the glass |

## Type: two faces

One scale (Build 329), nothing between the steps:
Instrument Serif 400: 26 for a card's heading, 34 for the lead card, 46 for the cover line. Never italic.
WeUI: 13 small facts, 15 controls and body, 17 tasks and notes, 26 and 46 for numbers. Weights 500 (reading), 650 (everything you act on), 800 (numbers and names).
No caps labels and no letter spacing anywhere. At most 8 styles on a tab; `tools/check329/uniform.py` counts them.
No mono, no third face. The same thing looks the same on every tab: a task on Today and a task in Tasks use one face.

Late is amber for 1 to 2 days and red from 3.

## Motion

Glow drift 16s. Glare sweep every 7s, staggered per card. Cards rise in on arrival. Tick pops in. Main button breathes. Press: scale to .965 with a spring. Everything stops under Reduce Motion. Looping animation is held by the app's idle rest (Build 295); never pause with CSS `animation-play-state`.

## UX rules every screen is checked against

- One thing speaks first: the top of a tab says where you stand in one sentence.
- Goal gradient: progress shows what is already done, never an empty bar with a lime start.
- One hint at a time.
- Today has one main action at a time, on the card. Nothing is listed twice; anything the app wants to say waits behind one line.
- Buttons fit their words: 44px tall, 18px at the sides. No full-width button for a two-word label.
- Every card on Today can be swiped away.
- Ticks are on the left.
- Things you tap are at least 44px tall.
- Done rows stay visible, struck through in lime, with the tick orb.
- One tick in the whole app: the logo's Brush path as inline SVG, about 54% of its orb, `#7ED321`. Never a stroke check, a typed check, a background picture, or a lime disc. The done moment shows it on the row, with a round halo, before the row leaves.
- One face per sentence. A number inside a serif line is serif.
- Text on glass passes AA against the busiest part behind it.
- Nothing disappears without Moody's yes.
- The page draws under the clock (Build 332). Today's photos reach the top edge of the screen, day and night. One block (`top-edge`) decides the top of the screen; nothing recolours a strip. `tools/check332/top.py` holds it.
- A part that sits on a photo is glass in both modes, from one rule (Build 342: `--b342-*`). Never a solid pill on a photo. Every part is compared with itself in the other mode: `tools/check342/glass.py`.
- Nothing on the cover only reports (Build 341). A chip names something you can open, or it is the button for the next thing. A half waiting for its photo is that photo's button; the same ask is not also a card. `tools/check341/cover.py` holds it.
- Every part has one job and shows once (Build 327). Before a screen is shown, list each part, what it is for and where else it appears, in the states he will really see. `tools/check327/check327.py` holds this for the trip-day cover.

## The counted gate

Run per tab, both modes, before a build is shown (`m325/gate.py` in the chat workspace; port it into the repo's tools when the last tab is done):

| | Target per tab | Tasks on live 321 | Tasks on 323 |
|---|---|---|---|
| Typefaces | 2, one job each | 2 | 3 |
| Text styles | 9 to 13 | 21 | 13 |
| Surface recipes | 3 (card, inset, pill) | 7 | 3 |
| Corner sizes | 3 | 4 | 3 |
| Button recipes | under 10 | 14 | 9 |
| Tap targets under 44px | 0 | 16 | 3 |

Plus a yes/no for each of: glass, glow, layered shadow, motion present on the tab.

## The look before it is shown (22 Dec, after Moody found three defects in the first seconds of a clip)

1. Real fonts loaded (`document.fonts.check`), never a stand-in.
2. Every component photographed at phone resolution (3x) and looked at one by one, both modes.
3. Every tap filmed frame by frame, slowed down: `m325/tick.py`.
4. Every state with something in it: a booked block, the hours view, a done row. Not only the empty screen.
5. The lime is measured from the picture, not from the CSS.

## Order of work

Tasks (323), Keep (324), then Us, Today. One tab per build. Each tab's old look rules are overridden by one token-driven block now, and deleted from the stylesheet once all four tabs are on the system.

## Buttons and modules (Build 329)

- Four buttons: main (`--wg-btn`), second (`--wg-btn2`), text, delete (quiet red). One main per card; a screen never shows two mains side by side.
- A choice is a switch with a sliding thumb, not a row of buttons.
- Three modules: a card (one job, one heading), a pair of tiles (two small facts of the same kind), a rail (things you flip through; the next one is cut off at the edge).
- A module with nothing in it isn't drawn. More than fits goes in a sheet, opened by its count ("All 26").

## Photos (Build 330)

- The framing sheet shows the real cover shape at the phone's own proportions, with the faded part where the words sit. What it shows is what the cover shows, on both phones.
- One main button (Post it), one plain text button (Choose another). Fill / Whole photo is the same sliding switch as Me / Us.
- A photo that isn't tall enough for its half ("Whole photo") sits over a soft blur of itself, never over a flat bar.
- The viewer is dark in both modes, so the photo is the brightest thing on screen.

## The cover (Build 331)

- Photos are never washed with the page's colour. A shade is dark, soft, and only as tall as the words it is there for.
- Both halves have a photo: light words in day and night. A half is empty: day is light with dark words.
- The cover melts into the page at the bottom (its mask); it does not stop at a line.

## The thread, and what matters first (Build 347; Moody, 31 Dec: "Looks fine")

- One pen (`window.__pen`): thick on the way down, thin across, tapered ends. Threads, underlines, the day's line, the logo's heart and tick, and every tick use it. No columns, rows or rules in lists: things hang on the thread.
- It asks something of you: on glass, bold sans. It is only to read: bare, serif. A quote comes last, with its drawn mark.
- Late is red, today is bold, later is lighter, whenever is quiet. Green is only ever earned.
- Page names are the buttons. Each thing shows once on a screen.
- The light behind everything is today's photos, veiled so words stand clear. Style inside the app's own paint, never after it.
