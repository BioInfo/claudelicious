# 04. Memory

A model has no memory between sessions, so the harness gives it one. It's a folder of plain markdown files, one fact per file, with a one-line index. You can open everything with `cat`.

---

## What it looks like

```
memory/
  MEMORY.md            # the index: one line per memory, loaded every session
  MEMORY-archive.md    # older index lines, moved here when MEMORY.md fills
  feedback_*.md        # corrections and lessons
  project_*.md         # current state of a piece of work
  reference_*.md       # stable facts about your tools and systems
  user_*.md            # your preferences and identity
```

Every file has frontmatter:

```yaml
---
name: <kebab-case slug>
description: <one line that stands alone without the body>
metadata:
  type: feedback | project | reference | user
---
```

The `description` is what a future session reads first to decide whether the file is relevant, so it has to make sense without the body.

---

## Keep the index short

`MEMORY.md` loads at the start of every session, so it holds one line per memory and nothing else:

```markdown
- [feedback_backup_heartbeat.md](feedback_backup_heartbeat.md) — gate the success
  heartbeat on the whole pipeline, not just the last step. See [[reference_backup]].
```

The detail lives in the file the line points to, and it loads when a session needs it. A short index leaves [more attention for the task](../PHILOSOPHY.md). When the index gets too long, old lines move to an archive file. They're never deleted.

---

## Four types

The type tells you how to write the body.

| Type | Holds | Body |
|------|-------|------|
| `feedback` | a correction or lesson from a mistake | the rule, then **Why** (the failure that produced it), then **How to apply** (prescriptive steps) |
| `project` | the live state of a piece of work | freeform, organized by phase: what shipped, what is open, where to resume |
| `reference` | a stable fact about a tool or system | dense and factual, present tense, no Why/How needed |
| `user` | a preference or identity fact | a declarative statement |

`feedback` is the most useful one. A correction without a "why" tells the next session what to do and leaves it guessing about when.

```markdown
[The rule, in one present-tense paragraph.]

**Why:** [The concrete failure. Date, system, what broke, what the wrong move was.]

**How to apply:** [Numbered steps specific enough to act on cold.]
```

---

## One fact per file

Two lessons from the same session become two files. Later, when something is resolved or replaced, you can mark that one file as resolved, update its index line, and move on. If a file holds three unrelated facts, you can't retire one without losing the two that are still true, so the outdated one stays in.

---

## Links between notes

Files link to each other with `[[basename]]`, by basename so the links survive folder moves. A feedback file links to the reference it corrects, and an index line links to a related note. Over time this gives you a small graph that search can walk. When a hub note comes up in a search, the system can follow its links and show the notes around it (see [08](08-second-brain.md)).

---

## Curation

Without maintenance the index grows, the system truncates it, and your newest memories get cut. So a regular pass trims it: shorten long lines, archive old ones, never delete content. I have a curator routine that does this. A separate reader lets a session ask "what do I know about X" across memory, learnings, and rules without grepping four folders.

---

## If you share yours

Share the schema, two or three cleaned-up examples, and the templates in [`templates/memory/`](../templates/memory/). Keep the folder private. A `user_*` file is personal data by definition, so never publish one.
