# WeDO (repo: moodyjones/Us)

This is the live app Moody and Rae use every day. `main` is published by GitHub Pages, so a push to `main` reaches both phones.

## Rules

- Never change `index.html` on `main` without Moody's explicit go in that turn. Describe or mock first, build on a branch, test, then ask.
- Bump `BUILD_NUM` on every build that ships.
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
- A task is not "in WeDO" until a phone has synced. Say "in the inbox, arrives on next sync".
