# WeDO (repo: moodyjones/Us)

This is the live app Moody and Rae use every day. `main` is published by GitHub Pages, so a push to `main` reaches both phones.

## Rules

- Never change `index.html` on `main` without Moody's explicit go in that turn. Describe or mock first, build on a branch, test, then ask.
- Bump `BUILD_NUM` on every build that ships, and the `<meta name="wedo-build">` line at the top of `index.html` with it (Build 295+: phones read only that line to see if there's a new build).
- This repository is public. Anything committed here, in any branch, can be read by anyone and stays in the history.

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

## Build 296 layer (Atelier)

The look-and-feel layer is the last `<style id="b296-atelier">` + script before `</body>`. Every rule is scoped to `html.b296`. To switch it off on one phone, set `localStorage["us-b296-off"] = "1"` and reload. Build 295's idle rest (`html.b295-rest`) pauses looping animations after 6 quiet seconds; new looping animations should expect that.

## Build 297 layer (Atelier, every room)

Build 297 carries the 296 look into every view. It is the block between `<!-- b297:start -->` and `<!-- b297:end -->` just before `</body>`: `<style id="b297-atelier">` plus a small script. Every rule is scoped to `html.b297`, which the script sets only when `html.b296` is on. To see the 296 look on one phone, set `localStorage["us-b297-off"] = "1"` and reload; `us-b296-off` switches both off.

- The header sky (`header::before`) reaches down to just under each view's own switch. The script measures that and sets `--b297-cap` on `<html>`. A new view with a switch under the header needs no extra CSS if the switch is `#dpSwitch` or a direct `.w2-sub` child of the view.
- Older rules carry a lot of `!important`, so the layer's selectors repeat `.b297` five times to win. Keep that prefix on anything added to the block.
- No looping animations were added. Anything new that loops must pause under `html.b295-rest`.

## Preview without touching the live app

`preview.html` opens whatever build sits beside it with made-up sample data (Sam and Alex). It refuses to seed on any `github.io` address, where it only forwards to the app, so it can never touch the live data. It needs a host that serves this branch as a real web page from its own address (a separate static deploy of the branch). `raw.githack.com` is not usable: it shows its own warning page with ads before the app.
