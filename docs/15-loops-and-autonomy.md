# 15. Loops and autonomy

A loop keeps running until the work is done. For jobs that run at a fixed time, see [scheduling](10-crons-and-scheduling.md).

---

## Three kinds of loop

**Fixed interval.** Run a prompt or a slash command every N minutes: poll a build, watch a log, re-check a status until it changes. It ends with the session, so use it for things you want to watch now.

**Self-paced.** Give the harness a task and let it decide when to go again. It works, judges whether it's done, and either continues or schedules its next wake-up. Use it when you can't know how many passes it'll take: keep finding bugs until two rounds come back clean, or keep refining until it's good enough.

**The wake-up.** The harness can schedule when to resume. The prompt cache has a short lifetime, so waking up inside that window is cheap and waking up after it means paying to re-read everything. Match the interval to what you're waiting for.

Decide what ends the loop before you start it.

---

## The overnight run

I took a research loop almost verbatim from a public experiment, changed two lines of configuration, pointed it at a GPU box and left it running overnight. By morning it had run a hundred and fifty-one experiments and beaten its baseline by better than twenty percent.

The machine had well over a hundred gigabytes of GPU memory available, and the loop had found that the best configuration used a small fraction of it. Nobody would have guessed that, and nobody was going to run a hundred and fifty-one trials by hand to find out. It cost the electricity.

The same steps work outside GPUs:

> **Change. Measure. Decide. Repeat.**

If you can define what *better* means and measure it cheaply, you can put a loop on it: a kernel parameter, a piece of copy, an experiment design, a prioritized list.

---

## From loop to agent

A self-paced loop that keeps its own state, wakes on a timer, does some work, and writes the result to the [vault](08-second-brain.md) is most of the way to being an agent. You still have to decide where the state lives, make it survive a restart, and tell it when to stay quiet. See [always-on agents](11-always-on-agents.md).

---

## Guardrails

- **A stop condition it can't skip.** A loop with a fuzzy "until it seems done" runs forever. Give it a maximum number of rounds, a budget, or a count to reach.
- **Say when it cut something short.** If a loop limits its own work (top N, no retry, sampling), it should say so in its output. Otherwise a loop that stopped early looks the same as one that finished.
- **Watch the cost of each wake-up.** A loop that wakes too often, or holds an expensive resource between wake-ups, costs you a little all day. Release what you aren't using.
