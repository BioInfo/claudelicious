# 17. Settings

You can leave most of `settings.json` alone. The defaults are fine, but a few changes affect the whole session: how hard the model works, what it can do without asking, and what runs on every turn.

There's a full working example in [`settings.example.json`](../settings/settings.example.json) and in [`templates/`](../templates/settings.example.json).

---

## Effort

The effort level sets how much work the model puts into each turn, from low to maximum. Higher effort does better on hard problems, can overthink simple ones, and spends more of your budget. Whatever you set as the default applies to every turn, and most turns are simple. Keep the default modest and raise it for a hard task.

For one hard problem, use a per-session override or a keyword in the prompt.

---

## What it can do without asking

The permission mode sets how often the session stops to ask.

- **Ask on everything.** The agent stops before each edit, command or outside call.
- **Accept edits.** File edits inside the project go through without a prompt, and outside actions still pause. This is the practical day-to-day mode once you trust the setup.
- **Auto mode.** It approves the safe actions and pauses on the risky ones. Use it for long unattended runs where you gave it full context up front.

The `permissions` block holds an allowlist and a denylist. Allow the read-only commands that should never prompt (status, diff, list, search), and deny the few dangerous ones. The denylist has limits. A long or chained command can slip past a simple deny rule, so anything that must never happen needs a [hook](03-hooks.md).

---

## What runs automatically

The `hooks` block in the example wires up:

- **On session start**, a script that creates the session journal and adds the last session's open items. See [continuity](06-continuity.md).
- **On every prompt**, the current date and time. The model doesn't know what day it is and will guess wrong with confidence. I'd add this hook first.
- **Before a web search**, a small rewrite that adds the current year to a query with no date, so "latest framework version" doesn't return last year's answer.
- **Before a tool runs**, the safety checks: block a recursive delete, ask before piping the internet into a shell, scan for secrets before a push, refuse edits to environment files.
- **After a file edit**, a formatter for that language.
- **After a compaction**, a script that puts back the working state the summary dropped.

[Doc 03](03-hooks.md) covers the scripts. Register them in the `hooks` block.

---

## Smaller keys worth setting

- Point the built-in memory at your own store, so notes land where the rest of the harness reads them (see [memory](04-memory.md)).
- Set a cleanup period for old session transcripts, or the projects directory grows forever.
- Turn on the turn-duration and git-instruction flags to see how long work took and keep commits consistent.
- Add a status line if you want to see context use at a glance.
- Declare MCP servers once here, so you don't set them up per session.

---

## Where settings live

A user-level file applies everywhere, and a project-level file overrides it for one repo. Keep personal preferences at the user level, and put project permissions and hooks in the project file.

---

## Before you copy or share

The example uses placeholder paths (`<path-to>/...`, `~/.claude/hooks/...`). Change them to yours, because a hook path that points nowhere fails without telling you.

Don't publish your real MCP server block. It names the systems you connect to, and some entries carry tokens or private endpoints.
