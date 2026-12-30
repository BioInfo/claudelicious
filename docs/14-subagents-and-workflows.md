# 14. Subagents and workflows

A conversation has one context window. Fill it with file dumps, log output, and dead ends, and the model gets worse at the task. A subagent does the messy or parallel work in its own context and returns only the conclusion.

---

## Fork or stay inline

A fork can't see the conversation so far, and it takes time to start. Decide by the kind of work, whatever its size.

**Stay inline** when the work needs the conversation you already have: reasoning where you refine each step, or design calls that depend on what was already decided.

**Fork** when the work would clutter the main context:

- Scanning many files to find something.
- Grepping a codebase for several patterns at once.
- Reading a large PDF or log dump that you need summarized.
- Parallel tasks that don't depend on each other.

My thresholds are reading more than a handful of files to explore, grepping a codebase for more than one pattern, or any "find all X" or "audit the codebase" task.

---

## Pick the model for the job

| Task | Model tier |
|------|-----------|
| Research synthesis, architecture, hard tradeoffs | the strongest |
| Code, analysis, multi-step reasoning, long status output | the middle |
| Log and file summarization, running a known command, file discovery | the fast one |

A fast model usually has a low output ceiling. A task that produces long output (a fleet audit, a big code generation, a transcript) needs a middle or strong model even if the work is simple.

---

## Two ways a subagent dies

**It thinks itself out of room.** Every subagent has a hard ceiling on what it can produce in one response, and the model's own reasoning counts against it. A subagent set to think hard on a hard task can spend the whole budget thinking and die before it writes a word. Break a large write into smaller pieces, and don't run a subagent at maximum effort when the job is mechanical.

**You ask it to hand back a large file.** A subagent told to paste a rewritten file into its reply hits the same ceiling and returns with nothing applied. Tell it to edit the file in place and reply with a short summary and a command you can run to check the result.

The ceiling is 8,000 output tokens per response, for every subagent, whichever model runs it. The main session isn't subject to it. I measured this across a large sample of responses, and it's filed upstream as a harness issue (anthropics/claude-code#78460). Before you launch one, add up what you asked it to produce and what it will spend thinking, and see if it fits.

---

## The archived folder that still loads

If you retire a subagent by renaming its folder to something like `_archived-agent-name` and leave it in the directory the harness scans, it still loads. In one audit I found 21 dead agents loading into every session, because they'd been "retired" this way for months. Move the file out of the config tree.

---

## The final-input contract

A skill that runs an outward action, such as a deploy, a release or a webhook call, can fork to a cheap worker, but the worker only executes. It accepts a finished, approved input (a built artifact, a tagged commit, a payload you wrote) and refuses a description of one. Put that in the skill's own body, so a future session can't ask the worker to "put together a release for X."

---

## When the harness writes the workflow

The harness can also write its own script that runs parallel subagents, has other subagents try to disprove their findings, and returns one answer. Use it for wide work: auditing a whole codebase, migrating a framework across many files, or making several independent attempts and judging between them.

**It costs a lot.** It can spawn many workers and burn quota fast. Leave it off by default and turn it on for a session that needs it.

**It widens permissions.** Workers in a workflow run with file edits auto-approved and inherit your tool allowlist, whatever the session's permission mode. Check your allowlist before you start one.

I used a workflow to survey my own setup. Subagents fanned out across my install, each summarized one subsystem, and I wrote from their notes.

---

## If you share yours

Take out any routing table that shows your own subscriptions or gateway. Leave self-written workflows off by default, or somebody else gets a surprise quota bill and wider permissions than they meant to grant.
