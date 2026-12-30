# Quickstart: your first week

Don't build all of this at once. If you try to wire up everything on the map in a weekend, you end up with a lot of parts you've never used.

Build it in this order. You can stop after any step, and all six take about a week. Agents, other providers and extra machines can wait.

[The story](STORY.md) has the reasons, and [the map](docs/00-the-map.md) shows how the parts connect.

---

## Six steps, in order

**1. Write your `AGENTS.md`.** ([doc 01](docs/01-rules-and-context.md))
One file at the project root: who you are, how you work, what this repo is, and the two or three constraints you care about. Keep it short, because every line is loaded on every turn.

**2. Write one skill.** ([doc 02](docs/02-skills.md))
A skill is a named procedure the agent can run. Start with the one you'd explain to a new teammate first. Use one for a while before you add the second.

**3. Add one hook.** ([doc 03](docs/03-hooks.md))
Start with time injection. The model has no clock, so put the date into every prompt. It's a few lines of config, and it stops a lot of wrong answers. The safety hooks (block recursive deletes, scan for secrets before a push) work the same way.

**4. Turn on memory and write one fact.** ([doc 04](docs/04-memory.md))
Point the harness at a memory directory and have it write one note the next session can read. You'll notice it about the third time you start fresh and the agent already knows what you told it last week.

**5. Add a `CONTINUITY.md`.** ([doc 06](docs/06-continuity.md))
A long session gets summarized, and details fall out. Keep the goal, the current phase, the last decision and the next step in this file, and update it as you go.

**6. Set up the learning loop.** ([doc 05](docs/05-learning-loop.md))
When you correct the agent, memory saves a note for the next session, and the loop writes a work order that names the file to fix.

---

## What to skip for now

- **Subagents and workflows** ([14](docs/14-subagents-and-workflows.md)). You don't need them until one context gets crowded.
- **Other model providers** ([09](docs/09-multi-provider.md)). You can swap the model later without changing the rest.
- **Crons and always-on agents** ([10](docs/10-crons-and-scheduling.md), [11](docs/11-always-on-agents.md)). Get the parts you supervise working first.
- **More machines** ([16](docs/16-the-fleet.md)). One is plenty to learn on.
- **Second brain and session search** ([08](docs/08-second-brain.md), [07](docs/07-session-search-mneme.md)). These pay off once there's enough in the vault to search.

---

## How you know it's working

At the end of the week, start a new session and ask it to pick up where the last one left off. It should read your continuity file, know the facts you taught it, use the skill you wrote, and follow the constraints in your `AGENTS.md`.

---

## Part Two

[Part Two](docs/00-the-map.md#running-more-than-one-part-two) is about running several of these at once. Wait until one harness has run for a month with nothing going wrong.
