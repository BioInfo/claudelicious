#!/usr/bin/env python3
"""PreToolUse / Bash hook: run gitleaks before any `git push`, ask before force-push.

Scans the commits actually being pushed for secrets, denies the push on a real
finding, and asks (rather than silently passing) when gitleaks is not installed.
Force pushes always ask, because the default posture here is no force push.

Requires gitleaks on PATH (e.g. `brew install gitleaks`).
Wire it on PreToolUse / Bash. See hooks/README.md.
"""
import json
import os
import re
import subprocess
import sys

data = json.load(sys.stdin)
cmd = data.get("tool_input", {}).get("command", "")

# Match `git push` as the start of any segment (start-of-string, newline, ;, &, |, (),
# with or without `-C <dir>` before the subcommand.
pushes = list(re.finditer(
    r"(?:^|[\n;&|(])\s*git\s+(?:-C\s+(?P<dir>\"[^\"]+\"|'[^']+'|\S+)\s+)?push\b(?P<args>[^\n;&|]*)", cmd))
if not pushes:
    print("{}")
    sys.exit(0)

is_force = any(re.search(r"\s(--force\b|-[a-zA-Z]*f[a-zA-Z]*(\s|$)|\+)", p["args"]) for p in pushes)
repos = {os.path.expanduser((p["dir"] or ".").strip("\"'")) for p in pushes}
if len(repos) > 1:
    print(json.dumps({
        "hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": "ask",
            "permissionDecisionReason": (
                "This command pushes from more than one repo, and only one can be "
                "scanned. Push them one at a time, or confirm to bypass."
            ),
        }
    }))
    sys.exit(0)
repo = repos.pop()
if not os.path.isdir(repo):                   # e.g. `git -C "$REPO" push`: the hook sees no shell variables
    print(json.dumps({
        "hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": "ask",
            "permissionDecisionReason": (
                f"Cannot find the repo at {repo} to scan it for secrets. "
                "Use a literal path, or confirm to bypass."
            ),
        }
    }))
    sys.exit(0)

# Scan git-tracked content, NOT the raw working tree. A `--no-git` filesystem
# scan flags gitignored, never-pushed files (.env.local, build dirs,
# node_modules) — false positives, since none of that reaches the remote.
# Git-mode scans commits instead. Scope to the commits actually being pushed
# (the range the upstream is behind HEAD): fast on big repos, and it won't
# re-nag a secret already in pushed history. No upstream yet (first push of a
# new branch) -> scan full history, which is correct for a first push.
log_opts = None
try:
    up = subprocess.run(
        ["git", "-C", repo, "rev-parse", "--abbrev-ref", "--symbolic-full-name", "@{upstream}"],
        capture_output=True, text=True, timeout=10,
    )
    if up.returncode == 0 and up.stdout.strip():
        log_opts = f"{up.stdout.strip()}..HEAD"
except Exception:
    pass  # any failure -> full-history scan below (conservative)

gitleaks_cmd = ["gitleaks", "detect", "--no-banner", "--redact",
                "--exit-code", "1", "--source", repo]
if log_opts:
    gitleaks_cmd.append(f"--log-opts={log_opts}")

try:
    res = subprocess.run(gitleaks_cmd, capture_output=True, text=True, timeout=45)
except FileNotFoundError:
    print(json.dumps({
        "hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": "ask",
            "permissionDecisionReason": (
                "gitleaks not on PATH — run a secret scan before pushing. "
                "Install (`brew install gitleaks`) or confirm to bypass."
            ),
        }
    }))
    sys.exit(0)
except subprocess.TimeoutExpired:
    print(json.dumps({
        "hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": "ask",
            "permissionDecisionReason": "gitleaks scan timed out after 45s. Confirm push manually.",
        }
    }))
    sys.exit(0)

if res.returncode != 0:
    body = (res.stdout or res.stderr or "(no output)")[-1500:]
    print(json.dumps({
        "hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": "deny",
            "permissionDecisionReason": (
                "gitleaks BLOCKED push: secret findings before sending to remote.\n"
                + body
            ),
        }
    }))
elif is_force:
    print(json.dumps({
        "hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": "ask",
            "permissionDecisionReason": (
                "Force push detected. Force push is off by default here. "
                "Confirm explicitly to proceed."
            ),
        }
    }))
else:
    print("{}")
