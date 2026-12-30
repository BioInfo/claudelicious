# hooks/

Four working PreToolUse hooks for Claude Code that stop recursive deletes,
injected commands, edits to secret files, and pushes with secrets in them.
[`docs/03-hooks.md`](../docs/03-hooks.md) has the reasoning.

| File | Event / matcher | What it does |
|------|-----------------|--------------|
| `block-rm-rf.py` | PreToolUse / Bash | hard-deny `rm -rf` at a command boundary; tells you to use `trash` |
| `injection-guard.py` | PreToolUse / Bash | ask before running any of four injection or exfiltration shapes (remote-pipe-to-shell, remote-pipe-to-interpreter, inline `ANTHROPIC_BASE_URL`, secret-source + outbound-sink) |
| `block-env-edits.py` | PreToolUse / Edit\|Write | hard-deny edits to `.env` files, exempting `.env.example`/`.template`/`.sample` |
| `gitleaks-pre-push.py` | PreToolUse / Bash | run gitleaks on the commits being pushed; deny on a finding, ask if gitleaks is missing or on a force push |

Time injection and format-on-save are plain shell, so they live inline in
[`settings.example.json`](../templates/settings.example.json) rather than as
files here.

## Wiring

Copy the scripts somewhere stable (e.g. `~/.claude/hooks/`) and point
`settings.json` at them. The matchers and the full hook block are in
[`templates/settings.example.json`](../templates/settings.example.json). The
shape of one entry:

```json
"PreToolUse": [
  {
    "matcher": "Bash",
    "hooks": [
      { "type": "command", "command": "python3 ~/.claude/hooks/block-rm-rf.py", "timeout": 5 },
      { "type": "command", "command": "python3 ~/.claude/hooks/injection-guard.py", "timeout": 5 },
      { "type": "command", "command": "python3 ~/.claude/hooks/gitleaks-pre-push.py", "timeout": 60 }
    ]
  }
]
```

## The five principles (from docs/03)

1. **Anchor at command boundaries.** Put `(?:^|[\n;&|(])\s*` in front of any
   command-matching regex, so the hook fires on the command and ignores the same
   string inside an echo or heredoc.
2. **Fail open.** Every hook exits clean on any internal error. A crashing guard
   that blocks all of Bash is worse than the risk.
3. **Ask, with two exceptions.** Deny only irreversible actions an agent has no
   reason to take (`rm -rf`, editing a secret file) and a confirmed secret leak.
   Everything else asks.
4. **Write tests for the hook.** List the commands that should fire it and the
   ones that must not, and run them before you deploy a change.
5. **Inject the time.** It's one line on every
   prompt.

## Before you share your own

The `local` test in section 2 of `injection-guard.py` decides which hosts count
as yours, by gateway name and private network range. Change it to match your
setup, keep the four detection shapes, and run `gitleaks` over this directory
before you publish.
