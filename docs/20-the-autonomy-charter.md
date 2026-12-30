# 20. The autonomy charter

*Part Two: running several harnesses at once without running out of attention.*

A charter is a plain markdown file that tells an agent what it may decide by itself and what it has to bring to you.

---

## Why write it down

With one harness and you in the room, you don't need a charter. You see the plan, approve the risky step, and catch the wrong turn. You can't do that for four lanes running while you sleep.

You could make the unattended agent ask before anything risky. Four lanes that each ask ten questions a day is forty interruptions, and you're back to doing all the work, in a group chat you're losing.

With a charter, you only get asked about the decisions that need you.

---

## What's in a charter

One file per lane, with four parts in this order.

**The loop contract.** The steps every lane runs on every tick: sense what changed, find the highest-value unblocked work, do anything on the AUTO list, coordinate handoffs with other lanes, surface what belongs to the human, and exit. People leave out the exit. If there's nothing worth doing this tick, the lane says so in one line and stops.

**The AUTO list.** The kinds of work the lane does without asking. Be concrete: "Additive edits to a file it owns," or "Fix a broken link, a stale date, a wrong number in a doc it is already in." An AUTO item can be undone, can't do much damage, and is something the lane can check itself.

**The ESCALATE list.** The kinds of work that always come to you: anything that leaves the machine (a push, a deploy, a release), anything that spends real money, anything that changes a standing rule or a boundary, anything irreversible, and any choice where the lane has no idea what you'd want. The lane never does these on its own.

**The ledger.** A dated, append-only log with one line each time the boundary moved. "Widened lane X to auto-approve its own doc edits, two weeks clean." "Pulled Y back to escalate after it merged a change without running the gate."

---

## Three rules

**Go ahead at about ninety percent, ask below it.** When the lane is roughly nine in ten sure what you'd say, it proceeds and states its assumption. Below that, it asks. If it asks at ninety-five percent, it's wasting your time. At sixty, it should have asked. Ninety is my number, and you can change it.

**A lane can pass a decision along without making it.** "Run the migration," "triage the queue," and "take this to the platform team" say where a decision goes. They don't say who makes it. A lane told to take something to another team can't commit you to it.

**Start narrow and widen.** A lane that runs clean for a while gets a wider charter, and the change goes in the ledger. If a lane escalates something the charter should have covered, or proceeds on something it should have escalated, edit the charter, the same way the [learning loop](05-learning-loop.md) edits a skill.

---

## A charter skeleton

Substitute your own lanes and kinds of work.

```markdown
# AUTONOMY — <lane name>

## Loop contract (every tick)
1. Sense: what changed since last tick.
2. Find: the highest-value unblocked work in this lane.
3. Do: anything on the AUTO list, no gating.
4. Coordinate: post any cross-lane handoff to the shared inbox.
5. Surface: write anything on the ESCALATE list to the human queue.
6. Exit: if there is no high-value work, say so in one line and stop.

## AUTO (do without asking)
- Additive edits to files this lane owns.
- Mechanical fixes: stale dates, dead links, wrong numbers in a doc already open.
- Research and analysis that stays inside this lane.

## ESCALATE (always bring to the human)
- Anything that leaves the machine: a push, a deploy, a release.
- Anything that spends money.
- Any change to a standing rule, a boundary, or another lane's state.
- Anything irreversible. Any preference fork with no signal.

## Boundary ledger (append-only, one line each, dated)
- YYYY-MM-DD  Created narrow. Only additive edits to own files auto.
```

A copyable version is in [`templates/AUTONOMY.md.template`](../templates/AUTONOMY.md.template).

---

## Sense on a cheap model

The sense step doesn't need the strong model. Run it on the fast one and have it return either "idle" or a short list. The strong model only starts when there's something on the list. Most ticks find nothing, so they're cheap.

The [subagents](14-subagents-and-workflows.md) doc makes the same split for forked work.

---

## If you share yours

A real charter describes your actual work, so share the skeleton. This layer is weeks old for me and still settling. If yours is new too, keep the boundary narrow until the ledger gives you a reason to widen it.
