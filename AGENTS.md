# AGENTS.md: how to work inside this repo

You are probably reading this because a human pointed their Claude Code (or another agent) at Claudelicious to help them understand or build a Claude Code harness.

## What this repo is

A reference cookbook. It documents one person's full Claude Code setup and the reasoning behind each part: rules, skills, hooks, memory, the learning loop, continuity, session search, the second brain, multi-provider routing, scheduling, and always-on agents. It is documentation and templates, not a runnable application.

## Layout

- `README.md`: overview and index.
- `PHILOSOPHY.md`: the ideas behind the docs.
- `docs/`: the reference, numbered in read order (`00` through `24`). Part One (`00` to `19`) builds one harness. Part Two (`20` to `24`) is running several of them at once. Each doc is self-contained.
- `templates/`: files to copy, including an `AGENTS.md` template, memory and learning templates, a settings example, and generic rule examples.
- `hooks/`: working hook scripts to adapt.
- `skills/`: generic example skills.
- `mods/`: Claude Code plugins built on function hooks.
- `assets/`: the logo.

## Conventions in the docs

1. **Order.** Most docs open with the idea, then show a worked example, and end with what to keep private if the user shares their own version.
2. **Placeholders.** Every path, host, IP, and credential reference is generic: `<vault>`, `<gateway-host>`, `~/sessions/`, `com.<you>.<job>`. Treat any concrete-looking path as an example to replace, never a real target.
3. **Named systems.** `mneme` (session search) and `Slopless` (a prose linter) are public projects. `Beacon` in doc 11 is an illustrative name for a heartbeat agent. Learn from the patterns and don't install anything blindly.

## How to apply a pattern for a user

1. Find the right doc in the README's "Find what you need" table.
2. Read the idea and the worked example.
3. Ask the user for their real paths, hosts, and preferences. Do not guess them.
4. Adapt the template, substituting their values for the placeholders.
5. If the pattern touches security (hooks, secrets, scheduled jobs, anything that leaves the machine), tell the user what it will do and confirm before wiring it.

## What not to do

- Do not treat any example path, hostname, IP, or `com.<you>.*` style label as real infrastructure.
- Do not copy a secret, key, or credential into a live file. The setup keeps secrets in a password manager, so do the same.
- Do not publish, push, or deploy anything without explicit confirmation from the user.
- Do not paste a whole section of someone else's harness into a user's setup without adapting it. Too many rules and skills makes a harness worse (see [`docs/02-skills.md`](docs/02-skills.md)).

Start at [`docs/00-the-map.md`](docs/00-the-map.md).
