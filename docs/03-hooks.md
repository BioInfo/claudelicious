# 03. Hooks

A rule in a config file competes with the model's habits, and under load it can lose. A hook is a script that runs every time, before or after a tool call, whatever the model intended.

You need more hooks as you give the harness more freedom. With a broad allowlist (`Bash(*)`, auto-accepted edits, live web access), the realistic threat is an injected instruction from a web page, a repo file, or an MCP response that chains an allowed command into something you didn't ask for. A hook can block that command or ask you first.

---

## <a id="time-injection"></a>Inject the current time

The model doesn't know what day it is. Its training has a cutoff, and left alone it will reason as if the date is sometime in its past. That breaks date math, "latest" lookups, and anything else that depends on the date.

One hook fixes it. In `settings.json`:

```json
"UserPromptSubmit": [
  {
    "matcher": "",
    "hooks": [
      {
        "type": "command",
        "command": "echo '{\"hookSpecificOutput\": {\"hookEventName\": \"UserPromptSubmit\", \"additionalContext\": \"Current time: '$(date '+%A, %B %d, %Y %I:%M %p %Z')'\"}}'"
      }
    ]
  }
]
```

The empty matcher means it fires on every prompt. `$(date ...)` runs when you submit, and the result is in context before the model reads your message.

You can do the same for web search. When a query has no year and no "latest" or "today" in it, a `PreToolUse` hook on the search tool adds the current year so you don't get stale results:

```
PreToolUse  →  WebSearch  →  if no temporal anchor in query, append current year
```

---

## The guards

These run on `PreToolUse` and stop actions that can't be undone or that look like an injection.

**Block recursive deletes.** Deny any command that runs `rm` with recursive-force flags. The regex is anchored to a command boundary (`(?:^|[\n;&|(])`), so it fires on `rm -rf`, `sudo rm -rf`, and `&& rm -rf`, but not on `grep "rm -rf"` or a heredoc that contains the string. Without the anchor, the hook gets in your way all day.

**The injection guard.** This one asks you to confirm and never denies outright. It looks for:

- a remote pipe into a shell: `curl ... | sh`
- a remote pipe into a bare interpreter: `curl ... | python3` with no fixed script
- an inline `ANTHROPIC_BASE_URL` pointed at an external host, which can leak an API key
- a secret source and an outbound call in the same command: an SSH key or password-store read combined with `curl`, `nc`, or a request library

It's tuned to leave the legitimate versions alone: a curl to your own gateway, sourcing a local env file, an authenticated `ssh` or `rsync`. It asks because now and then you do want to run one of these.

**Block secret files.** Deny edits to `.env` and `.env.<anything>`, except `.env.example` and `.env.template`. Secrets belong in a password manager. The exception lets you keep committing a placeholder template.

**Scan before push.** On any `git push`, run a secret scanner in git mode over the commits being pushed (`{upstream}..HEAD`). Scanning only those commits is fast, skips ignored build files, and doesn't flag secrets that are already in pushed history. A finding denies the push. If the scanner is missing, the hook asks and tells you how to install it.

---

## <a id="deny-then-inject-making-a-rule-actually-fire"></a>Deny, then inject

A model can read a rule in its system prompt and still skip it when there are enough other instructions around, and nothing tells you it happened.

A `PreToolUse` hook can fix that. Deny the first action that the rule applies to, put the rule's full text in the denial reason, and let the model try again. The retry succeeds, and by then the model has read the rule right when it needed it.

It has to be a deny. If you inject context while allowing the call, the action has already happened by the time the model reads it. A deny stops the call, so the model reads the rule before it retries.

I had a standing instruction to run the doc linter before finishing a write. It was loaded on every turn, and it was skipped the same way two days running. I moved it into a deny-then-inject hook on the first doc write of the session, and that fixed it right away.

If you've caught the model skipping the same instruction twice, write one small `PreToolUse` hook for it.

---

## Format on save

A `PostToolUse` hook on file edits runs the formatter for the language: prettier and eslint for JS and TS, ruff for Python, gofmt for Go, rustfmt for Rust. Each one ends in `|| true`, so a missing tool never blocks anything.

When the context window gets summarized, a `PostCompact` hook puts back what has to survive: the project's continuity file, the session's next steps, and the standing rules. See [06](06-continuity.md).

---

## Five principles

1. **Anchor at command boundaries.** Put `(?:^|[\n;&|(])\s*` in front of any command-matching regex, so the hook fires on the command and ignores the same string inside an echo, a heredoc, or a replay payload.
2. **Fail open.** Wrap the logic in try/except and exit clean on any internal error. If the hook crashes and blocks all of Bash, you can't work.
3. **Ask, with two exceptions.** Deny only irreversible actions an agent has no reason to take (`rm -rf`, editing a secret file) and a confirmed secret leak. Everything else asks.
4. **Write tests for the hook.** List the commands that should fire it and the ones that must not, and run them before you deploy a change. Twenty named cases will catch the false positive before it derails a session.
5. **Inject the time.** It's one line on every prompt.

---

## Wiring (settings.json)

| Event | Matcher | What runs |
|-------|---------|-----------|
| `SessionStart` | startup/resume/clear | mint the session journal, inject the last handoff (see [06](06-continuity.md)) |
| `UserPromptSubmit` | all | inject `Current time: ...` |
| `PreToolUse` | Bash | block-rm-rf, injection-guard, gitleaks-pre-push |
| `PreToolUse` | Edit/Write | block-env-edits |
| `PreToolUse` | WebSearch | append current year when ambiguous |
| `PostToolUse` | Edit/Write | format on save |
| `PostCompact` | auto/manual | re-inject continuity state |

Working versions of the guard scripts are in [`hooks/`](../hooks/).

---

## If you share yours

The injection guard treats localhost, a private network range, and hosts named like your own gateway as local. Change that test to match your naming, and keep the four shapes. Take out any real path, host or credential, and run gitleaks over the `hooks/` directory before you publish it. In a deny-then-inject hook, the rule text you inject may be private too.
