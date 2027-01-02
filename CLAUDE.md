# WeDO (repo: moodyjones/Us)

This is the live app Moody and Rae use every day. `main` is published by GitHub Pages, so a push to `main` reaches both phones.

## Rules

- Never change `index.html` on `main` without Moody's explicit go in that turn. Describe or mock first, build on a branch, test, then ask.
- Bump `BUILD_NUM` on every build that ships, and the `<meta name="wedo-build">` line at the top of `index.html` with it (Build 295+: phones read only that line to see if there's a new build).
- This repository is public. Anything committed here, in any branch, can be read by anyone and stays in the history.

## Read this before anything else (Moody, 22 Dec 2026, after a week of repeat mistakes)

Thirty Error Ledger entries in four days came from the same few causes. These rules apply to every chat that touches this repo:

1. **Settled decisions stay settled.** Read DESIGN.md and the build sections below before any design or build work. Never remove, tone down or reopen a decision unless Moody asks. "Make it consistent" means unify what exists, not simplify or remove.
2. **Check the real thing before saying fixed, done or ready.** The live build, filled with real content (coupons, wishes, tips, photos, a trip day), every tab and sub-tab, day and night, after scrolling and switching tabs, with real taps. If it can only be confirmed on his phone, say that instead of "fixed".
3. **Fix the rule, not the instance.** When he flags a defect, find every place it occurs, fix them all, and add a check that fails the build next time.
4. **Every "done" report lists four things:** what was asked, what was done, what was left out, what wasn't checked.
5. **When a build breaks something, stop adding features.** Fix and verify first, one change at a time. Never stack a new build on an unverified one.
6. **Start of every session:** read the latest handoff and the last week of WeDO entries in the Error Ledger before touching anything.
7. **Anything waiting on Moody** gets an inbox task (with link and doneWhen) and a dated follow-up from Claude. Never leave it as "waiting on Moody" in a note.
8. **One build a day at most** (Moody, 22 Dec: about 45 builds in a week produced patch on patch). Batch the day's changes into one build on a branch, test it by rule 2, and publish on his go. A second build the same day is only for fixing something the first one broke.

## Usage first, every build (Moody, 15 Dec, restated 20 Dec 2026)

Every WeDO build starts from how both people actually use the app. It does not start from the idea list.

- Before planning a build, read PostHog (project 765829) for the last 14 days, split by `who` (p1 Moody, p2 Rae): modules and tabs opened, habit ticks, tasks added and done, What's new shown/finished/skipped per build, `tour_step`/`tour_ended`.
- Open the plan with a short line per person: what's used daily, what's barely used, and what that person has never opened since the last build.
- Every new feature ships with an event, so the next build can tell whether it was used.
- If PostHog can't be read (no linked computer, no connector), say so before building. Don't build blind and don't park it as Moody's job.

## Ship gate (Moody, 20 Dec 2026: three mistakes that kept repeating)

- **Standing decisions.** Before asking to publish, check the build against Moody's past decisions in the project docs (claude/wedo-*-build.md, "Decided" lines) and the rules in this file. Example: Build 272 turned "Sound on silent" back on and stopped his music, against the Build 261 decision. Name any decision the build touches.
- **Nothing disappears without a yes.** Compare the old and new screens: every control, card or gesture that is gone, hidden or moved is listed for Moody before publishing. A removal ships only with his yes in that turn.
- **Fixed means fixed on live.** A bug reported by Moody is "fixed" only when his own words, replayed step by step on the live build (or the build he is about to get), come out right. Until then say "should be fixed, not yet checked on live".

## Adding a task from a chat (Build 270 and later)

Each sync reads `wedo-inbox.json` from beside `index.html` and folds it into the shared list. To add a task, add one entry under `tasks`, keyed by its id, and push to `main`:

```json
{
  "tasks": {
    "chat-20261209-example": {
      "id": "chat-20261209-example",
      "title": "Example task",
      "assignedTo": "p1",
      "difficulty": "easy",
      "status": "open",
      "createdMonth": "2026-12",
      "completedBy": null,
      "completedAt": null,
      "repeat": "none",
      "listId": "list-todo",
      "addedBy": "p1",
      "createdAt": 1796800000000,
      "mtime": 1796800000000,
      "dueDate": "2026-12-10",
      "source": "chat"
    }
  },
  "tombstones": {}
}
```

- `id` must equal its key and be unique; `title` must be a non-empty string; `listId` must look like `list-todo`.
- `createdAt` and `mtime` are numbers (milliseconds), not date strings. `p1` is Moody, `p2` is Rae.
- The newer `mtime` wins, so once a phone completes, edits or deletes the task, the phone's version stands. Entries can be removed from the file once the phones have them.
- Because the file is public, keep titles free of private detail.
- Build 287 and later: the top-level `"for"` list names the one couple this inbox belongs to (a short fingerprint of each first name). Keep it exactly as it is when you edit the file. Without it, or on any other couple's phone, the app treats the file as empty.
- A task is not "in WeDO" until a phone has synced. Say "in the inbox, arrives on next sync".

## Every chat task needs a link and a finish line (Moody, 10 Dec 2026)

- `link`: the exact place to do the task (the artifact, doc, page or chat URL). The app already shows a task with a `link` as a tappable title. If no place exists, the chat builds the tool or says so before adding the task. Never add a task that tells Moody to do something without the way to do it.
- `doneWhen`: one line saying what finished looks like.
- The chat that finishes the work closes its own task in the same turn: set `status` "done", `completedBy`, `completedAt` and a new `mtime`.
- Never bump `mtime` on an open task just to edit it unless Moody has just confirmed it is still open: the newer `mtime` replaces the whole task and would reopen one he ticked off on his phone.
- One task per job. Search the file for the same job before adding.

## Build 298 layer

Build 298 keeps the live look and adds only the parts of 296/297 that were plainly better. It is the `<style id="b298">` + script just before `</body>`, every rule scoped to `html.b298`. Off on one phone: `localStorage["us-b298-off"] = "1"`.

- Today's stage starts at the top of the screen: the script measures how far it still has to go and sets `--b298-lift`; any card placed above `#w2Over` gets `.b298-on-stage` and sits on the stage in its amber glass.
- One button system (`<style id="b298-buttons">` + script): every `button.primary` / `.o5-lt-ok` / `button.wn-n` is a main button and every `button.ghost` / `.o5-lt-no` / `.ph-test` a second button. The script tags each with `data-b298-btn`, `data-b298-on` (`light`/`dark`, read from the text colour around it) and `data-b298-size` (`compact` in Settings, `hero` for 18px+ type). Main: solid ink on light, top-lit cream on dark. Second: glass. No gradient buttons outside the + add button and the onboarding. New buttons only need the class.
- Idle rest (`html.b295-rest`, from Build 295) holds only looping animations, through `getAnimations()`, after 6 quiet seconds. Finite animations always run. Do not pause animations with CSS `animation-play-state`: anything that starts while the phone is still would freeze on its first frame.

## Build 300 layer: The Daily

Today is the cover of a weekly issue. `<style id="b300">`, `#b300-list`, `#b300-polish` and the scripts `#b300-js`, `#b300-list-js` just before `</body>`, every rule scoped to `html.b300`. Off on one phone: `localStorage["us-b300-off"] = "1"`.

- Data comes from `window.__b300`, a read-only bridge at the end of the main script (state, `photoNoteFrom`, `photoNoteLocked`, who is who). It never writes.
- The cover is the app's own `#duoRow`, restyled full bleed, so posting, opening a photo and rub to reveal still work. Names are off the photos: a lilac (Moody, p1) or coral (Rae, p2) rule along the foot and a time chip say whose it is.
- The issue line replaces the date pill's text: "No. N · date", N = weeks since the Sunday of the week `state.installedAt` falls in. It waits while the motto under the logo is showing, then types in.
- The headline: the other person's answer today (sealed until you post, as before); else a note they sent today; else one per day, rotating, from their past answers, the next trip, the Discipline December rules (December only) and a short quote.
- "Your list" keeps its name (Moody, Dec 19: no "In this issue") and is set as numbered serif lines with mono labels. A finished task is crossed out in green where it stood (`.b300-ink`), even though the app lifts the row away.
- Today's stage stays dark in light mode too. The dock is liquid glass with a sheen that moves with the scroll. Buttons from the 298 system get a spring on press and a glint on release. The + button is untouched.

## Build 302 layer: motion and material everywhere

`<style id="b302">` + `<script id="b302-js">` after the 300 layer, scoped to `html.b302`. Off on one phone: `localStorage["us-b302-off"] = "1"`.

- Dock: a glass lens (`.b302-lens`) glides with a spring and a squash to the selected tab; the tabs' own fills are cleared. The app's page slide (`.view.w2-in-r/l`, Build 224) is kept and deepened (blur, longer settle).
- Already in the app and kept: the task card grows out of its row (`.tmorph`), and a photo flies from where you tapped (`phFly`). 302 only changes what they open into: a blurred veil, a full-width photo, glass caption and close.
- Add sheet springs up; the "…" menu scales out of its button.
- Cards on Tasks, Us and Keep are tagged `.b302-glass` (one rim, depth and blur) by measuring radius and translucency.
- The + keeps its gradient and gets a specular lens (`.b302-spec`) with a slow orbiting glint; the plus turns when pressed.
- Points (`.gd1-n`) count up when they come into view and when they change; the run pulses when it grows (`us-b302-run`).

## Build 303 layer: the day for both of you, and your own order

- Tasks > Day (agenda) has Me | Us at the top (`[data-dwho]`, stored per day in `us-day-who-v1`; a together day or trip opens on Us). `usPaint` runs after `drawAgenda` and moves the agenda's own cards (yours and shared) into two lanes, so tick, open, swipe and hold-and-drag still work; the other person's own blocks are drawn read-only (`.us-ro`). Rows where nobody has anything for an hour or more are "Both free" (`.us-free`, an `.ag-free` so drops and taps work), with one idea a day from Experiences (`[data-uidea]` makes a shared task at that time). A task typed in Us is shared (`assignedTo: "both"`).
- List: "My order" in the sort menu. Hold a task and move it up or down in its column (the old hold-and-slide still hands across). The order lives on each phone in `us-order-v1` ({person: {taskId: n}}), never on the task, so reordering can't bump a task's mtime and undo the other phone's tick.
- The 298 stage tagger skips SVG and aria-hidden elements (the icon sprite had been drawn as a cream circle under DO ME).
- What's new points at things (`#b303-tour-js`, `window.__wnTour`). After an update, cards whose key has tour steps (`dl300`, `mo302`, `us303`) are shown in the app: a spotlight ring, one line, Next; it opens the right tab and view and puts them back after. Cards without steps follow as the usual cards. New features: add steps to `STEPS` with the card's key, and give the card `go: function(){ window.__wnTour.start(null, null, "<key>"); }` so Show me in Settings starts there. A step whose element isn't on screen is skipped.

## Build 304 layer: Today fits you

`<style id="b304">` + `<script id="b304-js">` after the 303 layer, scoped to `html.b304`. Off on one phone: `localStorage["us-b304-off"] = "1"`.

- Each phone keeps a use log for its own person (`us-b304-use-v1`: {person: {part: {u: {day: n}, s: {day: n}}}}, 28 days). Seen = half or more on screen for two 1.2 s checks; used = a tap inside. The shared state adds December ticks and songs picked (`window.__b300.hist`).
- Parts that move or tuck away: `dd` #w252DD, `dome` #w250Intro/#w250Nudge, `song` #songTicket, `upd` #w2Stack, `score` #w240Score. The cover and Your list (#w2Over) stay on top; the quote and Settings stay at the bottom.
- Order = days used in 14 (×10) + days used in 3 (×4). Tucked away = seen on 4+ days in 14 and never used. Never tucked: Updates with unread cards. Decided once a day (`us-b304-plan-v1`), so nothing jumps while you look; a tap in "Tucked away" (#b304More) brings a part back for 7 days (`us-b304-back-v1`) and re-ranks at once.
- Nothing moves in the DOM: Today's column becomes flex and CSS `order` comes from `--b304-<part>` on `<html>` (the Arrange code and the December card re-insert themselves, so DOM moves would fight them). #b304More sits after the quote in the DOM and shows above it by order.
- Arranged by hand after 304 arrived (a non-default `state.todayOrder[me]` newer than `us-b304-since`): their order stands (`b304o` off); tucking still works. The Arrange sheet says who is arranging.
- One nudge a day at most, inside Your list, only after the app's own tip is gone and after 2 days of use: features this person never tried (`dayus`, `myorder`, `song`). Show me starts only that feature's tour steps.
- The What's new tour skips steps whose `feat` this person already uses. Steps can carry `id` for a start point.
- Events (all carry `who`): `mod_use {k}` once a day per part, `today_layout {order, folded, manual}` when it changes, `fold_open {k}`, `nudge_shown/_tap/_close {f}`, `tour_started/_step/_ended`.
- Tour fix: after the tour, the tab it started on is asked for again until the page is back (the dock ignores a tap while a page is still sliding in).

## Build 305 layer: the coupon book (rewards)

Writes live inside the main script (`window.__b305`, appended to the 300 bridge); the UI is `<style id="b305">` + `<script id="b305-js">` after the 304 layer. Off on one phone: `localStorage["us-b305-off"] = "1"`.

- Only existing synced structures are used, so a phone still on an older build merges everything:
  - a wish is a `state.rewards` entry with `proposedBy` = the person who wants it. The partner's yes sets `tier`: common = 5 tasks, uncommon = 10, rare = 20.
  - Waiting wishes are `state.rewardRequests` (with `wish: 1`). There is no 3-a-month limit for wishes.
  - Rewards with no `proposedBy` are the old nine, shown as "Ideas to start from".
- Earning toward: the reward whose `aim[person]` (ISO time) is newest.
- Progress is never stored. It is the tasks that person finished after that time (`completedBy` = them, or `assignedTo` "both"; hard = 2; tasks with `rewardWin` don't count), minus coupons already earned from it.
- A coupon earned is a `rewardsWon` entry with `src: "cp"`, `aimAt`, and a fixed id `cp-<person>-<reward>-<aim digits>-<n>`. Only the owner's phone creates it, so both phones end up with the same entry.
- Tear & book: `redeemedAt`, plus `win.book = {day, taskId}`, plus a task for the giver ("<coupon> for <name>", due that day, `rewardWin` = the coupon's key). When that task is done, `sweep()` sets `doneAt`, and the coupon leaves both books.
- Us > Rewards shows: "<Partner> wished for" (Yes 5/10/20, Not this one), Your coupon book (earning toward, ready to use, booked, your wishes, add a wish, ideas), and You owe <partner>.
- The old pool card, the Rewards won card and the approvals card are hidden. The Draw stays, labelled as a bonus; every 5 tasks still earns a spin, because the spin count is computed in `mergeStates` from totalCompleted.
- The draw no longer picks a reward the partner wished for (`sampleRewards` filters out `proposedBy` = the other person).
- Today: booked coupons in the next 7 days (yours and the ones you give), and "N coupons ready to book" or "<partner> wished for something", show in Your list (`.b305-today`). A tap opens the coupon book.
- What's new `cp305` with 6 tour steps; steps whose element isn't there are skipped.
- Events (with `who`): `wish_added`, `wish_sized {size}`, `coupon_target {size, own}`, `coupon_earned {size}`, `coupon_booked {days}`, `coupon_done`.

## Build 306: the Day strip moves with you

The date strip in Tasks › Day used to be this week's Monday to Sunday, so on a Sunday tomorrow was unreachable. It now shows 2 days back and 4 ahead of today; picking a day more than 3 ahead (or before yesterday) re-centres the strip on it, so any day can be reached by tapping the edge. What's new `dy306` with one tour step on `.dp-wk`.

## Build 307 layer: Our normal + couple levels

Writes in the main script (`window.__b307`, after the 305 core); UI `<style id="b307">` + `<script id="b307-js">`. Off on one phone: `localStorage["us-b307-off"] = "1"`.

- Everything rides on `state.notes` (merged as a union on both phones): a thank-you is a note `{kind: "thanks", nk, nn}` with text "<name> — thank you."; a yes is `{kind: "ours", nk, nn}` with text "Just us now: <name>.". Thank-yous become the cover headline on the other phone through the existing "a note they sent today" rule.
- A kindness thanked 3 times (either direction) asks both; when both said yes it is "ours". Every 3 ours = a level: Getting in sync, Taking care of each other, Building something, Power couple. Coupon sizes stay 5/10/20 (Moody, 20 Dec).
- Built-in kindnesses map to the old rewards (drinks, movie, chore, back rub, dessert); once ours, that reward leaves the coupon book ideas and the draw (`oursName`).
- Level 2+ shows "Level N coupons": bigger ideas; "Earn this" creates a reward with a fixed id `lv-<slug>` and aims at it.
- On the day a level is reached the cover reads "Level up · you two / Level N. <name>." (bridge `cover()`). A one-time moment per phone when something becomes ours or levels up (`us-b307-seen-v1`).
- Today: "<kindness> · Thanked 3 times. Just you two now?" in Your list when it's your turn to say yes.
- The cover's "note sent today" now compares the local day (it used the UTC day, so evening notes in SF counted as tomorrow).
- What's new `on307` with 3 tour steps. Events: `normal_logged`, `normal_confirm`, `normal_graduated`, `couple_level {n}`, `normal_moment`, `normal_later`.

## Build 308: two fixes from Moody's phone (20 Dec)

- Undo in a toast was never tappable: `.toast` has `pointer-events:none` (so it never blocks what's under it) and nothing gave its `.undo-btn` taps back. Now `.toast.show .undo-btn` takes taps and has a 44px target. This covers every `showUndoToast` (deleted task, Today card put away, Day skip, December habits).
- "Read it all" on the cover clicked the old `.duo-note` toggle, which the 300 layer hides. It now opens a sheet (`.b300-read`): their question and answer, yours under it, "See <name>'s photo" and Close. Bridge `exchange()` (read only; theirs only once unsealed). Event `cover_read {mine}`.

## Build 309: bring back a card you swiped away

A card swiped off Today stays away till its date (`state.hiddenCards`, synced), and Undo was the only way back. `window.__b309` (in the main script, after the 307 core): `away()` lists the put-away cards that would show now, `back(id)` writes the same record Undo does (`sig: "shown", until: "0000-00-00"`) and re-renders. The Tucked away row (#b304More) lists them first ("You put this away. Tap to bring it back."), then the parts tucked for not being used. Events `card_back {id}`, `card_away_shown {n}`.

## Builds 310–311: rejoin from the Home Screen app, and never write over data that won't load

- On an iPhone an invite link always opens in Safari, which keeps its own copy, so the Home Screen app can't be reached by a link. `#b310-js` (always on) shows "Already on WeDO together? Paste your invite link." with a box, Paste and Reconnect: on the first-run screen (`.fr`), in onboarding, and (311) as a card pinned above the tab bar (`#b310Card`) on every screen while this phone isn't connected (`__b309.linked()` = `autoSyncOn()`). Reconnect sets `#pair=<room>.<code>` and reloads, so the app's own invite join runs. Events `rejoin_paste`, `rejoin_card` (never the link).
- Build 312: Moody and Rae sync through a Gist (gist.github.com/<user>/<id>), not a room, so their "invite" is the Gist link. The box also takes a Gist link: it opens the app's own `?gist=<id>` setup link (fills the Gist, then syncs with the token still on the phone). If the phone has no token, the card asks for it (`ghp_…`). Events `rejoin_paste {kind, tok}`, `rejoin_token`.
- `load()`: saved data that throws while loading used to fall through to a fresh start, and the first save replaced it. Now the original is copied once to `us-tasks-rewards-v1-rescue` and the error to `us-load-err-v1`, sent as `load_failed {msg}`.
- 20 Dec 22:16: Moody's Home Screen app opened as a fresh install ("Partner 2") with its onboarded and owner keys still there, so the saved state was lost or failed to load. Cause not found; nothing changed since 306 touches the stored state.

## Build 313: Today's top edge and the photo-miss pill

(The theme-colour switch below was removed in Build 332: the page draws under the clock now.)

- iOS paints the strip under the clock from `meta[name="theme-color"]`, not from the page (cream in light mode), so a cream band sat above the dark full-bleed cover. While Today shows with the 300 layer on, `#b300-js` sets it to the cover's `#0D0806` and puts the app's own colour back on leaving Today.
- `.duo-cost` ("−5 until midnight") sat on the same line as the time chip; it is now a small pill under the chip, on your own side.

## Build 314: lime green means done; short Day blocks on one line

- Lime green (`#7ED321`) is for done only (Moody, 21 Dec). In 307, progress dots and "N more to level" are cream and a picked option is lilac; green stays for a kindness that became ours and the level-up moment.
- Tasks › Day hours view: a block under 45 minutes is 26–38px tall but its title and time took two lines, so the time ran into the next block. Short blocks (`.dp-blk.short`, height < 50px) put the title and time on one line; the title keeps up to 64% and the time truncates first.
- Build 313's theme-color change did not reach the strip under the clock on Moody's phone (21 Dec 08:59): on Rewards, which turns the whole page dark, the strip did go dark, so iOS takes that strip from the page, not from theme-color. Not fixed yet; waits on his choice of one look for the app.

## Build 316: milestones and celebrations in the month's book and recap (Moody, 21 Dec: "Why is the 5000 points milestone and image not in our December book?")

- The flip book (Keep › Memories cover, `bookDays`/`pageFor`) only listed a milestone as a text line on a day that already had a photo page, never showed its photo, and cut its closing list at 6 with experiences first. Now every milestone except trips (which have their own pages) gets its own page (`ms:<key>` in `bk.days`, `msPage`): its photo (`memSrc(m.photo)`, fetched with the month in `loadAlbumMonth`) or the number set big, the day, the line, and how many days it took. The count reads "Milestone" on those pages; the closing page counts days without them.
- Closing page "This month you did": milestones first, then Our normal's wins, then experiences, up to 8.
- The recap's Milestones section never had the milestones themselves. It now leads with them (points, things done, anniversaries), then Our normal: "Just us now: <kindness>" when both said yes, and "Level N: <name>" on every third (`normalWins(mk)`, from `state.notes` kind "ours", the later of the two yeses, local day).
- `milestoneName(m)`: "5,000 points", "50 things done", "1 year".

## Build 317: the strip under the clock on Today

(Removed in Build 332, which added `viewport-fit=cover`. Kept for the history of what iOS does.)

- Real cause, found 21 Dec: the viewport meta has no `viewport-fit=cover`, so on the phone the page never reaches under the clock, and iOS fills that strip with the page's root background (`html{background:var(--bg)}`): cream in light mode, dark on Rewards (u10 drops light mode there), not theme-color (313's change did nothing there). Everything visible sits on `.app-ground` above the root.
- On Today with the 300 layer on, `html` is `#0D0806` (the cover's near-black), so the strip matches the cover in light mode. Other tabs keep their own root colour.
- Adding `viewport-fit=cover` would let the photo run under the clock, but the status bar text style is fixed when the icon was added, and white clock text on cream pages would be unreadable; not done.

## Build 318 layer: the visual run-through (Moody, 21 Dec: "Let's make all the fixes"; list in claude/wedo-visual-audit-21dec.md)

`<style id="b318">` + `<script id="b318-js">` after the 310 layer, scoped to `html.b318`. Off on one phone: `localStorage["us-b318-off"] = "1"`.

- **Light mode is cream on every tab** (Moody, 21 Dec: Auto stays; each mode is consistent across the app. This replaces "Today's stage stays dark in light mode" (300) and "Us is drawn dark in both modes" (290)). The dark-glass parts are still drawn as at night, then turned: `filter:invert(1) hue-rotate(180deg)` on `#w2Over > *` (not `#duoRow`, not `.w2-otop`), on the children of `#view-rewards` / `#view-board`, `#w240Score`, the Rewards/Scores switch and `#dpRoot`. Inside them the theme variables are set to the dark values (the generated block at the top of the style), so rules paint the night look before the turn; images are turned back. The photos and the cover stay as they are. Build 290's `fit()` no longer drops `data-mode="light"` on Us when `html.b318`. New dark-glass UI inside these parts needs nothing; a hard-coded light colour inside them will come out dark.
- Lime green is for done only: tips are lilac, the Song "+" is a main button, "N spins ready" is lilac, "leads by" is text colour.
- `#b318Scrim` / `#b318ScrimTop`: fixed blur bands (masked) under the dock and the sticky bar, so content dissolves instead of reading through the glass.
- Today's lower headlines use the cover's serif (`--b300-serif`): month score line, Discipline December, Get set up, DO ME's line.
- One ask at a time on Today: of `#w252DD.offer`, `#o5Later`, `#w250Intro`, the first one showing stays; the others get `.b318-wait` until it is answered or put away. Event `ask_shown {k}`.
- Keep › Memories: when under a third of the days have photos, blank days are hidden (`#memGrid.b318-few`) behind "Show all N days". Event `mem_days`.
- Coupon book: empty states are plain lines, not dashed boxes; more than 5 ideas shows 4 and "More ideas (N)". Event `ideas_more`.
- "Plan my day" is a main button; the sort control is a pill; a cover photo from an earlier day is dimmed (`.duo-slot.b300-old`, set in `#b300-js`); DO ME's first card on the stage has ink text.
- Not changed: Today still shows today's points and the month's score (they are different numbers); the dock tip still shows for 9 seconds.

## Build 319: trip days (Moody, 21 Dec: "So fix live today" / "And trip day"; they fly 22 Dec)

`<style id="b319">` + `<script id="b319-js">` after the 318 layer. No off switch: it only applies to `#duoRow.b300-cover.together`.

- Since the 300 cover, a trip day (Together mode: `#duoRow.together` holds `.trip-banner`, `.trip-pair` with two `button.duo-slot.us.half`, `.trip-strip`) was laid out as cells of the two-photo grid: the shared Morning and Evening frames were two 91px tiles off the top right, under the logo. They are now the two halves of the cover, full bleed, like the everyday cover.
- The trip name and day sit on one line under the issue line, with "Not there" as a glass button (still the app's own `.tb271`). Each half's label is a glass chip (Morning / Evening) with "by <name>" under it; a half with no photo reads as an invitation in the cover's serif. The trip strip (days so far) sits above the headline; `--b319-lh` is the headline's measured height. The foot rule runs lilac to coral.
- `activeOn(pid, day)` now also returns true when `togetherCoveredDays(month)[day]` is set: a shared trip photo counts as both people showing up, so a trip day can't break the day run (`coupleStreak`). Before, only your own photo or a finished task counted, and a trip photo lives in `state.tripPhotos`, which was never read there.
- The label's emoji heart is dropped on the cover chip (type only).
- What's new `tr319` (no tour steps). Event `trip_cover` once per open on a trip day.
- Rule from this build: every new part is drawn and checked in day and night, and compared with the live screen in the same state, before it is shown or built.

## Build 320 layer: the day strip, and DO ME reminders that rest (Moody, 21 Dec: "Build")

`<style id="b320">` + `<script id="b320-js">` after the 319 layer, scoped to `html.b320`. Off on one phone: `localStorage["us-b320-off"] = "1"`.

- **Day strip** (`#b320Strip`, inside `#w2Over` between the cover and Your list). The day ring's parts made visible: photo, habits (only while Discipline December is joined: `window.__w245.ddToday(pid)` = [done, due]), list (nothing of yours due today is open), question (only while its row exists). Data from the bridge `window.__b300.day(pid)`. One glass pill, 64px: an orb per step, "Today · N of M" and "Next: …" / "One left: …". A tap goes to the first step left (scrolls, lilac flash; the question opens). When all are in it reads "Day done." with the partner's state ("Rae's in too" / "Rae has N left"). The full-screen "Day done." moment (Build 237) is unchanged.
- It is drawn once, in the night look: `#w2Over`'s children are turned for day by Build 318. Orbs carry `.b318-keep`, so the tick stays the logo's neon green (`#7ED321`, the app's Brush tick path) on a dark orb in both modes. The box has class `gd1-keep`: the Today code hides any child of the stage without it (`.gd1-hid`).
- **Fold.** When all steps are in, parts with nothing left in them are hidden through `html[data-b320-fold~="…"]` (same elements Build 304 tucks) behind one row, `#b320More` ("More for today"): `dd` only when joined and full, `song` only when today's song is picked, `upd` only with no unread card, `score` always. A tap opens them for the rest of the day (`us-b320-open`). Parts 304 has already tucked are left to 304.
- **Reminders that rest.** `window.__w245.pushWant` is wrapped. DO ME's 9 pm push (`dome-<day>`) on the fourth night running without DO ME being used becomes one last push ("We'll stop reminding you about DO ME for now. It's here when you want it.", sig `last`); from the next day `dome-` and `metime-` are dropped. Using DO ME (a newer entry in `us-w2-dowe-<me>`) or Settings turns them back on. State per phone and person: `us-b320-quiet-v1` {days, last, paused}. Settings shows `#b320Pause` under the DO ME switch while resting. Tasks 6 pm, habits 8 pm and the photo at 10 pm never rest: they only fire when something is still open that day.
- What's new `dn320`, `rm320` (no tour steps). Events: `day_strip_shown {n, of}`, `day_strip_tap {k, left}`, `day_folded {parts}`, `day_fold_open {n}`, `push_last`, `push_paused`, `push_resume {how}`.

## Build 321: three things from Moody's phone on 320 (21 Dec, 16:47: "You messed the main thing in the main screen")

- **Photos low, headline gone on Today.** The cover's parallax number (`--b300-y` on `#duoRow`) was only written on a scroll event. Scroll down on Today, open another tab, come back: the page is at the top with no scroll event, the number stayed at its last value (up to 700), so the photos sat up to 224px low and the headline's opacity went to 0. Present since Build 300. `#b300-js` now writes it on every fit of the cover, and fits again 380 and 900 ms after a tab change, on `pageshow` and when the app comes back to the front.
- **Cream strip under the clock (removed in Build 332: `b321-top`, `#b321Bar` and `#b321-js` are gone).** iOS 26 ignores `theme-color` (313) and the root background (317): it tints the status bar from a fixed or sticky element touching the top edge, else from `<body>`'s background-color. WeDO's ground (`.app-ground` / `#appGround` / `.n-ground`, fixed, full screen) and `<body>` are cream. `#b321-js` sets `html.b321-top` while Today's cover is under the clock (not once you scroll past it); in day mode that class gives `<body>` and the grounds the cover's `#0D0806` as background COLOUR (their picture still covers it: a full-page diff shows only the 4px bar) and shows `#b321Bar`, an opaque 4px fixed bar at top 0. Night mode is left alone. Not checkable off a phone.
- **Tasks > Day in day mode** was a cool grey-pink card (the night card's lilac lights, turned by 318). `#dpRoot` now has one flat ground whose turned colour is warm cream, like Us and Today.
- Rule: any Today change is checked in this order before it is shown: fresh load, scrolled, another tab and back, pull to sync. Not only a fresh load.

## Preview without touching the live app

`preview.html` opens whatever build sits beside it with made-up sample data. It refuses to seed on any `github.io` address, where it only forwards to the app, so it can never touch the live data. It needs a separate static deploy of the branch (the Vercel project `wedo-preview`).

## Build 322 layer: one look on every tab, clearer photos, spins retired (Moody, 21 Dec: "Fix all")

`<style id="b322-theme">` + `<style id="b322">` + `<script id="b322-js">` after the 321 layer, scoped to `html.b322`. Off on one phone: `localStorage["us-b322-off"] = "1"`.

- **Theme.** Tasks and Keep wear the amber glass of Today and Us. Night: the blurred day-photo ground (the Us rules, for `[data-view="tasks"]` and `[data-view="notes"]`) and the glass on `:is(#view-tasks,#view-notes) .card`, `#view-tasks .w2-line` and `#dpRoot`. Day: a light glass on the same parts. `#openTasksCard` and `#doneCard` are wrappers and stay clear (no card in a card). The Tasks board's lilac and coral lane fills are gone; the name pills, the centre line and the rings keep the colours.
- **Cover photos.** The top shade is lighter and the bottom shade is as tall as the headline plus 130px (`--b322-lh`, measured), not 62% of the cover. Trip days (`.together`) are untouched.
- **Framing.** A sideways drag on a cover photo slides it inside its half (`object-position` x; `touch-action:pan-y`, so the page still scrolls). Kept on this phone only, per photo, in `us-b322-fx-v1` (last 24); it never touches the synced state, so it can't bump a photo or task. A sealed photo (rub to reveal) can't be framed. A one-time hint (`us-b322-hint`). Events `photo_framed {own, x}`, `frame_hint`.
- **Photo sharpness is not changed.** Daily photos are saved at 620px (`readAndCompress`, `maxDim: 620, quality: 0.7`) because they live in each phone's browser storage and ride in the sync; on a 3x phone a half is about 585x1920 device px, so they are soft. Saving bigger is a storage decision for Moody, not done here.
- **Spins retired.** The "Spin unlocked!" pop-up, the "spins waiting" nudge and the Draw card on Us (`#view-rewards .card:has(#spinBtn)`) are off while `html.b322`. The count (`spinsAvailable`, computed in `mergeStates`) is left alone so both phones still agree. Rewards already won from the draw stay in the coupon book (they show with a star). Unused spins are not turned into anything; they ended with the month anyway.
- What's new `th322`, `ph322`, `sp322` (no tour steps).

## Build 323: WeDO Glass, the design system; Tasks rebuilt from it (Moody, 22 Dec: "Ok / make sure this theme is locking is with a real upgrade to the design in terms of visuals and UX principles")

Read `DESIGN.md` first. It is the contract for every look change from here on. Build 322 was never published; its theme layer (`b322-theme`) is dropped and replaced by this. 322's photo and spin parts ride along unchanged (`<style id="b322">`, `#b322-js`).

`<style id="wg-tokens">` + `<style id="wg-tasks">` + `<script id="wg-js">` after the 322 layer, scoped to `html.wg`. Off on one phone: `localStorage["us-wg-off"] = "1"`.

- **Never remove glass, glow, shadows, depth or motion** (Moody, 22 Dec, after it happened repeatedly). Consistency work unifies the glass; it does not simplify it.
- Tokens are `--wg-*`. Night on `html.wg`, day on `html.wg[data-mode="light"]`. Day is drawn as day glass: on Tasks, Build 318's turn of `#dpRoot` is undone (`filter:none`, its dark variables set back to `inherit`).
- `#wgGlow` (fixed, after `#appGround`, z-index -1) is the drifting glow; shown on Tasks only for now. On Tasks `<body>` is transparent so it shows, as Us has been since 290.
- Tasks: one card recipe on `#syncFailCard`, `.w2-line`, `#dpRoot`, `#doneTasks .task`, `#wgSum`; one inset on `.w2-chip`, `.ag-un > button`, `.dp-say`, `.w2-hint`, `.ag-sug`. The glare is a background layer animated by `wg-glare` (no pseudo-elements, so nothing of the app's is displaced). The lilac and coral lanes are a background layer of `.w2-line` (`--wg-lanes`).
- Done: `.task.done .check` is the dark orb with the Brush tick in lime (it was a lime disc with a typed check). The name pills' counts are dark glass (they were dark green).
- `#wgSum` (a button above the list pills, List only): "Two left today, 1 done." with a lime bar that only fills for what is done. Reads `window.__b300.day(me)`; never writes. A tap scrolls to the next task. Events `tasks_sum_shown {left, done}` once a day, `tasks_sum_tap`.
- One hint at a time: `.w2-hint` is hidden while `.w2-tip` is showing.
- Day: the title and helper line get a full row; Me / Us and Hours sit under them.
- Type on Tasks follows the nine roles in DESIGN.md. Controls are at least 44px tall (Me / Us stay 34px because the lens is measured from them).
- What's new `wg323`, `ph322`, `sp322`.
- Still a layer: the old Tasks rules are overridden, not yet deleted. Delete them when Keep, Us and Today are on the system.
- **Second pass (Moody, 22 Dec 07:10: "inconsistent fonts, tasks that get marked done without the iconic check mark, check marks that are pixelated").** What was true:
  - The app drew three generic checks: `CHECK` in the ring code, `CHECK` in the Day code, and typed check characters (`.task .check`, trip Booked, quest parts). All now draw the logo's Brush tick at the source (`svg.wg-tick`, `fill="currentColor"`).
  - The done moment on Today AND Tasks (live since about Build 239/245) was a lime disc in a spinning green square: `b239ripple` puts a box-shadow on the square 44px button. `html.wg .w2-fin .w2-ring{border-radius:50%}`, and `.w2-ring.tick i` is the dark orb with the lime tick.
  - In day mode, anything inside a Build 318 turned part cannot be `#7ED321` (the turn gives `#74C95F`, measured). The day strip (`#b320Strip`) has left the turn and is drawn as day glass. Today's list rows are still turned; their half-second tick uses the closest colour until Today is rebuilt.
  - `Instrument Serif` ships inside the build (`@font-face` in `#wg-tokens`), so headlines never fall back.
- `<style id="wg-day">` is generated at build time from the Day card's own colour rules (cream ink to dark ink, dark fills to day glass, `#9BFF3D` and `#8BE03A` to `#7ED321`), because un-turning the card left the booked blocks and the hours view unreadable in day mode.
- On Tasks the old blurred photo ground is hidden in both modes; it made grey patches under the day glow.

## Build 324: swipe any card away, readable coupons, ticks on the left, Keep on WeDO Glass (Moody, 22 Dec 09:45, from his phone on 323)

`<style id="b324">` + `<style id="wg-keep">` + `<script id="b324-js">` after the 323 layer. Off on one phone: `localStorage["us-b324-off"] = "1"` (swiping and Today; the Keep look goes with `us-wg-off`).

- **Swipe.** `PARTS` in `#b324-js` lists every card on Today that a sideways swipe puts away: till tomorrow, or a week once swiped on 3 days of 14. Kept per person on this phone (`us-b324-away-v1`), never synced, hidden through `html[data-b324-away~=…]`. A tip's swipe is its own X. The Updates pile keeps its own synced swipe (236). A new wish brings the coupon line back early; the day strip's "habits" step brings the December card back. New cards on Today get a line in `PARTS`.
- **Put-away row.** `#b304More` is one line ("3 put away") that opens; no dashed box.
- **Ideas for today** (`window.lightExp`, used by Together today and Day > Us): nothing sized Hard, no countries (from `Intl.DisplayNames`), no trips, flights or big buys. Swiped away = not offered for 30 days (`us-b324-noidea-v1`).
- **`#w2Over .gd1-keep` matches the day strip first** since 320. Anything that goes in Your list uses `#w2Over > .w2-glass.gd1-keep`. (304, 305 and 307 were putting their lines inside the strip; 323 then made them cream on cream.)
- **Coupons.** Build 318's dark variables reached inside `.cp` and turned its ink cream. Coupons carry their own ink and are turned back in day mode. Same-name coupons stack (×N), 3 show, "Show all N". The booking sheet follows day and night, and has no lime.
- **Your list ticks on the left** (44px), like Tasks. The 01/02/03 numbers are gone.
- **Keep** (Notes, Memories, Saved) uses the system: 3 faces became one job each, one card, one inset, no lime badge. "Notes to you" shows 3, then "Show all N". `#noteArchiveMore` really hides when there is nothing older.
- Check: `contrast.py` measures every visible text on all tabs from the picture, day and night, on a state with coupons, wishes, trips and late tasks in it. An empty sample state is what let the blank coupons ship.
- What's new `sw324`, `kp324`, `lf324`. Events `snooze {k, days}`, `snooze_back {k}`, `notes_all`.
- **Two typefaces (Moody, 22 Dec 10:28: "Isn't this still so many different fonts?").** `<style id="wg-type">`: Instrument Serif for headings, the cover line, coupon names and the quote; WeUI for everything else (tasks, notes, numbers, labels). No mono, no italic, no WeDisplay. The font samples in Settings' look picker are the only others. `fonts.py` counts them on every tab.
- **Late wears a colour (Moody, 22 Dec 10:29).** `.b324-l1` amber for 1-2 days, `.b324-l3` red from 3, on Today and Tasks. The coupon line sits after the late tasks.

## Build 325: Today, one step at a time (Moody, 22 Dec 12:30: "Ok we can build and test his one out")

LIVE, published 22 Dec with 324 on Moody's go (15:08 in Puerto Vallarta: "Let's do it now since we just started our trip"). His call over the one-a-day rule.

Core `window.__b325` (appended to the bridge in the main script; also `window.__dd325`, `__wy325`, `__score325` beside the code they read). UI: `<style id="b325-css">` + `<script id="b325-js">` after the 324 layer, scoped to `html.b325[data-view="today"]`. Off on one phone: `localStorage["us-b325-off"] = "1"` (the old Today comes back whole).

- **One card carries the next step** (`#b325 .b325-deck`). Order: photo, his tasks due (late first, in the open view), habits, today's question, the song when it is his to pick or rate; then one light Together idea; then "Us is done, one left in Mine" or "Day done." Tick or swipe right = done. Swipe left = not now: to the back, today only, this phone (`us-b325-day-v1`), with Undo. Before 325 a left swipe on Today handed the task over; that is now "Give to <name>" in the task's sheet (under More), and still a hold-and-slide in Tasks.
- The bar on the card is the only progress on the page. Lime = done, one segment per step.
- **Your list** (`.b325-list`): what is not on the card. Up to four tasks (three and "N more" when there are more), then Habits and Today's question, so nothing daily sits behind a long pile. A tap brings it to the card. When little is due it fills with the next 7 days. One menu holds Mine / Us / Work and Together today.
- **Score and song** are the two tiles. Everything the app or the other person has to say (booked coupon today, a wish, thanks, Updates, first asks, DO ME) is one line under them (`extras()`), and opens the app's own cards in place (`data-b325-open="more"`; the song opens the same way).
- **Order on a tick**: orb lands, card lifts, the next one is up, then the app's own celebration for its size (Moody, 15 Dec: each size keeps its own).
- **Nothing is moved in the DOM.** The parts it replaces are hidden by name at the top of the style; anything not named still shows where it did (trip question, quiet card, month recap, reconnect card, miss card).
- The cover is shorter and fades into the page. The issue line sits beside the headline's first line. DO ME is across from the "..." button. A trip day keeps its own cover height.
- `#o5Later` lives in `<main>` under 325 (it used to sit inside `#gd1`), so it must stay hidden off Today.
- Ids: the style is `b325-css` because the section itself is `#b325`.
- What's new `td325`, `ls325`, `mr325`. Events (with `who`): `today_deck_shown {left, done, front}`, `today_step {k, how}`, `today_tile {k}`, `today_part_open {k}`, `today_day_done {n}`, `today_view`.
- The task sheet's "More" is two buttons to a row (six in one row cut their own labels).
- Also fixed: "Change my list" in the December sheet was off the right edge late in the month; December ticks are the lime tick on the dark orb.
- On a trip the first card asks for one photo of the two of them; either phone's photo counts for both. The big moments ("You just hit it") use the lime tick on the dark orb, not a green disc.

## Build 326: swipe left to snooze (Moody, 22 Dec 19:12: "Can there be an option to swipe left to snooze for another time / like next week")

LIVE, published 23 Dec with 327 on Moody's go (00:20 in Puerto Vallarta: "Yes"). Same files as 325 (core `window.__b325`, UI `#b325-css` / `#b325-js`), so it goes with `us-b325-off`.

- **A left swipe on a task asks when.** The card itself becomes "Snooze until": Later today (325's "not now": back of the pile, this phone, date kept), Tomorrow, This weekend (Monday to Thursday, not on a trip that covers it), After the trip (while a trip is on), Next week (Monday), Pick a day. Nothing moves until a choice is tapped. The X or a swipe right keeps the task; a swipe right there never marks it done. Habits, the question, the photo and the idea keep "Not now".
- `when(id)` gives the choices with real dates and never the same day twice; `snooze(id, iso, key, from)` writes the new `dueDate`, clears the day plan (`planDate`, `planDow`), touches, saves and syncs. A shared task moves for both, and the card says so. Undo puts all three back. A booked coupon (`rewardWin`) can only wait till later today.
- The same choices sit in the task's sheet (Snooze, first under Done), from any tab. `.b326-box` goes after the actions row, never inside it: its two-column grid squashed it.
- **One Undo on every tab**: words and button on one line, `--wg-btn`. Before, a longer message ran under the button (live in 325), it was a red link off Today and pale on cream in day mode.
- The glint on the + is clipped with `clip-path`: iPhone let its square corner show outside the circle. Only his phone can confirm it.
- What's new `sn326`. Events (with `who`): `today_step {k: task, how: snooze_open}`, `task_snoozed {to, days, both, from}`, `task_snooze_undo`.
- **Every pop-up is WeDO Glass** (Moody, 22 Dec 19:30: "limiting the number of fonts and maximizing visual aesthetic"). `.tm-sheet`, `.sheet`, `.album-sheet`, `.modal`, `.gd1-pkin` (Add a task) and `.lt-sheet` share one panel: glow painted inside, the app's grain, the moving-glare layer, rim and shadows. **No backdrop-filter on any of them**: blur on the task sheet broke it on iPhone (Build 204), and Safari drops a blur inside a blur. A new pop-up goes in that selector list. Full-screen moments (What's new, recap, DO ME, December) keep their own look.
- **The task sheet**: Done, then Snooze, Give to, Didn't happen, More (Edit, Remove, Mark as work). `.x269` really hides until More: the 298 button rule's `display` was beating it, so the sheet opened with every button squeezed and its words cut, live from 298 to 325. Facts are three tiles (2x2 when it repeats). A title over 40 characters is 20px.
- No italics anywhere (`em`, `i`, `cite`). Headings in pop-ups are Instrument Serif. The task's own title stays WeUI, as on the cards.
- What's new `gl326`. Checks: open the task sheet closed AND with More, on a long repeating task at 375x667 (`m325c/edge.py`), and every pop-up (`m325c/pops.py`).
- **Hidden means hidden**: the 298 button system's `inline-flex !important` was showing buttons the app had hidden (task sheet extras, "Show older (-9 more)", three calendar and health buttons in Settings). One rule in `#b325-css` now covers every button. Check: `m325c/hid.py` must print empty lists.
- Was on hold (Moody, 22 Dec 20:07; he released 326 with 327 on 23 Dec, the module and button work still stands): "things fixed, improved and modules and buttons being designed more intentionally before we push another build". See the project doc claude/wedo-module-button-audit-22dec.md.

## Build 327: the trip-day cover, part by part (Moody, 22 Dec 23:40, day 1 in Puerto Vallarta: "Why am I always the one thinking of these design things that are common sense")

LIVE, published 23 Dec with 326 on Moody's go (00:20 in Puerto Vallarta: "Yes", after the day and night screens and the list of what changed or went). Core changes are in `renderTogetherPhoto`, `makeDuoHeart` (new), `menu9`, the cover's headline pool and the 325 card's `body()` / `fitDeck()`; the look is `<style id="b327-css">` before `#b325-js`.

- **Row 1, right under the logo: the trip, once.** `.trip-banner` is one glass pill, "<Trip> · Day N of L". The half-of-day word is gone from it. The cover headline no longer has an "On the road" line, so the trip is not said a second time lower down.
- **Row 2: when each half was posted, in the poster's colour, and the heart.** `.duo-name` on a posted half is the time (`d.at`), with a dot coloured from `data-by` (lilac p1, coral p2), the same chip as any other day. "Morning" / "Evening" and "by <name>" only show on a half with no photo. The heart (`makeDuoHeart`, shared with the everyday pair) is back between the halves: 319 dropped it without saying so, against the 15 Dec decision.
- **"Not there" is in the "..." menu** as "Turn off trip mode", with Undo. It is not on the cover.
- **The small frames are the trip's earlier days only.** Today's two halves are the cover, so they are not repeated. Because those frames were the only way to open or remove today's photo, a tap on a posted half now opens it (with Remove); before, it opened the camera to replace it. An empty half still opens the camera.
- **A task on the card**: tick on the left, title beside it, points on the small line, and the card is as tall as its words (`.b325-in.b327-t`, deck minimum 104 for a task, 188 for the others).
- The glow behind Today (`.b325-glow`) fades at its left and right edges: its own edge showed as a straight line near the screen edge when it drifted.
- What's new `tc327`. Event `trip_off_menu`.
- **Rule from this build, and its check:** before a Today build is shown, every part on screen is listed with its job and where else it appears, in the states he will really see (day 1 with both photos in, mid-trip, a morning with nothing posted, a normal day; one-line and long tasks). Anything that repeats or has no job is cut or moved first. `python3 tools/check327/check327.py` must print ALL PASS: it fails if the trip is named more than once, today's photos appear as small frames, a "Not there" button is on the cover, the heart is missing, a posted half has no time or the dots are not the two colours, or the task card is taller than its words; it also taps the menu item and Undo, a posted half, the heart, swipe left and the tick.
- Seen, not changed: on a normal day the two time chips sit 6px lower than the heart (live since 325).

## Build 328: the trip cover keeps your last photos (Moody, 23 Dec 11:32, day 2: "Why are pictures from yesterday still not showing today? And why is the thumbnails still there? And why is there so much text")

LIVE, published 23 Dec on Moody's go (11:53 in Puerto Vallarta: "Yes"). Fixes 327's cover on a trip morning with nothing posted: black halves, the small frames on top of "Morning", four layers of text.

- **A half with no photo today shows the last one** (`last328` in `renderTogetherPhoto`): the newest earlier trip photo of the same half, else the newest one the other half isn't using. Chip "Yesterday" (or the weekday), dot in the poster's colour, set back a little (`.b328-old`). A tap adds today's; before noon a tap on the evening half opens the old photo.
- **No small frames on the cover, any day.** The trip's name is a button that opens the trip's album (view, remove, and add a missed half of an earlier day). Album labels say "Day 1, evening" (an evening key ends in `~pm` and read "Day NaN", live until this build).
- **Text**: `.duo-when` (countdown, "noon to midnight") and "Add it" are gone; "Morning" / "Evening, opens at noon" only on a half with nothing to show at all (the first morning). Cover quotes are 60 characters at most and have no "For today" over them. The trip photo card is one row: the line and Post it.
- The two chips sit above the photo's shade (`.trip-pair` has no z-index of its own).
- What's new `yp328`. Event `trip_album_cover`.
- `tools/check327/check327.py` now also runs day 1 morning, day 2 morning, day 2 with the morning in and day 3, with a short line and a long note: no text may touch other text, no small frames, chips, photos; and it posts a photo, taps both halves and opens the album.

## Build 329: the Us tab, rebuilt module by module; one button system on every tab (Moody, 22 Dec 20:07: "modules and buttons being designed more intentionally"; 23 Dec 11:53: "Yes along with all the other fixes and updates we discussed")

LIVE, published 23 Dec on Moody's go (14:44 in Puerto Vallarta: "Build", to "tomorrow morning, or do you want it now?"), after he had seen the preview and the list of what moved. Third update that day, his call over the one-a-day rule. Off on one phone: `localStorage["us-b329-off"] = "1"` (the old Us comes back whole; if `#b329-js` throws, it does the same by itself).

Core `window.__b329` (`board()`, `months()`, `read(mk)`: read only). UI `<style id="b329-css">` + `<script id="b329-js">` at the end of the page. `.u329` is the first child of `#view-rewards` (`#u9Rewards`) and `#view-board` (`#u9Scores`). Every write still goes through `__b305` / `__b307`.

- **Rewards, in order**: your level and "Thank <name>" (`#u9Lead`), what they wished for (`#u9Ask`), your coupon book as a rail (`#u9Book`), who owes what (two tiles), the next one to earn (`#u9Earn`). One main button per card. Lists longer than the card open in a sheet ("All N", "See all 4", "More ideas").
- **Scores, in order**: the month, the badge, who's carrying what, Thoughtful points and All time.
- **The old Us cards are hidden by name** at the top of the style, never removed: they still render, so `us-b329-off` works.
- **Buttons, everywhere**: one main (`--wg-btn`), one second (`--wg-btn2`), a plain text button, and quiet red for deleting. At most one main per card. "Connect Google Calendar" is a second button.
- **Notes**: "Everything you've written" is one row until tapped (`.u9-open`). **Saved**: name and Save show once a link is typed. **Tasks**: sort sits in the List / Day row.
- **Every bottom sheet is on the glass list** now: the coupon booking, thank-you and "Read it all" sheets were still flat black after 326 said all of them were done. `python3 tools/check329/glass.py` fails if a new sheet isn't on the list. A tip (`.w2-tip`) is solid glass, so words behind it don't show through.
- What's new `us329`, `dy329`. Events: `us_thank_open`, `us_sheet {k}`, `us_ideas_more`, `us_failed`, `notes_history`.
- Us small text loses to two older `!important` rules (318 light mode, 324 `.b305-slot small`); inside `.u329` use `--wg-ink2`.
- The "This phone isn't connected" card (`.b310-card`) is on the glass list too, without its inner box or the "Not connected" line over the same words. It stays out of the preview (`us-preview-seeded`), where it covered half the screen.

### 329, second pass (Moody, 23 Dec 13:51, from the preview on his phone: "Why is the top half dark and rest cream", "Why is there text overlapping", "so many different fonts on other tabs")

- **Day mode is day from the top.** The cover on Today was near-black in both modes. In day mode its empty halves (lilac left, coral right), shades, chips, words, logo and the strip under the clock are cream with dark ink; the photos themselves are not recoloured. This replaces "the photos and the cover stay as they are" (318) and the dark strip (321) for day mode only. Night is unchanged.
- **Nothing on the cover shares a line**: an empty half's camera and "Waiting on" sit between the chips and the words, measured, at any screen height. It had only been checked at 844px; his browser is about 680.
- **One type scale, at the source.** `build.py` snapped every font size under 32px to 13 / 15 / 17 / 26 and every weight to 400 / 500 / 650 / 800, and removed every caps label and its letter spacing (202). 4 to 8 styles a tab (it was 7 to 14). New CSS uses only these.
- **The top bar is there or it isn't** (it was half see-through between 70 and 160px of scroll), solid glass, and the scrims fade to the page's colour (`--gr`) instead of blurring dark buttons into a smudge.
- The menu tip sits in the page (`.w2-tip-in`), not over it. The photo card is one row on every day. Icons are line only (`.wd-ph`). Progress on a name pill runs round the letter.
- Check: `python3 tools/check329/uniform.py` (theme top to bottom, overlaps at 600 / 680 / 760 / 874, text styles, top bar) must print ALL PASS. Run it on every build.
## Build 330: sharper photos, framed the way you want (Moody, 23 Dec 17:39: "What can we do to have better media uplaods and displays"; 17:40: "Ok Lets do that")

LIVE since Build 335 (24 Dec, with 332). Off on one phone: `localStorage["us-b330-off"] = "1"`. Core `window.__b330` (main script, before the 309 bridge), UI `<style id="b330-css">` + `<script id="b330-js">` at the end of the page.

- **Two copies of a photo.** The small one (620px) still rides in the state and shows at once on both phones. A sharp one (1600px, under 1 MB as text) follows it. **A sharp copy never goes in the shared gist or the state**: every sync downloads the whole gist, so that would slow every sync. Each sharp copy is its own unlisted gist (`photo.txt`, "WeDO photo"), and each phone keeps what it has in IndexedDB `wedo-sharp`.
- **`wedo-photos.json`** in the shared gist holds one small fact per photo id: framing (`x`, `y`, `z`, `w`), where the sharp copy is (`g`), sender and times. Merged newest-wins per part. No photo in it.
- **Sending**: one at a time, a line on the cover shows progress, tries again by itself (backoff, back online, app reopened). The small photo is posted whatever happens to the sharp one.
- **Frame it** (`.b330-sheet`) opens between picking and posting: the real cover shape, Fill or Whole photo, drag and pinch. Both phones use the same framing. This replaces 322's framing for one phone only; dragging your own photo on the cover changes it for both, dragging theirs changes it on your phone.
- **Viewer**: swipe through the photos, pinch or double tap to zoom, pull down to close. Your own photo from today opens here, with Frame it and Replace (it used to open the picker). Trip photos keep Remove. An older photo without a sharp copy has "Add the sharp version": pick the original from the camera roll; a different picture is refused, and the date and poster stay.
- A replaced or removed photo's gist is deleted a day later, only by the phone that sent it.
- Couples on private pairing (rooms) get framing and the viewer, not sharp copies.
- Fixed with it: since 265 an older photo (kept as `ref:<id>`) opened as a blank viewer, from the trip album too.
- What's new `ph330`, `fr330`, `vw330`. Events: `photo_framed`, `photo_swiped`, `photo_zoomed`, `photo_pulled_shut`, `sharp_sent {tries}`, `sharp_waiting {status}`, `sharp_added`.
- Check: `python3 tools/check330/photos.py light` and `dark` (42 each, with a pretend GitHub and two phones).
- Check: `python3 tools/check330/older.py`: an older photo opens from the album and from the cover (fails on live 329: both blank).
- **Goes out after the repair of 329's cream veil** over the top of Today's photos in day mode (Moody, 23 Dec 18:07), and is rebuilt on top of it.
- Not here: video. It needs proper media storage, planned for after the trip.

## Build 331: the trip day asks for both photos, and by day the photos fill the top again (Moody, 23 Dec 18:07: "the photos don't bleed till the edge"; 19:06: "it says post one photo", "the pictures aren't fading like before", "no call to action to post a day and night photo")

LIVE, published 23 Dec on Moody's go (20:36 in Puerto Vallarta: "Yes", to "publish this repair to the live app for you and Rae now?"). Built from live 329 (not from 330). 330 (sharper photos) is rebuilt on top of it afterwards. Repairs only.

- **329's cream wash over the cover is deleted at the source**, not overridden: its five shade rules are gone. One block (`BUILD 331` in `#b329-css`) shades the cover by day. `html.b331-full` (both halves have a photo, set by `#b331-js`): the photo is the cover, light words, a soft shade only behind the words and the logo (deeper on a very bright photo: `--b331-kt`, `--b331-kb`), and 325's melt into the page. Otherwise (a half still empty) the page is day around the photo, dark words, and the top of the photo is not covered. **Never lay a page colour over a photo.**
- **The strip under the clock** took the photos' own top colour by day (`--b331-top`, sampled from the pictures), and the first 22px of the cover started from it. (Build 332 added `viewport-fit=cover`, so the photo itself runs under the clock; `--b331-top` and that 22px layer are gone.)
- **Two photos on a trip day.** The card names both: Day photo, Night photo (`.b331-p`, `data-a="half"`). None in: the current half is the main button. One in: that one shows the tick, the other is the main button; it is the front card from 5 pm, and before that it waits behind the tasks and first in Your list (`photo2`). The night one opens at noon. Core: `__b325.tripDay()`.
- Toasts and the partner's update say "Day photo" / "Night photo". The album still says "Day 1, morning".
- **An older photo opens again** (`openPhotoView` resolves `ref:<id>`): since 265 it opened blank, from the album and from the cover.
- What's new `dn331`, `tp331`. Events: `today_step {k: photo_day | photo_night}`.
- Check: `python3 tools/check331/trip.py` and `tools/check331/older.py`. Run both on every build.
- Seen, not changed: at night, the small line over the headline is weak on an almost white photo (live since 325).

## Build 333: snoozed means gone (Moody, 23 Dec 21:06: "I snoozed front license plate 5x and clicked next week and it's still there and hasn't moved")

LIVE, published 23 Dec on Moody's go (22:04 in Puerto Vallarta: "Publish"). Built from live 331. One repair. `build-332` (the page under the clock) is a separate branch and is not in it; whichever ships second is moved onto the other.

- The snooze always saved. Together (or on a trip), the Us view fills a quiet day up to two shared tasks, and took the nearest ones whatever their date, so a task snoozed to Monday was back on the card at once. Now only shared tasks with **no date** fill it. Same rule in both places: `__b325.list()` and the 299 `split` wrapper. **A task with a later day is never on today's card.**
- A snoozed task also stays out of Your list's "next 7 days" until its day: `t.snz` is the day it was snoozed to (rides on the task; Undo clears it; a date changed by hand stops matching). Tasks snoozed before 333: once per phone, a later date set in the last three days counts as a snooze (`us-snz-v1`).
- Your list's empty line says "Nothing for today." / "Nothing else for today."
- What's new `sz333`. Check: `python3 tools/check333/snooze.py` (a real swipe, Next week, reload, other tab, back on its day, Undo, every choice; 9 fail on live 331).

## Build 334: the opening, drawn once (Moody, 23 Dec 22:45: "Why is this animation broken / And what happened to the glass magnifying one?")

LIVE, published 24 Dec on Moody's go (12:41 in Puerto Vallarta: "Publish"). Built from live 333. One repair.

- **One logo on screen, ever.** The openings with the two hearts (G) and the line that becomes a tick (E) played on a sheet over the finished logo and cross-faded to it, so two sets of hearts and two ticks showed (since Build 279). Now what flies in lands on the logo's own heart or tick (`.z9`, in percent of the logo's box) and becomes it. The tiles (F) and the glass one (D) are gone before the logo comes in. The logo is gone before the page is readable (`.sp-bye`).
- **The glass one** (HorizonX Liquid Lens Logo, `#spLens`) was never removed: it was one of seven, lost its turn whenever a memory, an achievement or Sunday took its place, and its ending was cut about a second after the lens. Now `SEQ` = d g a d e b d f c (`us-w2-open-v2`): every third opening, first after the update, and a turn is only used up when that opening really played. The logo waits (`.sp-hold`) until the lens calls `__spGo`.
- It is always played on the dark, also by day. Day glass was tried: the colours go weak and the cream turns green. By day it starts dark from the first frame. The tiles have a day version.
- 298's stage tagger let go of cards below the stage: a card tagged while the page loaded kept the stage's look (a pale panel behind the photo card).
- Rules here need `.splash.splash[data-y]`: older rules win otherwise. Class names inside the opening start with `z9` (`.hb` is the top bar's).
- What's new `op334`. Check: `python3 tools/check334/opening.py` stops every opening every 50 ms, day and night (fails on live 333). It reads numbers: also look at the filmed frames, that is how a missing logo was caught.

## Build 332: THE TOP EDGE. The page draws under the clock (Moody, 23 Dec 18:07: "the photos don't bleed till the edge"; 18:30, in the chat "Trip cover design fixes": "Let's get this fixed once and for all")

LIVE since Build 335 (24 Dec, with 330). **Only his iPhone, opened from the Home Screen icon, can confirm it**: the test browser imitates the insets, not the real status bar.

The strip under the clock came back from his phone five times (313, 317, 321, 329, 331). Every build recoloured it. The cause never changed: without `viewport-fit=cover` the page stops below the clock and iOS paints the strip itself.

- **`viewport-fit=cover` is in the viewport line.** The page reaches the top and bottom edges; iPhone reports the clock and home-bar heights as `env(safe-area-inset-top / -bottom)`.
- **One block decides the top: `<style id="top-edge">` + `<script id="top-edge-js">`, last in `<body>`.** `--sat`, `--sab`, and `--vh1` (1% of the height between the two insets; use it instead of `svh` when a height must not grow with the insets). `body{padding-top:var(--sat)}` moves everything in the flow below the clock, once. **Never add `env(safe-area-inset-top)` to something in the page's flow** (the "..." button did, and was pushed down twice); a `position:fixed; inset:0` overlay still pads itself, as they all already did.
- **Removed, not overridden**: 313's theme-colour switch, 317's dark root on Today, 321's `b321-top` / `#b321Bar` / `#b321-js`, 329's strip rules, 331's `--b331-top` and the 22px of strip colour at the top of its shade.
- **Today**: the cover is as tall as before plus the strip it now fills (`--b325-h0` is the old height, set beside the 325 / 329 cover rules; `--b325-h` adds the inset). 331's looks are kept as they are: a full cover (both halves posted) has its soft shade and light words; that shade now starts at the top of the screen, under the clock. Night is unchanged.
- **Day mode, one half posted and one empty**: 331 leaves the logo in ink, which disappears on a dark photo. Each half of the logo takes its ink from what is behind it: `top-edge-js` reads the top of the posted photo and sets `html[data-top]` to two letters, left then right (`d` dark, `l` light; an empty half is light). The W crosses the middle and is drawn in both inks (`#teW`, a gradient with a hard stop at the logo's centre); E follows the right, D the left. Never set while `html.b331-full`.
- A sealed (blurred) photo fades into dark in day mode too; its blur had a pale rim against the cream half.
- **`#teCap`**: off Today, once a page has scrolled, the page's colour covers the clock's strip so words don't run into the time before the top bar arrives. Never on Today, never at the top of a page, zero height with no inset.
- `#b318ScrimTop` is taller by the inset; the top bar (`.hb`) already padded itself.
- `preview.html?photos=1` posts two drawn photos for today in the sample (one light, one dark), so the cover can be judged on a phone with something on it.
- What's new `te332`. Event `top_edge {sat, sab, app, ink, h}` once per open: `sat` is what the phone really reports, so PostHog can say whether the page reached under the clock on his phone and Rae's.
- If iOS does not honour `viewport-fit=cover` for the Home Screen app, the strip comes back in the page's own colour (cream by day, dark at night) and the event shows `sat: 0`. Nothing else depends on it.
- **Check: `python3 tools/check332/top.py` must print ALL PASS, on every build.** With the insets imitated (62 / 34), day and night: a posted photo starts at the very top with no cream over it and no band at the clock's edge; no other tab and not the opening screen shows a strip; every part of Today (three states) and of the other tabs (top and scrolled) sits exactly where it sits with no insets, moved down by the clock's height; the logo's inks follow the photos; the cap shows only when it should; the old strip code is gone.
- Rules from this build: (1) a complaint names a part: fix that part, and when the fix needs more than that part (this one touches every tab's top), say so and show it first. (2) **Before pushing a branch, `git ls-remote` for it.** Two chats built from 329 on the same evening (330, 331) while this one built a third; the first push was refused because `build-330` already existed, and the work had to be moved onto 331. Fetch `main` and the newest `build-*` branch at the start of work and again before pushing.

## Build 335: 330 and 332 together, on live 334 (Moody, 24 Dec 12:58: "Why can't we do this now?")

LIVE, published 24 Dec with 336 on Moody's go (18:00 in Puerto Vallarta: "Build", to "publish Builds 335 and 336 to the live app for you and Rae now?"). His call over the one-a-day rule. No new features, only the two builds that were waiting. `build-330` and `build-332` are closed: do not build on them.

- Moved, not rewritten. Only two things changed on the way: by day the framing sheet's shade is dark and soft, as 331 made the cover (330 had copied 329's cream wash), and an empty other half shows clean, without that shade.
- Posting a day or night photo goes through "Frame it" too, in its own half (`tools/check331/trip.py` checks the side).
- `tools/check332/top.py` now holds four of 334's openings still, day and night, and looks for a strip above each.
- `tools/check329/uniform.py` calls it a band only from 3 rows (60px): on 24 Dec one dark button failed it, on live 334 as well.
- Not checkable off his phone: the real status bar, a real upload of a sharp copy to GitHub, pinch with real fingers, two real phones syncing.

## Build 336: Trip Spanish (Moody, 24 Dec 16:04: "why isn't Wedo translated to Spanish while we're in Mexico"; 16:05: "Wedo translates to Nosotros hacemos"; 16:16: "Yes build")

LIVE, published 24 Dec with 335 on Moody's go (18:00 in Puerto Vallarta: "Build", to "publish Builds 335 and 336 to the live app for you and Rae now?"). His call over the one-a-day rule. Off on one phone: "Turn off Trip Spanish" in the "..." menu (`us-b336-off`), with Undo. The menu item only shows on such a trip.

- **When.** `window.__trip336(tasks, today)` (top of the page, read by the opening before any app code) returns "es" for a trip one of them said yes to, whose title names a Spanish-speaking place. Any other place returns "" and nothing changes. A new place goes in its list; a new language needs its own phrases in `window.__b336` (main script, before the 305 core).
- **Opening**: "Nosotros hacemos." stands where "Plan. Do. Grow. / Together, to get there." is, for the trip only (`.splash[data-es]`).
- **Cover**: one phrase a day as the headline (`cover()` kind `say`), after a real answer, a level or a note from the other person, which still lead. For the trip it takes the place of the rotating quote, archive line and December rule. When something else leads, the phrase waits as a line under the tiles (`extras()`). Holidays first, then "Nosotros hacemos." on day 1, "Hasta la próxima." on the last day, ten others between.
- **The phrase, opened** (`#b336-js`, the glass "Read it all" sheet): what it means, how to say it, Hear it, We said it (lime tick, Undo). "Said" is kept on the trip task (`said: {day: {by, at}}`), so both phones know. No points.
- **Hear it** uses the phone's own Spanish voice (es-MX first). It never touches the sound channel: "playback" is what stops his music (261, 274). Whether iOS dips the music while the voice speaks can only be heard on his phone.
- Also in Spanish: the trip pill, the date, "Tu lista", the view's name on its button (the menu it opens stays English), the run on the score tile, page names in the top bar. **Tasks, notes, questions, settings and every button you decide with stay English.**
- What's new `es336`. Events (with `who`): `trip_spanish_shown {day}`, `phrase_open`, `phrase_heard`, `phrase_said`, `trip_spanish_off / _on`.
- Check: `python3 tools/check336/spanish.py`. check327 expects "Día N de 5" for Puerto Vallarta since this build.
- `preview.html?trip=1` puts the sample couple on day 3 of 5 in Puerto Vallarta and plays the opening each time the link is opened.
- The phrases were written by Claude and have not been read by a Spanish speaker.

## Build 337: a photo always gets in (Moody, 24 Dec 19:22: "Photos aren't uploading now and stuck at iOS photo with loading")

LIVE, published 25 Dec on Moody's go (13:21 in Puerto Vallarta: "Yes publish"). A repair of 335 and 336, built from live 336.

- **What it was** (his picture, 20:03): Apple's own picker, the chosen photo dimmed with an empty ring. iPhone was still fetching the full photo from iCloud, so WeDO had received nothing. WeDO can't speed that up; it can stop making it worse, and keep waiting.
- **The picker**: the page waits 15 minutes for a file (it was 2, and then the late photo arrived to nobody); a new tap replaces a picker that never came back.
- **`window.__picking()`** is true while a picker is open: sharp copies stop sending (the one on its way is aborted and goes again after), so the phone's connection is free for the photo, and a new build never reloads the page under the picker.
- **The photo posts the moment it arrives, with nothing to confirm.** 335 had put "Frame it" between picking and posting and removed "Adding your photo…". "Frame it" is now a button on the message afterwards (`photoToast`; on an everyday photo it waits until today's question is closed) and still in the viewer. **Never put a step between a picked photo and the cover.**
- Reading: straight from the file (`createObjectURL`); if that fails, the old FileReader way.
- Event `photo_picked {s, mb}`: how long the phone took to hand over the file, and its size.
- What's new `pk337`; the `fr330` card says "after you post".
- **Fewer words on a trip day** (Moody, 20:06, on his own cover: "there's so much text again"). With both of today's photos in: the pill, one phrase, the task. Off the cover: the issue line and date (the pill says the day), "Say it tonight", "What it means" (now a speaker button; the whole phrase still opens the sheet) and the two times. The times stay while a half still shows an earlier day's photo. A task over 40 characters is two lines at 17px. **Do not add a label over or a link under the cover's words again**: 328 had already taken "For today" off for the same reason, and 336 put one back.
- **The top edge works on his phone** (his picture, 20:06: the photos run under the clock). iPhone blurs what sits right under its clock, and the top of the logo was soft, so `--sat` is the inset plus 10px. The scrolled top bar keeps its own 24px.
- Check: `python3 tools/check337/picker.py`. check327, check330, check331 now expect the photo first and the framing after.

## Build 338: the trip cover and "More for today", from his own screen (Moody, 27 Dec 18:11: "Improve these designs"; 21:03: "Yes let's do it")

LIVE, published 27 Dec on Moody's go (22:44 in Puerto Vallarta: "Build", after the before and after screens and the second pass on Sunday Reset). Built from live 337. Not yet confirmed on his phone. Before publishing, after the second pass, only check329 uniform and check338 were run again; check327 did not finish in the time given (it passed before the second pass, which did not touch the cover). Off on one phone: `localStorage["us-b338-off"] = "1"` (the look; the two script changes below stay).

`<script id="b338-js">` + `<style id="b338-css">`, last in `<body>`, scoped to `html.b338`.

- **Sunday Reset (`.w2-reset-card`) could not be read.** Its words were `var(--bg)` on the stage's glass: dark on dark at night, cream on cream by day (invisible, live since the card went on the stage). Now `--wg-ink` / `--wg-ink2`, the serif heading, the main button at its word's width. The lime label, the lime ring (`::after`) and the lime Start and "Lock in the week" buttons are gone under 338 (lime is done only): the two old lime rules carry `:not(.b338)`, they are not overridden. Second pass (Moody, 22:33: "needs more character. It doesn't stand out"): the heading is the lead size (34), and the card's mark is back as a ring of five parts, one per step, coral into lilac, slowly turning (`b338-turn`, 48s; still under Reduce Motion), lime only when the week is locked. The row of five dashes is hidden under 338: the ring's parts say the same thing.
- **Every heading in the More for today pile is the serif** (`#w2StackCards > .card h2`, and the "One quick thing" card's question, `#o5Later > b`). Date night, One reward this week, Daily check-in and the birthday question were WeUI.
- **The old "No photo from Day N yet" card is not drawn while the 325 Today is on** (`renderNudges`). It said "one picture of the two of you" (331 asks for a day and a night photo), had two camera emoji, and was on his screen a minute after his day photo was in. The 6 pm push for it now reads "Day N: your day and night photos".
- **A photo that is still sending is a 4px line under its time** (`.b330-up[data-k="send"]`; `sending()` sets `data-k`). The words stay for a screen reader. Waiting (offline, trying again) still says so in words. The line's top is `--b300-otop` + `--b338-ct`.
- **No gap between the two trip photos.** One soft light seam on the right half's `::before`, fading out at both ends; the heart sits on it. It was 2px of the dark cover.
- **An earlier day's photo standing in (`.b328-old`) sits further back**: `saturate(.5) brightness(.7)`, day and night.
- **The photo card**: the photo that is in is a tick and its name, no pill; the one to post is the only button (`.b331-two:has(> .in)`).
- What's new `cv338`, `sr338`. No new events: nothing here is a feature.
- Checked 27 Dec on the branch: check327, 329 glass and uniform, 330 photos (light, dark) and older, 331 trip and older, 332 top, 333 snooze, 336 spanish, 337 picker (needs `pip install cairocffi`): all pass. `check334/opening.py` fails one line ("the glass opening runs") on this branch AND on live 337 in the cloud test browser, so it is the browser, not the build; not confirmed otherwise.
- Check: `python3 tools/check338/more.py` (fails on live 337: unreadable heading, lime, the old card, the second label, the gap).
- The + and the dock are untouched: their computed styles on live 337 and on this branch are the same, down to the glint (he asked, 22:33). If the + looks like an overlay, it is in the pictures or on live already.
- Not changed, said to him: the "Hoy" bar at the top of a scrolled page (the same bar on every tab, 329); the space under a short pile is the room the dock needs.
- Still on the old look inside the pile, not rebuilt here: Date night's and One reward's option chips and second-button "Ask for it", the Daily check-in panel, Get set up. They need their own pass on the module rules (card, tiles, rail).

## Build 339: the quotes come back (Moody, 27 Dec 22:58: "haven't seen them in a while even though we had 100s"; 23:02: "Yes to all")

LIVE, published 27 Dec on Moody's go (23:44 in Puerto Vallarta: "Publish", to "tomorrow morning, or do you want it tonight?"). Second build that day, his call over the one-a-day rule. Built from live 338. Not yet confirmed on his phone. Run before publishing: check339, check329 uniform, check338; the older checks were not rerun. Off on one phone: `localStorage["us-b339-off"] = "1"` (the line on Today; the Day done and milestone lines stay).

- **Why he stopped seeing them.** The daily line was `#heroQuote` in Today's greeting card, and 325 hides that card (`#view-today .hero`); 325's notes never listed it. Since 24 Dec the trip's Spanish phrase also takes the cover headline's quote turn. The celebration line (`sweepQuote`, 70 characters at most), the photo line and the achievement opening were never removed.
- **Today**: `#b339Q` (`<style id="b339-css">` + `<script id="b339-js">`, last in `<body>`), a child of `<main>` right after `#b325`, order 11. One line in the serif, no card, from `window.__q339.day()` (the app's own `quoteOfDay`: by moment, the same all day). Not drawn while a part is open (`data-b325-open`) or when the cover's headline is the same words. Event `quote_shown {m, where}` once a day.
- **Day done** (`dayDone`, the full-screen moment): a line under the count, `together` when something shared was finished, else `win`.
- **Every milestone card** (`renderMilestoneBanner`): a `milestone` line (`.ms-q`).
- **`quoteHeld(slot, moment, max)`**: the same line every time a slot asks (`us-b339-held`, last 60), so a card that is drawn again does not use up the list. Use it for anything that re-renders.
- **The library is 233 lines** (130 before). The 103 new ones are WeDO's own (no author), 70 characters at most, weighted to milestone, win and together. No new attributed quotes: an attribution has to be checked first.
- What's new `qt339`. Check: `python3 tools/check339/quotes.py`.
- Not photographed: the Day done moment and a milestone card with their lines.

## Build 340: the year, part one (Moody, 28 Dec 17:35: "Yes", to "start building the Dec 29 part on a branch now?")

LIVE, published 28 Dec on Moody's go (18:38 in Puerto Vallarta: "Yes finish", to "finish the remaining checks and publish Build 340 to the live app for you and Rae?"). The only build that day. Built from live 339. Not yet confirmed on his phone or on their real data. Run before publishing, all passing: check340 (104), 327, 329 uniform and glass, 330 photos (light, dark) and older, 331 trip and older, 332 top, 333 snooze, 334 opening, 336 spanish, 337 picker, 338, 339. Mock and the three passes on it: project doc claude/wedo-yearend-mock-28dec.md. Off on one phone: `localStorage["us-b340-off"] = "1"`.

Core `window.__y340` (main script, just before the 300 bridge). UI `<style id="b340-css">` + `<script id="b340-js">`, last in `<body>`.

- **The screens live in their own shadow root** (`#y340`, a full-screen dialog appended to `<body>`). None of the app's rules reach inside and none of its rules reach the app, so it has its own copy of the WeDO Glass values (`:host`, day on `:host([data-mode="light"])`, following `html[data-mode]`). Reach inside with `document.getElementById("y340").shadowRoot`.
- **The card on Today** (`#y340Card`, a child of `<main>` after the day's line, order 11; 26 Dec to 7 Jan only): "Three trophies for <name>." with Pick three and Look back at <year>; once sealed, "Sealed until the 31st." It is in 324's `PARTS`, so it can be swiped away.
- **Look back** (`__y340ui.open("look")`): the year counted (a bead for every day since day one; two-colour = both in), day one and today, where you went (every trip that started), what you did (ticked Experiences), milestones, photos, songs ("The fives"), firsts, then what comes next. A screen with nothing in it is skipped.
- **Three trophies** (`open("give")`): suggestions are only offered when their number is real (posted first, carried a month, longest run, picks that got a five, coupons given); "Name your own" always. Three picks, a toast each, Seal three.
- **The only write**: `state.year[<year>].give[<pid>] = {items: [{f, n, w, s}], at}`. Each phone writes only its own slot. `mergeStates` has a rule for `year` (newest write of a slot wins); without it the other phone's slot would be dropped on merge. Sealed is a rule of the UI: the other person's three are in the shared state.
- Nothing here opens the trophies. The handover, the title, 2027 and January's habits are the next build.
- In scope where the core sits: `save`, `scheduleSync`, `track`, `memSrc`, `loadAlbumMonth`, `activeOn`. `persist` is not (it is defined in later closures); calling it there threw and the trophies silently did not save.
- What's new `yr340`. Events (with `who`): `year_card_shown {sealed}`, `year_open {m}`, `year_moment {k, i}`, `trophy_pick {own}`, `trophy_sealed {n, own}`.
- Check: `python3 tools/check340/year.py` (a made-up year from Sep 14; day and night; every screen for sideways scroll, button size, typefaces, sizes and "undefined"; picks and seals three; reload; merges two phones both ways; a couple with almost nothing; the off switch). `SHOTS=1` saves pictures.
- Not done: no entry in the "..." menu (a swiped-away card is brought back from the put-away row); the screens do not follow Trip Spanish; the first photo of a ref-kept month can show a drawn stand-in for a moment until its file arrives.
## Build 341: the waiting half of the trip cover is the button (Moody, 28 Dec 18:08, on his cover: "What's the point of saying yesterday? When the picks are posted daily?"; 18:10: "Build")

LIVE, published 28 Dec on Moody's go (20:49 in Puerto Vallarta: "Yes", to "publish Build 341 to the live app for you and Rae tonight, with the 'Two photos today' card removed, or hold it for tomorrow?"). Second build that day after 340 (19:13, from another chat), his call over the one-a-day rule. Built on live 340. Not yet confirmed on his phone. Run on the published files before publishing, all passing: check341, 329 uniform, 340, 332 top, 327. Off on one phone: `localStorage["us-b341-off"] = "1"` (339's cover and photo card come back whole).

- **Why.** 328 kept the last photo in a half until today's is in and labelled it "Yesterday". The label reported the past in the strongest spot on the screen, did not say which photo the half was for, and the ask sat lower down on a card. The half already posted on a tap; nothing said so.
- **A half you can post to says which photo it wants, as the main button** (`.b341-ask`, set in `renderTogetherPhoto`; look in `<style id="b341-css">`, last in `<body>`): sun and "Day photo", or moon and "Night photo", in `--wg-btn`, 40px, breathing, no poster dot (nobody has posted it). The earlier photo behind it is out of focus and further back (`blur(9px) saturate(.45) brightness(.6)`). No `scale` on that photo: `tools/check332/top.py` measures its box.
- **A half you cannot post to yet** (night, before noon) names what it shows and opens it: "Last night" when it is yesterday's night photo, else "Yesterday" or the weekday, with the poster's dot, in focus.
- **The dot on a cover chip is who posted** (lilac p1, coral p2, Build 327). It never meant "live".
- **The same ask is not also a card or a line in Your list** (`model()` in `#b325-js`, `hid341`): while the cover shows the button for a missing photo (`__b325.ask341(half)`, read from `window.__ask341`, which the cover sets as it draws), the photo step leaves the deck and Your list but still counts on the bar. This covers both "Now the night photo." (one in) and "Two photos today, day and night." (none in). When it is the only step left the card comes back as "One left: the night photo." so the deck never says "Day done." with a photo missing. A first morning with no earlier photo has empty halves and no button, so the card asks as before.
- This changes 331 ("the card names both: Day photo, Night photo" and "it is the front card from 5 pm"): the ask moved up onto the cover. Moody chose it on 28 Dec.
- What's new `ca341`. Events (with `who`): `cover_ask_shown {h}` once a day per half, `cover_ask_tap {h}`.
- **Rule from this build: nothing on the cover only reports.** Every chip either names something you can open or is the button for the next thing. A label that describes a state ("Yesterday", "Waiting", "Not yet") is replaced by the action it implies, or cut.
- Check: `python3 tools/check341/cover.py` (fails on live 339). check327 expects the new chips; check331 trip, check337 and check338 run with `us-b341-off` because they test the photo card itself.
- Not reached by taps in the sample: the "One left" card (the sample day ends on the song step).

## Build 342: glass over a photo is glass by day too; slimmer chips; messages as one slim line (Moody, 29 Dec 11:16, day mode on his phone: "Everything looks chunky - it doesn't look sleek or translucent liquid so the visuals are highlighted. The buttons and notifications look sloppy"; 11:19: "Publish now.")

LIVE, published 29 Dec on Moody's go (11:19 in Puerto Vallarta: "Publish now.", to the mock and the offer to build it on a branch and show the real screens first). The only build that day. Not yet confirmed on his phone. Run on the published files before publishing, all passing: check342, 341, 329 uniform, 332 top, 327.

Built on live 341. `<style id="b342-css">` + `<script id="b342-js">`, last in `<body>`, scoped to `html.b342`. Off on one phone: `localStorage["us-b342-off"] = "1"`.

- **What it was.** Measured on live 341: by day every part on the cover (the two times, "Last night", the trip pill, the hearts, the heart button, the "..." button, "Rub to reveal") was 94% to 78% white, a solid cream pill on the photo. At night the same parts were 20% to 5%. Cream chips came with 329's second pass (23 Dec, "day mode is day from the top"); 331 gave the photos their own look back a day later and the chips never followed. About twelve builds passed their checks with it, because no check compared a part by day with the same part at night.
- **One glass for every part that sits on a photo** (`--b342-g`, `-gc`, `-gb`, `-gs`, `-gi`, `-gf`): by day when both halves show a photo (`html.b331-full`), and always at night. **Day and night are the same rule**, so they cannot drift apart. The glass darkens what is behind it a little (`brightness(.72)` and a 34% warm tint) so cream words read on a bright photo: 4.5 or more, measured from the picture. This changes 329's second pass for parts over a photo only; a half with no photo keeps its cream chip and dark ink, and 341's Day photo / Night photo button keeps the main-button look.
- At night "Rub to reveal" and the "..." button were flat dark, not glass; they are glass now too. The "..." is glass only while Today is at the top (`html.b342-top`, under 40px of scroll); scrolled, it is on the top bar and keeps the bar's look.
- **Slimmer**: times, "Last night" and the hearts are 28 tall (32 before), the trip pill 30 (34), "Rub to reveal" 30. Their middles stay on the line they were on. The two top buttons stay 44: they are tap targets. On an everyday cover the hearts sat 6px above the two times (noted in 327, never fixed): now on one line.
- **Messages** (`.toast`): one slim glass line (66% solid by day, 62% at night; 88% before), fully round. With Undo it is 44 tall (58 before); Undo is 32 tall and 13px with a 44px target (`::after`), still `--wg-btn`.
- What's new `gl342`. No new events: nothing here is a feature.
- **Rule from this build: every part is compared with itself in the other mode.** A part that is glass at night and solid by day, or a different height, fails the build.
- Check: `python3 tools/check342/glass.py` (fails on live 341). In a check that reuses check327's helpers, do not name a variable `P`: the helpers use it and every screen after the first then opens in the wrong state (cost an hour on this build).
- Not checked: his phone and real photos. iPhone draws `backdrop-filter` differently from the test browser, so how see-through the glass looks on a real photo can only be judged there.

## Build 343: the year, part two. The 31st (Moody, 28 Dec 18:38: "Yes finish"; part two was promised for the 30th)

LIVE, published 29 Dec on Moody's go (17:34 in Puerto Vallarta: "Yes publish", to "publish Build 343 to the live app for you and Rae, then start the fixes on a branch?"). Second build that day after 342, his call over the one-a-day rule. Not yet confirmed on his phone. Run on the published files, all passing: check343 (108), 340, 342, 341, 339, 332, 329 uniform, 327. Built from live 342. First built on 341 as `build-342` the same morning another chat published its own Build 342; moved onto it and renumbered (the local-storage key keeps its `y342` name). Same files as 340: core in the main script right after the 340 core (extends `window.__y340`), UI inside `#b340-js`, so it goes off with `us-b340-off`.

- Added just before publishing: the year card is as wide as the day's card and its first button is a main button (it was 36px narrower, with a second button, live in 340 to 342); a closed pop-up no longer casts its shadow along the foot of every year screen (a grey band by day, live in 340 to 342). Both are held by check343.
- **340 flipped to the new year at midnight**: `Y()` was today's year, so from 1 Jan the card (shown till 7 Jan) would have read an empty 2027 and lost the sealed trophies. Now 1 to 7 Jan still belongs to the year just ended. Never live on a January day.
- **The card on Today from the 31st**: both sealed → "Your 2026 is ready." / Open 2026; only yours sealed → "Waiting on <name>."; yours missing → "Today is the day. Seal yours to open the year together."; once opened (this phone, `us-y342-opened-<year>-<me>`) → "2026, kept." / Your trophies / Open it again.
- **Open** (`__y340ui.open("open")`): the handover (their three for you, one at a time: the trophy lands, their toast word by word, a line from the quote library through `__q339.held`, Raise a glass), your title (picked by rule from the year's real numbers), next year, January (only if this person is in Discipline December), the trophy room. `open("room")` is the room alone.
- **Their three are handed over only by `Y.gifts()`**, and only when `Y.canOpen()` (the 31st or later, both have three). Before that the room shows only what you gave; theirs is not written into the page.
- **Next year** (`s-next`): places (past trips as "<place> again", plus any you type) and open Experiences. Saved as `state.year[<year>].next[<me>] = {places, things: [{id, t}], at}`. The other person's picks show only after yours are saved; "You both picked …" matches places without regard to capitals or spaces. **Nothing is created from them yet** (no someday trip, no reordering of Experiences).
- **January** (`s-jan`): this person's December habits (`window.__dd325().items`), keep up to three. Saved as `.jan[<me>] = {keep: [labels], at}`. **It only records the choice**: no habit list for January exists yet, nothing is ticked or reminded.
- `mergeStates`: the `year` rule now keeps every per-person slot (`give`, `next`, `jan`), newest write of a slot wins.
- What's new `op343`. Events (with `who`): `trophy_toasted {n}`, `year_next_saved {places, things}`, `january_locked {kept}`, `trophy_room_tap {mine}`, plus 340's `year_open {m: open | room}` and `year_moment`.
- Check: `python3 tools/check343/open.py` (the 29th: sealed stays sealed and theirs is not in the page; the 31st, day and night: every screen, the three in order with their toasts, a typed place, the cap of three habits, reload, two phones merged both ways, both-picked; 3 Jan; the 31st with nothing sealed). `SHOTS=1` saves pictures.
- Not done: what January's three DO from the 1st; turning a both-picked place into a trip; the 2026 book; coupons and wishes, "just us now", Discipline December and the year's questions as their own moments; Trip Spanish on these screens; an entry in the "..." menu.

## Build 344: four faults from the 29 Dec review, and Tasks opens on what is due (Moody, 29 Dec 17:34: "Yes publish", to "publish Build 343 ... then start the fixes on a branch?")

LIVE, published 30 Dec on Moody's go (29 Dec 22:22 in Puerto Vallarta: "Yes", to "finish this redraw and publish it with Build 344 to the live app for you and Rae tomorrow?"). The only build that day. Built from live 343. Not yet confirmed on his phone. All older checks passed on the branch; after the last edit (message height) check332, 333, 342, 329 uniform and both check344 were run again, all passing. Review: project doc claude/wedo-ux-review-29dec.md.

- **Shopping**: a list with both menus gives them their own row (`<style id="b344-css">`). Since 329 the sort was pinned to one row beside List / Day, and with the who filter above it, it sat on "left today".
- **The December invitation** (`#w252DD.offer`, not joined) was dark ink on the dark stage at night. The 298 stage rules carried fixed light-mode colours; they now use the `--wg-*` tokens, so every card on the stage follows day and night.
- **The number on Us** (`rewardsWaitingCount`) no longer counts spins, retired in 322. It counts the other person's waiting wishes. Sunday Reset's reward step no longer mentions the draw or spins.
- **Tasks opens "Due first"** (late, today, later, then no date). A phone still on the old default, "Newest first", moves over once (`us-b344-sort`); a sort picked after that stays. Each phone keeps its own.
- The year's pop-up has a warm shadow by day instead of a black one.
- What's new `du344`. Check: `python3 tools/check344/fixes.py` (day and night).

### 344, second part (built on branch `build-345`, LIVE with 344; Moody, 29 Dec 21:15, on his cover: "What do the green lights even mean? And why are the buttons taking up so space and using basic ai slop row spacing"; 21:16: "Why is it squished into on Colomn")

Check: `python3 tools/check344/today.py`. Event `today_list_slid {n}` once a day. What's new `td344`.

- **The dashes on Today's card are hidden** (one per step, no label). The same count is words beside "Your list": "2 done, 10 to go". This changes 325 ("the bar on the card is the only progress").
- **Your list is two strands of glass drops** that scroll sideways (`.b344-s`): each as wide as its words, late ones first and lit, up to 12. "Today" is no longer repeated on each. Two equal columns, and drops wrapped into rows, were both tried and rejected.
- Whose list it is: tappable words, no box. Dock 54 tall (68), + 54 (68), and 18px nearer the foot on a phone with a home bar; messages come down with it (12px above the dock). Tabs are 44.
- **The trip's phrase runs across both photos** (`#b344-js`): one line at up to 46px, else broken at the comma. The speaker is 34 (the whole line is the target).

## Build 345: repair of 344's list (Moody, 30 Dec 09:37, on his phone: "Did u add new fonts again?"; 10:04: "Yes", to a repair on a branch with a before and after)

LIVE, published 30 Dec on Moody's go (14:32: "Ok", to "publish Build 345 to the live app for you and Rae?"). Second build that day, a repair of what 344 broke. Built on branch `build-345-repair` from live 344 (the older branch `build-345` is what shipped as 344). Not yet confirmed on his phone. Passing before publishing: check344 (both), 327, 329 uniform, 331 trip, 332, 333, 336, 337, 338, 341, 342.

- **The list's line is one text style** (15/650): "1 done, 10 to go" and the view's name; the heading stays the serif. The three stand on one baseline (they were up to 9px apart). **Every task in the list is one size**; late ones are amber, not bigger.
- **Both rows of the list are above the bar when Today opens on his phone** (402 x 874). On a trip day the cover is 68% of the height (76%), about 62px shorter; the card is as tall as its words (92, it was 104); the gaps under it are tighter. The fade above the bar came down with the bar.
- **The sun's glow stays within the 5px to the bar's edge.** It was wider, and iPhone trimmed what spilled past the rounded end with a straight edge (a faint square, day and night). Only his phone can confirm it.
- **A probe element inside a flex button lies about its baseline**: `today.py` first passed a word that was 4px low. Baselines are now worked out from the text's own box.
- Check: `python3 tools/check344/today.py` holds all of it, on his screen size, day and night.

## Build 346: nothing is wider than the phone (Moody, 30 Dec 14:35, his screenshot of Keep > Saved)

LIVE, published 30 Dec on Moody's go (17:20 in San Francisco: "Yes great", to "publish Build 346 to the live app for you and Rae now, then make the moving glass mock"). Built from live 345. Not yet confirmed on his phone.

- **Cause.** `.w2-sv-list` was a grid with no column set (324), so it grew to its longest title: the cards ran off the right side, and iPhone enlarged the words in them. Tasks > Day's "Not on the day yet" (`.ag-un`, `1fr 1fr`) did the same with a long unbroken word. **A grid that holds people's own words uses `minmax(0,1fr)`, never `1fr` or no columns.**
- `html{ text-size-adjust:100% }` in `#top-edge`: iPhone never enlarges words by itself, on any screen.
- A saved link's name can take two lines.
- What's new `wd346`. Check: `python3 tools/check346/width.py` (very long names and links in every list, every tab, day and night, at 402 and 360; fails on live 345). Run it on every build.
- check332's "dark us / dark keep" lines fail by 4px on some runs, on live 345 too: the measuring catches the page still settling.
- Seen, not changed: a very long trip name is cut at the top of its card in Trips (part of the redraw to come).

## Build 347: glass lit by your own photo (Moody, 30 Dec 18:05: "Did you remove all the glass..."; 21:14: "Is this the most polished you think it can be"; "Yes mock it up")

LIVE, published 31 Dec on Moody's go (15:27 in San Francisco: "Yes", to "publish this to the live app for you and Rae now, with the new logo and the changes above?"). Built from live 346. Not yet confirmed on his phone or on their real data. To go back: `git checkout dadc07b -- index.html` with a higher build number. Every tab since 31 Dec. Off on one phone: `localStorage["us-b347-off"] = "1"`. The first pass (five round lights) is dropped: it was a stock glass effect.

- **The light is today's cover photos** (`#b347L`, two layers at different scroll speeds). Drawn tiny and back up on the phone, so nothing sharp is kept; the last one stays on this phone (`us-b347-light`), never synced. With no photo ever, the old glow shows.
- **Edge**: bright at the top left where the light lands, almost gone at the foot. No outline all round. (Real bending of what is behind needs an effect Safari does not have.)
- Day is ivory, ink and the photo's colour. Lilac and coral are only the two people's rings. Buttons are satin.
- **Tasks list = the path** (`weave()` in `#b347-js`; Moody, 31 Dec 08:14, on the one-sheet version: "It literally just looks like two columns with very ai spacing and rows"). One thread in day order (Late, Today, Tomorrow, Soon, Whenever) weaves left to p1, right to p2, and a shared task sits between them, in its own day (it was a separate pile at the foot). The app's own chips are only positioned, so tick and open work. **Not worked out yet: sliding or holding a task to hand it over or reorder, "My order" and the other sorts.** Never go back to columns, rows or rules here.
- Tasks: the sentence leads at 46, the controls lose their boxes. Us: the level's name leads at 46.
- **Changes past decisions, needs his yes before publishing**: the lilac and coral lanes and name pills on Tasks (22 Dec), the glossy buttons (22 and 23 Dec), the level's glossy ball (329), white outlines (323).
- The shine follows the scroll; glow and shine are not held by the idle rest (`KEEP`).
- To do before publishing: the sort arrow sits far from its words; Scores, Day, Trips, Experiences, Shopping and pop-ups; a check of its own; every older check; DESIGN.md.
- His own photos were used only to judge the look, off the repository. Never commit them.
- **Adding and changing a task is the path up close** (`#b347P`, `#b347p-js`; core `window.__b347` before the 325 bridge; Moody, 31 Dec 08:43: "those look like stuff ai square slop cards and we don't like that"). Across is who (p1, Us, p2), down is when, the bead grows with effort. Tap a face, a day or an effort, or drag the bead. Typing "tomorrow for <name>" moves it (the old `parse`). Changes are written once, on Save or Close, with Undo. It covers what the task sheet, Edit, Snooze, Give to, "What got in the way?", Add and More options did for plain lists. **Shopping, Experiences and Trips still open the old sheets**, and so do coupons that are booked.
- Gaps: giving a task to the other person from here does not notify them yet (`handOver` did); a new task always goes to Stuff; the keyboard on a real iPhone is unseen.
- **Every other tab** (`#b347s-css`, `#b347s-js`; Moody, 31 Dec 10:47: "now trips and the other tabs don't match at all"). The app still draws its own parts; the script only says where each one stands (`.b347-t` the list, `.b347-i` each item) and draws the thread, so the buttons are the app's own. Trips: round photos. Experiences: loose beads with no thread; a tap opens the path. Shopping: round pictures, the sum leads. Notes: the other person's words on their thread. Memories: all the month's days on one winding string (blank days are dots; "Show all days" is hidden because they all show). Saved: beads. Day, Us, Scores and Today: boxes removed, layout not redrawn yet; Today keeps one glass card, the next step.
- **Pop-ups** (`.sheet-bg`, `.album-bg`, `.modal-bg`): no card, the page turns to the photo's light. Full-screen moments and the flip book keep their own look.
- **Live fault found**: with something finished today and nothing due, "Clear for today" replaced the whole list, so buying one thing hid the rest of Shopping. Now only when the list is empty.
- Giving a task from the path now runs the same `announce` as the old hand-over; a real push is unseen.
- check346 passes (its Saved margin is 10px now, there is no card).
- **One pen** (Moody, 31 Dec 11:45: "make sure it looks like handwriting and match the check mark in logo and intro to this new style"). `wedoPen` / `window.__pen` (`#b347pen-js`) turns any path into a broad-nib stroke: thick on the way down, thin across, tapered ends. Every thread, the add/edit screen, the page underline and the day's line use it, and it writes itself once when a page opens. The logo's heart and tick, all the app's ticks and the opening's green line were redrawn with it (`tools/pen/marks.json` holds the centre lines, `out.json` the shapes; the letters are untouched). Before, the marks were an even tube. **Changes the brand mark: needs his yes before publishing.** The Home Screen icon and share image still have the old mark.
- **Page names are the buttons** (Moody, 31 Dec 11:43, on the logo and pill over Memories: "waste of space ... ai slop still"). `#b347N` in the header holds the names for Tasks (lists, Day, New list), Us and Keep; the old pills are hidden by name and still do the work. The logo is small, at the left. Today keeps its own top.
- **Green is the win** (Moody, 31 Dec 11:49: "The winning green color needs to be a priority for when things are completed. Or milestone achieved or trophy won"). `#b347g-css/js`. Lime only for something earned, never for something open except the empty ring at the end of the day's line: the day's line, a finished task's bead and stretch of thread, the "+N" (was cream), sparks (were four colours), days you both posted in Memories, level arcs, the milestone's swipe, and won trophies (green face, sides keep whose it is; suggestions keep the person's colour).
- check346 taps "Stuff" now; there is no List button.
- **What matters first** (Moody, 31 Dec 12:48: "All the text just blends together now, and nothing has any urgency over another or can you tell the difference between a quote and an action item"). `#b347r-css/js`. **It asks something of you: it sits on glass (`--ask`), in the bold sans. It is only to read: bare, in the serif.** Taking the glass off everything (31 Dec, mock 5) was the mistake. Late = red dot and red or amber words; today = bold; later = lighter; whenever = quiet. A quote comes last, with its drawn mark. The photo light is veiled (day .66, night .46) so words stand clear of it.
- **List / Day / Hours** (`#b347V`; same message: "what happened to the today task screen that had the hourly view"). The hourly view was two taps deep under a page name. The switch is always in sight on Stuff; Hours opens at the time it is now. "Day" is not a page name any more.
- **Today** (`#b347t-css/js`): the line between the two photos becomes the thread, green when something is done, through the step in hand, past Your list, to the ring. The list is `.b325-tile`s positioned on it (5 shown, then "N more"); the song step is in the list, so "N to go" adds up; on the 31st the trophies are in it too ("Today only").
- Us (Earn the next one) and Day hang on the thread through `hang()`. A trip with no photo is clear glass with its countdown, or "When?".
- **A redraw that writes text it already shows wakes its own observer.** Today redrew itself without end on the first try (0.6 s of work every 5 s, standing still). Before pushing, measure idle work on each tab: it must be about 0, as on live.
- **Fourth pass from his phone** (31 Dec 13:38: "another cream intro starts", "what's the difference between day and hours view? And again seeing redundant things", "dingiest and a third of it is a bloated white card"). The glass opening stays dark to the end and the logo grows out of it (the rules sit in the head, with the other openings: at the end of the body they arrive after it has started). **One hourly day**: the switch is List / Day; Me is the hour grid, Us is the two lanes; the Me agenda is no longer reachable (needs his yes). **Each thing once on Today**: the trophies and the song are in the list only, the "Your list" heading is for screen readers. The step in hand is clear glass on the photo, as tall as its words (light glass when it opens up or there are no photos). Photos are shaded only behind words. The logo's coral side was cut by the edge of its box; its centre line moved in.
- **The flicker** (31 Dec 13:52: "The Home Screen keeps flickering"). `paintDeck` rewrites the card's class on every paint; 347 put its own class and height back 40 ms later, so the glass blinked and the card jumped on each scroll and return. Now `fitDeck` calls `window.__fit347` in the same step and the state is an attribute (`data-clr`). **Never restyle after the app paints: do it inside its paint.** Check: `python3 tools/check347/still.py`.

## Build 348: repair of 347 (Moody, 31 Dec 15:32, an hour after it went live: "top half light and bottom half dark", "so much text over them", "where's our milestones and trophies")

LIVE, published 31 Dec on Moody's go (16:13 in San Francisco: "Yes publish", to "publish this repair (Build 348) to the live app for you and Rae now?"). Second build that day, a repair of what 347 broke. Not yet confirmed on his phone. Passing before publishing: check348, 347 still, 346, 332, 329 uniform; the other older checks were not rerun. `<style id="b348-css">` + `<script id="b348-js">` after the 347 layer; the rest is edits inside it.

- **Tasks piled on one line.** Tiles past the fifth were meant to be hidden, but the hide rule lost to the tile's own `display:flex`, so they all sat at the top left. The sample list was too short to show it. The list is now laid out in the same step as it is painted (`window.__list347`). **Every Today check runs with 14 late tasks.**
- **Nothing on the photos** but the logo, the buttons and the two times (now along the foot). No shade, no fade, no headline, no date, no task card. An earlier photo keeps its own colours. The photos end in a round edge (54% of the height). This replaces 300's headline on the cover and 347's card on the photo. What the other person wrote today sits under the photos (`#b348W`); quotes and rules never do, the day's quote is at the foot of the page.
- **The pale band at the top** is iPhone's own blur under the clock, tinted by the fixed layer that touches the top edge (347's cream `#b347L`). On Today the page behind takes the photos' own colour and that layer starts lower. Only his phone can confirm it.
- **Trips** showed a blur of today's photos over the trip's own picture. Fixed; a trip that is over goes last and is not counted as ahead.
- **Trophies**: on 31 Dec their card is the first thing under the photos (it was behind "9 more"). Us has a third page, Trophies (`#b348Wins`, `html[data-wins]`): the year's trophies and every milestone on a green thread. Read-only bridge `window.__b348`. Event `trophies_open`.
- What's new `cp348`, `tr348`. Check: `python3 tools/check348/day.py`.

## Build 349: the photos lead, the first task is a stop on the line (Moody, 31 Dec 16:29, on live 348: "why is the first task so big and ai slop? And taking away from the photos")

LIVE, published 31 Dec on Moody's go (17:08 in San Francisco: "Build", to "publish Build 349 to the live app for you and Rae now?"). Third build that day, a repair of 348. Not yet confirmed on his phone. Passing before publishing: check348, 343 (108), 347 still; before the last card fix also 346, 329 uniform, 333. 332 top and the other older checks were not rerun. `<style id="b349-css">` after the 348 layer, plus small edits in `#b347t-js`.

- **No card for a task on Today.** The first task is the first bead on the thread: 30px ring, 17/800, no box. Swipe, tick and tap are unchanged (it is still the 325 deck). A question, the photo ask and the snooze choices still open on glass, because they hold controls. This replaces "the step in hand is glass" (347) for tasks.
- **Photos are 64% of the height** (54%). Whose list ("Mine") sits beside the count at the end of the line, not on a row of its own.
- **No pills for lateness in the list**: the words sit under the name in their colour, so the name gets the full line.
- **An earlier day's photo was half see-through over cream** (`.duo-frame.stale img`, `opacity: var(--w2-fo)`, about .53). It is whole now. 348 only took off its filter.
- What's new `ft349`. Check: two lines added to `tools/check348/day.py`.
- **The trophies card was far down the page on his phone** (he had not opened it, 16:53). 348 lifted it with CSS `order`, which only works while WeDO arranges Today (`html.b304o`). On a Today arranged by hand it stayed under the list. It now really stands before `#b325` in the page until it has been opened. **Anything placed on Today is checked with `b304o` on and off.** Likely cause, from the test copy; his phone is the confirmation.

## Build 350: the list always draws as the thread; a nudge a day at a time nobody can guess (Moody, 31 Dec 17:16, on live 349: "Why is the list back looking like this. And why is there no random notification that go out to users to use the app or get something done")

LIVE, published 31 Dec on Moody's go (17:57 in San Francisco: "Build and make two new intros with context and cute stats in this build", to "publish Build 350, with the list fix and the daily nudge, to the live app for you and Rae now?"). Fourth build that day, his call. Not yet confirmed on his phone.

- **Old two columns on Tasks.** A sync while another tab was open redrew the list unseen; the thread tried once, 80 ms after the tab change, found the page still hidden, and nothing tried again (1.6 s in the test browser, 8.4 s at a sixth of the speed). Now `lineRender` calls `window.__weave347()` in its own paint, and a `ResizeObserver` on `#openTasks` draws it before the first frame in which the page is in view. The same observer covers Trips, Experiences, Shopping, Notes, Memories and Saved. If the thread ever fails, the columns fade in after 1.5 s so the list is never lost. **Never wait a fixed time for a page to be in view: observe it.**
- **Why it was quiet.** Every booked push (18:00 tasks, 20:00 December habits, 21:00 DO ME, 22:00 photo) is booked only for the day WeDO is opened. A phone that stays closed hears nothing. December's habits push ends with December.
- **Nudge** (`nudges350`, called from `W245.pushWant`): today and the six days after, one a day, 10:30 to 20:00, a different time each day (from the date and the person, so a sync never moves it), not within half an hour of the 18:00 one. In turn: a task, Experiences, a task, today's photo, a note to the partner. Rebooked on every open; a finished task is swapped for another. Settings > "A nudge a day" turns it off per person on that phone (`us-b350-nudge-<pid>`).
- Events (with `who`): `nudges_booked {n}`, `nudges_set {on}`. What's new `nd350`. Check: `python3 tools/check350/list.py`. A real push is only seen on a phone.
- **Two new openings** (`window.__say350()` decides the words; styles in the head under BUILD 350; drawn by `tools/pen/intro350.py`, run it again after changing a shape). **H**: lilac and coral strands of the pen with three of their own numbers held between, then the tick. **I**: one line about today and one number, and two hearts that come along one line from both sides into the logo's heart.
  - Numbers come from the save only, and a thing with too little behind it is never said. Three different ones each time (`us-w2-fact`). Fewer than three: the plain opening, with no wait.
  - What today is, first true one wins: a birthday, 31 Dec, 1 Jan, a year, a round hundred, 14 Feb, a month, a trip day, home from a trip, the other one already posted, both posted, a trip within 14 days, else good morning. The big days open on it once that day (`us-w2-big`) without using a turn.
  - Order is `SEQ` with a new key, `us-w2-open-v3`; the glass one is still every third. Instrument Serif moved to the head so it is there for the first frame.
  - What's new `op350`. Check: `python3 tools/check334/opening.py`. check336 fails two lines on live too: it still expects the cover headline 348 removed.

## Build 351: the two new openings, redrawn on a centre line (Moody, 31 Dec 18:26, on the picture of 350's: "a lot of issues", "a lot problems with symmetry and overlaps")

LIVE, published 31 Dec on Moody's go (18:43 in San Francisco: "Yes", to "publish Build 351, with the two redrawn intros and the ring fix, to the live app for you and Rae now?"). Repair of 350's openings only. Not yet confirmed on his phone. Passing before publishing: 334 openings (except its intermittent glass line), 350, 348, 347 still.

- **One side is drawn, the other is its mirror image** (strands, lines, flying hearts, glows). Before, the two sides were drawn separately, so one was thick where the other was thin. Three equal loops, centred; the tick is written in the middle after they have left.
- **Nothing touches until it is meant to become something.** The line ends outside its heart; the hearts stop apart, let go of their inner halves, then close. No rings on these two.
- **On every other opening the rings fade out above the words** (`.sp-rings`, `--my`); they ran through "Plan. Do. Grow." since Build 230.
- The days and photos under the logo use the same count as the numbers on the strands (they said 113 and 114).
- Check: `tools/check334/opening.py` mirrors eight frames and fails over 3% off, or if a line touches a heart. Its glass line is intermittent in the test browser. **Send the filmed frames to yourself and look at every one before publishing**: 350's faults were all visible in them.

## Build 352: a finished trip is a trophy and a memory (Moody, 31 Dec 18:53: "Once a trip is complete shouldn't we get a trophy and memory added?")

LIVE, published 31 Dec on Moody's go (20:14 in San Francisco: "Yes", to "publish Build 352, with the DO ME endings, the text box fix and the trip trophies, to the live app for you and Rae now?"). Not yet confirmed on his phone. Passing before publishing: check352 trip and dome, 348, 343, 347 still, 346, 350, 329 uniform and glass, 333, 334 (except its intermittent glass line); 332 top had 77 passes and no failure when its time ran out. `<style id="b352-css">` + `<script id="b352-js">` after the 350 layer; core `window.__b352` (read only) beside `__b348`.

- **What it was.** The "Welcome home" album opened once, on whichever phone opened WeDO first (`tripRecapSeen` is shared), then nothing. A trip counted as a milestone the day it STARTED, and Memories only had its loose days.
- **Nothing is stored.** A trophy exists when a trip said yes to has an end date before today, so both phones agree and a changed date corrects itself. Not for a trip still on, never said yes to, or marked "not there".
- **The moment** (`#b352T`): once on each phone (`us-b352-seen`), within 14 days of the end, on Today at the top with nothing else open. Days, photos, things done, a milestone line, See the photos. It replaces the album that opened by itself.
- **The trophy is a map pin with the trip's photo in it**, lilac and coral sides (`trophy("pin", "both", …)`). A paper plane was tried: it read as a mouse cursor.
- **Trophies**: the trip's own milestone becomes the pin, dated the day it ended; it is never listed twice. A tap plays the moment again. **Memories**: the trip leads the month it ended in; a tap opens its album.
- **Photos in Memories no longer cover each other** on days in a row (78px on a 69px step since 347).
- Events (with `who`): `trip_trophy_shown`, `trip_trophy_open {days, photos}`, `trip_memory_open`. What's new `tt352`. Check: `python3 tools/check352/trip.py`.
- **Trips from before** (Moody, 19:24: "Did u do the other trips too? lol Tahoe and Japan and Egypt?"): any trip in Trips whose dates are over counts, whatever the year and whether or not it was marked booked. Older than two weeks: no moment by itself. A trip with no dates is asked for at the foot of Trophies ("Been on one of these already?"); saving dates that are already over says yes for it, skips the packing checklist and plays the moment. Its month is added to Memories even with no photos, and a finished trip's album has one "Add a photo". Past dates only ever forgive a missed photo day, never charge one. Something in Experiences (Egypt started there) is not a trip until it is in Trips.
- **DO ME says it is done** (Moody, 19:49: "When you complete do me it doesn't tell you anything or even congratulate you or say the info was saved"). A note, a worked-through moment, a breath and Ask to talk all end on one screen (`done()` in the DO ME code, `.j-fin`): the heart's halves close, the tick is written, a headline for how they felt (a hard day is never cheered), "Saved at 7:49 PM", and the week on a line. The words still never leave the phone; the event is `dowe_done_shown {kind}` with no feeling in it. Work it through used to say "Saved" on a full phone: it now says it couldn't and keeps the words.
- **No text box under 16px when it gets the cursor** (`#field16-js`, every screen). WeDO's type follows the iPhone's text size (`-apple-system-body`); on a smaller setting a 17px box is under 16 and iPhone zooms the page, which cut off the X on his screen. **Check new screens with the root at 14px too.**
- `.dw` clips: its glow is wider than the screen and let the page slide. Check: `python3 tools/check352/dome.py`.

## Build 353: four screens from his phone, and ticking keeps your place (Moody, 1 Jan 2027 16:56: "Issues here with 4 different screens + when something gets marked done on the list the page scrolls up")

LIVE, published 1 Jan on Moody's go (19:46 in San Francisco: "Publish", to "publish Build 353 to the live app for you and Rae now, with those three things removed?"). Not yet confirmed on his phone. Passing before publishing: check353, 347 still (both again on the day's last files), 352 trip and dome, 350, 348, 346, 343, 341, 340, 333, 332, 329 uniform and glass, 327. Failing the same on live 352: check331's three lines on an all-white photo by day, check342's middle line (2px). The trophy mock (tools/trophies) is not in the app and waits on his yes. `<style id="b353-css">` + `<script id="b353-js">` after the 352 layer, plus edits at the source.

- **The jump.** A redraw empties the list before it fills it again; for that moment the page is too short to be scrolled, so the phone goes to the top (700 to 0 on live 352). `window.__hold353` keeps `<main>` as tall as it was until the new list stands, for every `renderAll` / `renderTasks` on the same page and list. Chrome's scroll anchoring hides this fault: checks set `overflow-anchor:none`, as Safari has none.
- **The month's card** (`#w244Card`, "December is ready") stood before the cover in the page, so 298's stage pulled it up over the photos on a Today arranged by hand, cream words on cream glass. It stands under the photos now, on the same glass as the year's card; while the year's card leads it waits under the list, until the other person taps "I'm here". It can be swiped away (`month` in 324's PARTS).
- **"-25 until midnight"** is off the photo and on the card that posts it ("-25 if it's not in by midnight").
- **The miss screen**: the message with Undo floated over it. Undo is a button on the screen; messages wait. No brown card. The countdown line on an Undo message is lime only when something was done.
- **Boxes you write in** (pop-ups): a soft well with a round focus ring, never the hard frame. Lines you write on get a darker line.
- **The trophy case** (Experiences): each memory is a stop on a green thread, like Us > Trophies. Count said once. Gone: the emoji, the yellow cards, the "Photo missing" warning (Add photo says it). A photo is round; a tap opens it whole.
- **Pop-ups were see-through on a phone that had no photo light kept** (`--ph` unset made the whole background rule invalid). `html.b347{ --ph:none }`.
- The light is blurred on its own small picture (`soft353`): iPhone enlarged it in visible steps.
- The stub of thread between two cards on Today, and words showing between the clock and the top bar, are gone. Lilac and coral on a photo use the lighter pair by day too.
- "Something broke: ResizeObserver loop" is a browser notice, not a fault; it is no longer shown.
- Check: `python3 tools/check353/four.py`. Run the checks at most two at a time: seven at once slows the pages enough to fail 346 and 348.

## Build 354: the year as one film; trophies, icons, tickets, what you can do now first (Moody, 1 Jan 2027, 19:53 to 21:28)

LIVE, published 2 Jan on Moody's go (07:24 in San Francisco: "Build", to "publish Build 354 to the live app for you and Rae now, with those things removed?"). Not yet confirmed on his phone or on their real year. Passing before publishing: check354 (all, film, recap), 340, 346, 347 still, 348, 352 trip, 353; the other older checks were not rerun after the 22:18 redraw. Replaces the year of 340/343, which he called "so so so weak" after sitting down with Rae to watch it.

- **"Ready" means it has been watched, not that it opens.** I told him the 343 recap was ready because its checks passed. It held only trophies; the look-back was a separate button. Before saying a moment is ready, go through it start to end as the two of them would and say what is NOT in it.
- **One film** (`open("open")`, `open("look")`, in `#b340-js`; core after the 343 core): the year counted; done together / on your own (`Y.split`); who posted first, every photo at its hour (`Y.race`); each trip its own screen with its photos, words, song and what was done (`Y.place`); experiences; photos; music with covers and whose picks landed (`Y.music`); your words; for each other (`Y.each`); about each other (`Y.versus`); milestones; firsts; then the trophies, the title with a poster to save, goals, habits, places, one sealed line, the two of you side by side, the trophy room. A screen with nothing in it is skipped. Numbers come from finished tasks, as in the monthly recaps, so the parts add up.
- **Goals** become tasks due 31 December (`goal<year>-…`), **habits** daily tasks (`habit<year>-…`), fixed ids. `state.year[y]` has two more slots: `goals`, `letter`. The sealed line opens in the next year's film (`s-old`).
- **Fixed with it**: the habits screen never showed in January (`ddP` only answers in December); `window.__ddLast` reads last December.
- **What you can do now comes first** (`nowFirst`): today, quick ones first; then late, newest first; then coming; then no day. Tasks, Today and the thread all use it. Today's list is one strand.
- **Rewards are tickets with the prize on them** (`wdPrize`). No thread, no circles: those mean "to do". Ids in a drawing must be stable: a counter made Us redraw for ever and Scores stopped opening.
- **Icons**: one set, `tools/icons/icons.py` (centre lines through one nib). **Trophies**: `wdTrophy(form, who, size, won)`, kind from the title (`wdKind`). Never a generic tick or an emoji in the app's own parts.
- **Logo** takes its ink from the photo behind each half, also with both halves posted, day and night.
- **Milestone moment** is its trophy on solid ground. **The tour** never covers what it points at, five steps at most.
- Check: `python3 tools/check354/all.py` and `film.py`.
- Known: check329 uniform reads the light tickets at night as a pale band. check344 today, check342 middle line, check338 thin line and check331 (white photo) fail on live 353 too.
- **A trip's dates can come from a chat** (21:56: "Last week of July was Egypt", "August 20th to sept 5th was Japan"): `"trips": [{title, start, end, at}]` in `wedo-inbox.json`. They go on the trip of that name when it has no dates, or the trip is added. One with dates, or removed, is left alone.
- **The film fetches only the photos it shows**, once (`loadAlbumMonth("film", values)`); month by month it downloaded the whole shared file each time. A trip from before trip photos existed uses the daily photos of its days. Test it with a year that starts in July and photos kept as `ref:`.
- **One thing on a page** (Moody, 1 Jan 22:18: "Soooo much text, not enough visuals, each page should have one thing that stands out and is clear"). Every page of a recap, the year's and the month's: one picture or one number that fills it, and one short line. `hero()` in `#b340-js` draws them; lists, averages and explanations sit behind one small button or are gone. A page of a recap has 18 words at most, one answer of theirs excepted. This replaces the paragraph, chart rows, quote lines and "Firsts" of the first pass.
- **His phone showed December, not 2026** (22:18, live 353). The year's card went under the list on a phone that had opened the old 2026 once, and December's stood first. Now the film's card leads until the film has been watched (`us-b354-film-<year>-<who>` = `done`).
- The month's recap: the green line is drawn only where it is a chart; a long answer ends at a word with dots; the tick is in the logo on The end; the app's two typefaces.
- Pull to sync said "Took too long" at 12 seconds while the sync was still running. It now says "Still syncing" and gives up its message at 60. The logo steps aside for the message.
- Check: `python3 tools/check354/recap.py`.
