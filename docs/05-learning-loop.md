# 05. The learning loop

[Memory](04-memory.md) keeps a session from repeating yesterday's mistake, but a note that says "do not do X" sits there forever while the skill or rule that produced X stays the same.

The learning loop fixes the cause. Every correction writes a memory note and a work order:

| | Memory | The learning loop |
|---|--------|-------------------|
| Writes | a note | a work order |
| Says | don't repeat this | here is the file to edit so it stops happening |

The work order names a **promotion target**, the specific skill, rule, or agent file to change.

---

## The entry

```
## [LRN-YYYYMMDD-NNN] <type> | <one-line rule>
Status: pending | promoted | resolved
Cause:  skill-body | skill-trigger | skill-permission | environment
Summary: what happened and the durable rule
Promotion target: <exact file + what to change>   (or DONE: <the edit made>)
Related: <source memory file>
```

The loop uses the cause and the promotion target to pick the edit.

---

## Name the cause first

It's easy to edit the first plausible file and miss the cause. Put every failure into exactly one of these four, because the cause tells you the file and the field.

| Cause | What happened | The fix lands in |
|-------|---------------|------------------|
| `skill-body` | right skill fired, its instructions were wrong or stale | the SKILL.md **body** |
| `skill-trigger` | wrong skill fired, or the right one stayed silent | the `description:` **triggers**, not the body |
| `skill-permission` | wrong tool access, too broad or missing | the `allowed-tools` / `model` **frontmatter** |
| `environment` | skill and trigger were fine, the failure was external | **nowhere in the skill.** Log it, fix the environment. |

An API outage logged as a skill bug leads to a bad edit later. When the failure is external, write it to an errors log and leave every skill alone.

---

## Three guardrails

A loop that edits its own skills can damage them, so limit what it can change.

**A list of rejected edits.** When you veto a change ("no, leave that"), log it. The loop checks the list before it proposes an edit.

**Protected blocks.** Fence the parts the loop must never edit:

```
<!-- protected:start reason="safety contract" -->
...content the loop may not touch...
<!-- protected:end -->
```

Use it for a NEVER rule, a model pin, or a safety contract. The fence is invisible in rendered markdown and easy to grep for. What's inside changes only when you say so.

**Small edits.** Change the one wrong line or add the one bullet. If a fix would rewrite more than its own few lines, stop and review it.

---

## Where the fix goes

When the fix is mechanical and the cause is clear, make it in the same session. In order of preference:

1. the SKILL.md whose triggers or body produced the behavior
2. the agent's identity or scope file
3. a rule file that applies across projects
4. the top-level config, only as a last resort

Clean up the old note too. When this session resolves something a memory file claims, rewrite that file to "resolved" and update its index line in the same pass. If it still says "pending," a future session will redo finished work.

---

## How it connects

Because of this loop, the answer to "the agent did X wrong" is usually an edit to one file you already have. The note, the learning and the edited skill all land in the [vault](08-second-brain.md) as markdown and become searchable, so the next session can find them.

---

## If you share yours

Your learnings log names your skills, your failures and your systems, so keep it private. The schema and the templates in [`templates/learnings/`](../templates/learnings/) are fine to share.
