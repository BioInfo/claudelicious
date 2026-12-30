# 01. Rules and context

This layer loads every session, before you type anything. It tells the agent who it's working with, how to behave, and what the house style is.

---

## The attention budget

Every standing instruction costs attention on every turn, whether the turn needs it or not. A rule that helps one task in fifty still loads for the other forty-nine.

Keep the top file short. It holds the few things that always apply, plus an index of where the rest lives.

A rule belongs in the always-loaded layer if it's relevant most of the time. Everything else moves down a layer. Cut rules that rarely apply or that conflict with another rule. You don't need a target line count.

---

## The hierarchy

Context is layered, from most general to most specific. Each layer inherits from the one above:

```
user-global     applies everywhere you work
   │            (who you are, your conventions, your defaults)
   ▼
machine-local   per-host facts
   │            (this box's role, paths, what runs here)
   ▼
project         per-repo
                (this codebase's conventions, commands, gotchas)
```

The filename at every layer is `AGENTS.md`, with `CLAUDE.md` as a symlink to it for tools that still look for the older name.

A project file overrides a machine file, which overrides the global. The agent assembles the stack for wherever it's working, so a session in one repo gets that repo's conventions on top of your global defaults.

---

## Progressive disclosure

The top file can stay short because detail lives in files that load when they're relevant:

- **The global file** has your identity in a few lines, your hard defaults, and an index of the rule files below it. Anything longer than a couple of lines gets its own file and a one-line pointer.
- **Rule files** (`rules/*.md`) each cover one topic: code and doc conventions, security, model selection, scraping. They auto-load, but keeping them separate keeps the global file readable.
- **Skills** load in two steps. A skill's body is short, and its reference files load only when the task reaches that branch (see [02](02-skills.md)).

---

## What belongs where

- True everywhere, every session, and short → the global file.
- A topic with depth (security, model routing) → its own rule file.
- True only on this machine (a path, a host role) → the machine file.
- True only in this repo (a build command, a convention) → the project file.
- A specific fact you learned once → [memory](04-memory.md).

People often put facts in the rules files. Rules are for behavior. Put facts in memory. When facts go in the always-loaded rules, that layer bloats.

---

## Cutting rules

Each new rule seems to help, so the pile grows. The agent follows a short set more reliably.

---

## If you share yours

Your global file has your identity and defaults in it, so share a cleaned-up skeleton like [`templates/AGENTS.md.template`](../templates/). Rule files on model selection, security or scraping are usually fine to share once you take out the host details.
