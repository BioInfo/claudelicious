# 11. Always-on agents (Beacon)

An always-on agent wakes on a timer, does a slice of work, and goes back to sleep. The example here is **Beacon**, which does a chief of staff's job. It watches the calendar, the homelab and a task queue, and tells you only what needs you.

Beacon is quiet almost all the time. If an agent posts "all clear" every thirty minutes, you stop reading it.

---

## How it's built

Beacon is a headless Claude Code session (`claude -p`) launched on a schedule, with the full set of skills and tools. It's a few files and one timer:

```
a LaunchAgent (StartInterval)  ──►  pulse.sh
                                      │
                                      ├─ classify the pulse type
                                      ├─ guard: lock file, quiet hours, failure count
                                      ├─ build the prompt for this pulse type
                                      └─ claude -p  --append-system-prompt-file SYSTEM.md
                                                    --allowedTools <set>  --max-turns N
SOUL.md       identity, values, defaults
HEARTBEAT.md  per-pulse routing (what to check, in what order)
CONTEXT.md    cross-pulse state (travel, deadlines, last pulse summary)
TODO.md       the work queue
```

The timer runs `pulse.sh`. The script decides what kind of pulse this is, runs its guards, builds a prompt, and hands off to a Claude Code session that can read the vault, use any skill, and spawn subagents.

---

## One pulse, step by step

1. **Classify.** A pulse you triggered with a message gets more turns than a routine 3am check. The script looks at the situation (did you message recently, is it the first pulse of the day, is it a weekday) and sets a pulse type and a turn budget.

2. **Guard.** Three guards run in the shell before any model call:
   - a **lock file** so two pulses never overlap, with a timeout that kills a stuck one
   - **quiet hours** so it doesn't burn tokens or post at 3am unless you triggered it
   - a **failure counter** that sends you one alert after three failed pulses in a row

3. **Work.** The model gets its bearings (what time is it, what's in CONTEXT.md, did you message), runs the routine for this pulse type (calendar, overdue items, homelab health), and does at most one slice of extra work if nothing urgent is pending.

4. **Wrap.** It adds a one-line summary to CONTEXT.md for the next pulse, and writes to long-term memory only for new facts.

5. **Stay quiet by default.** It writes to you when something changed or needs you.

---

## The files

**SOUL.md** is who the agent is, what it values, and what it does by default. It rarely changes.

**HEARTBEAT.md** has the routing for each pulse type. It branches, so a routine pulse reads a few lines and a heavy one loads more.

**CONTEXT.md** is state. Each pulse adds a line and the next one reads it: travel, deadlines, the thread it was on.

**A bridge process** (optional) keeps a chat channel open between pulses, so the agent wakes right away when you message it.

---

## Using this for other agents

You can build a research, monitoring or ingestion agent from the same parts:

```
a timer  +  a classifier shell  +  a heartbeat routing file
         +  a soul (identity)    +  a context file (state)
         +  silence as the default output
```

The scheduling details (LaunchAgent, lock files, restart gotchas) are in [crons](10-crons-and-scheduling.md). Unlike a plain cron job, the agent decides what to do each time it wakes.

---

## From one agent to a few

Once one agent runs this way, the next one is a copy with a different SOUL. I run a small squad, each on its own timer with its own job: one watches research, one watches the homelab, one checks the others. There's no multi-agent framework. Each is the same `claude -p` on a timer, and they coordinate through shared files in the vault.

The whole squad costs less than a couple of lunches a month. Give each agent a narrow job and the stay-quiet rule, or you'll have several of them making noise.

These agents mostly watch. You can also let an agent decide and act by itself under a written charter. See [the autonomy charter](20-the-autonomy-charter.md) and [lanes and the cockpit](21-lanes-and-the-cockpit.md).

---

## If you share yours

A real SOUL.md and CONTEXT.md hold your state, your channels, and your priorities, so describe them and keep the files private. Take out channel IDs and host names from the rest.
