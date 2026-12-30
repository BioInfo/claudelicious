# 23. Instruments

Nobody can read four lanes of output a day. You read the checks and health signals, and those can be wrong.

The [hooks](03-hooks.md) and [wide-open](19-running-wide-open.md) docs guard against damage, which you usually notice. You can miss a false green for days because you trust it.

---

## Make sure checks can fail

Before you believe a green result, ask what a broken check would have shown. If the answer is "the same green," fix the check.

I had a search index whose embedder was loaded, pinned to the GPU, showing full utilization, and reporting healthy for three days. It was returning a null result on every call. Every check asked "is it up," and it was up.

Check what the thing *produces*.

---

## Check the file

When two kinds of evidence disagree, this is the order I trust them in:

1. **Files and a live test.** Read the row, make the request, run the query, and look at what comes back.
2. **Logs.** They lag, and they only show what someone thought to log.
3. **Documents.** A heartbeat file, a commit message, a changelog, a status dashboard, and your own summary from an hour ago are all claims about the work.

An exit code is a claim too. A command can fail and exit zero, or do the job and exit nonzero on a warning. Look at the file the command says it wrote. Don't trust a memory note that says "fixed" until you've checked.

---

## Test with a known failure

A check that only runs on easy input will always pass. When you build a verifier, give it the case that broke last time, and keep that case in the suite.

---

## Run the watchdog on its target

A watchdog with too many false alarms gets muted, and then everyone still believes something is watching. The usual cause is running it somewhere that loses sight of the target for unrelated reasons. A monitor on your laptop will say "the server is down" every time the laptop sleeps. Run it on the server.

---

## Failures that look like nothing happened

A data collector wrapped in a bare catch-all returns an empty list when the source is blocked, and "zero results" reads like "nothing to report." A backup that skipped its one important step still writes its success timestamp. There's no error to alert on, so you find out when you need the data.

A source that drops to zero should say so. A backup should verify the file it produced. Pair every job that can fail this way with a check that alerts on it, and test the alert.
