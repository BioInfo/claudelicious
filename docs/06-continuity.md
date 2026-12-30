# 06. Continuity

A session loses its place when you stop and come back tomorrow, or when the window fills up mid-task and gets summarized.

I handle both with a session journal and two hooks. One hook passes the last session's open items to the new one, and the other puts state back after a compaction. I almost never have to re-explain where I was.

---

## The session journal

Every session writes one markdown file. It starts as frontmatter only, created when the session begins:

```yaml
---
session_id: <host>-<YYYYMMDD-HHMMSS>-<uuid8>-<thread>
host: <host>
thread: <thread>
cwd: <project path>
started: <ISO timestamp>
status: active
---
```

The body gets filled in at the end, by hand or by a wrap-up routine, in a fixed shape:

```markdown
## Done
- what shipped this session

## Now
- the state of the thing in flight

## Next
- the first move for whoever picks this up
```

`## Next` is the part the next session gets.

When the session ends, the file moves from `live/` to `archive/`. The journals are kept, and you can search them (see [07](07-session-search-mneme.md)).

---

## Threads

A thread is a workstream, named after the git root you're working in: `project-a`, `project-b`, `claudelicious`. Outside a repo it falls back to the directory name, and at home it's `general`.

The journal id combines host, timestamp, a short slice of the session UUID, and the thread:

```
<host>-<yyyymmdd>-<hhmmss>-<uuid8>-<thread>
```

Two sessions on the same project at the same time, on one machine or on several that sync to the same folder, never write to the same file. You can sync the journals across machines without a lock.

---

## The handoff (SessionStart hook)

When a new session starts, a `SessionStart` hook:

1. mints the journal id and writes the frontmatter-only file to `live/`
2. sweeps stale `live/` journals to `archive/`, by transcript age plus a check that the session is dead, so a crashed session doesn't stay there forever
3. finds the most recent finalized journal for this thread
4. extracts that journal's `## Next` section and injects it as context

---

## Surviving compaction (PostCompact hook)

When the context window fills, Claude Code summarizes it. The current task state and decisions made an hour ago can get lost if they were only in the conversation. A `PostCompact` hook puts these back:

- the head of the project's `CONTINUITY.md`
- the head of the project `CLAUDE.md`
- the active journal's `## Next` / `## Now` section
- standing behavioral rules

It also adds a "context restored" marker so the model knows what happened. Write state to a file as you go, because the hook can only restore what's in a file.

---

## The project file: CONTINUITY.md

Each project has a `CONTINUITY.md` with the state that has to outlive any one session:

```markdown
# CONTINUITY

Goal: <the one-line objective>
Phase: <where we are>

## Decisions
- <decision> — <why> — <date>

## Current focus
- <the thing in flight right now>
```

`CONTINUITY.md` covers one project's current state, and the [memory store](04-memory.md) keeps permanent notes for every project. A small skill updates `CONTINUITY.md` when you say "continue."

---

## If you share yours

The hooks point at a journals directory and a vault path. Put those in one configurable variable before you share them. Start from [`templates/CONTINUITY.md.template`](../templates/). Your journals are a record of your work, so keep them to yourself.
