# 22. The seam

The seam is where every lane's open decisions reach you.

Design it like any other interface. If you leave it as whatever each lane happens to print, you turn into the bottleneck or the rubber stamp from [doc 21](21-lanes-and-the-cockpit.md).

---

## Use a fixed escalation format

When an autonomous lane hits a choice it can't make, it writes it down. If it writes it in the middle of its session notes, nobody will find it. Use a fixed-format block, the same in every lane, that a script reads and merges into one list.

I added the block after I missed an escalation.

Each entry is one line: the decision, what the lane would do if it had to guess, and a marker if it's time-sensitive. The background stays in the lane's cursor if you want it.

---

## Rank the queue

If four lanes list everything they touched, you'll skim it. Rank the queue by who can unblock each item. Things only a human can move go first. Things a human starts and the lane finishes come next. Things a lane already handles and is only reporting don't belong in the queue at all.

---

## Keep it quiet

A good [always-on agent](11-always-on-agents.md) stays quiet when it has nothing to say, and the same goes for a fleet. Four lanes produce one short list, and on a clean day it says almost nothing. If the cockpit lights up every tick, you'll learn to ignore it, and you'll still believe it's watching.

---

## Bad news first

A reversal, a failure, or a lane that did something it shouldn't have goes to the queue right away, before you have the full picture. A win can wait for the next roll-up. Bad news can get worse in an hour.

---

## If you share yours

Your real escalations describe your operation, so share the block format with made-up entries.
