# 21. Lanes and the cockpit

The [charter](20-the-autonomy-charter.md) says what one lane may decide. You can split a project into several lanes that run at once and keep them out of each other's way.

Start with two lanes. I run four, and the pattern is the same at two, where problems are easier to see.

---

## What a lane owns

A lane is one autonomous harness working on one slice of a larger project, like docs or testing. Each lane owns three things:

- **A charter**, which is its boundary (see [doc 20](20-the-autonomy-charter.md)).
- **A cursor**, its own [continuity file](06-continuity.md). It's private to the lane, so a new session reads it and knows where the last one stopped.
- **An inbox**, where other lanes leave work for it. If docs needs something from testing, it leaves a note in testing's inbox, and testing picks it up on its next tick.

Each file has one writer. If two lanes edit the same state, you lose work you thought was saved, and it looks fine until you diff.

---

## Lanes coordinate through files

A handoff is a markdown note the receiving lane reads the next time it runs. It works the same way the [vault](08-second-brain.md) does for one harness.

A message assumes both ends are awake, and lanes often aren't. One might be restarting or in the middle of a task. A note in an inbox waits and survives a restart.

---

## The cockpit runs no loop

Your session is the cockpit. It reads what every lane escalated, shows you the health of the fleet, helps you rule on what needs a human, and stages the next launch. Then it stops and leaves the lane work to the lanes.

You can become the bottleneck or the rubber stamp.

**The bottleneck.** A lane blocks on a decision, and you make the decision by hand, again and again, when you could fix the charter so the lane can make it next time.

**The rubber stamp.** The queue gets long, the items look routine, and you start clicking yes. It's the same problem as the [prompts nobody reads](19-running-wide-open.md) in the wide-open doc.

---

## The driver is a script

Something has to wake each lane, run its tick, and restart it when its session gets long. Use a plain script that goes down a list of lanes on a schedule and starts, resumes, or recycles each one. A supervisor that's an agent could mistake itself for a lane, or kill the thing it's supposed to manage.

**Run one driver.** A second scheduler added "for redundancy" is a second writer on the same state. It will collide with a live session and corrupt things while every status check stays green.

**Recycle on a signal.** A lane is a chain of sessions. End one and hand the next a clean cursor when a measurement says to, usually how full the context is. If you go by the clock, you throw away useful context or hang on to a bloated one.

---

## Interactive and autonomous

**Interactive** means you're there and the lane asks you directly when it hits an unclear choice.

**Autonomous** means nobody's there to ask. The lane writes the question in its escalation block, moves on to other unblocked work, and the cockpit shows you the question later.

The charter is the same in both. A lane never gets more permissions because nobody is watching.

---

## If you share yours

Take out the lane names and what each one does, because that describes your work. Teach it with two lanes.
