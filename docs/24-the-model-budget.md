# 24. The model budget

You can run the harness on a [different model](09-multi-provider.md). Once several lanes run at once, the bill gets big enough to care about which model does what.

Judgment, spec-writing, and verification stay on the strongest model. Bulk work, like file edits, refactors, and simple batch jobs, goes to a cheaper or flat-rate model.

---

## Spec, execute, verify

**The strong model writes the complete spec.** It covers the task, the scope, the acceptance test, and the exact check that says it's done. Write "Change these call sites, keep this behavior, and this command still has to pass." A cheap model does fine when the brief is precise.

**The cheap model executes**, in its own context, off the premium quota. Tell it to edit in place and report a summary plus a command to verify the work. If you ask it to paste a large result into its reply, it will hit its output ceiling and die with nothing applied.

**The strong model verifies.** Read the diff and run the check. Don't take the child's word that it worked ([why](23-instruments.md)). If you skip this step or the spec, you'll spend the savings cleaning up.

---

## Match the route to the work

Some cheap models handle many requests at once and are safe to fan out. Others rate-limit on any parallelism, and you have to run them one at a time or lose half the batch. For a long tool loop, use the model that stays on task, even if another one is cheaper per token. Keep a small ledger of what each one turned out to be good at.

---

## What it costs

I'd only bother with this once you have several lanes working all day. Four lanes that use the premium model for specs and verification and send the rest to flat-rate models get close to the same output for a fraction of the cost.
