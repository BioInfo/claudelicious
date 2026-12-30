# 02. Skills

A skill is a repeatable procedure the harness runs by name. It's a business process written down, and it needs to be kept current.

A lot of "here is my setup" repos show off a long skill list. A library of well over a hundred skills where half never fire, several overlap, and a few contradict each other is slower and harder to trust than one a third that size. I cut mine to a third.

---

## Which skills to cut

Check each skill:

- **Does it fire?** A skill nobody has used in months still sits in the list of descriptions the model has to match against every time.
- **Does it overlap?** Two skills that do almost the same thing make the model guess. Merge them.
- **Does it contradict?** A skill that fights a rule or another skill gives you different behavior on different days. Fix one of them.
- **Does it fire when it shouldn't?** That's worse than having no skill, because it derails good work.

---

## Start with your most-used skills

Before you build another skill, look at the ones you reach for. Here's what most of mine do:

1. **They remove a recurring annoyance.** A morning skill that gives me "done, now, next" in three sentences replaces ten minutes of re-reading.
2. **They write down a process I'd otherwise do by hand every time.** A commit skill, a triage skill, a research-sweep skill. Now I type one word to run each one.
3. **They wrap a tool I don't want to drive by hand.** The skill knows a CLI's flags, runs it, and checks what it produced.

If a skill does none of these, consider cutting it.

---

## A skill that decides what to steal

You read a lot of other people's work: a repo someone linked, a paper, a new tool, a long thread. You usually want to know "what do we take from this for our own setup, and how." That's a process, so I made it a skill.

You hand `learn` a link and it runs four steps:

1. **Resolve.** It fetches the repo or the post and reads it closely enough to know what it claims.
2. **Map.** It searches your own notes, skills, rules and memory, so it can tell a new idea from one you already run under a different name.
3. **Extract.** It keeps only the things this artifact does that you don't.
4. **Red-team.** It checks each one against your real setup: does it fit the way you work, and what breaks if you adopt it?

You get one decision per idea: **borrow** the idea, **build** your own version, **install** the thing directly, or **skip** it. Then you choose whether to plan it further, borrow it now, or implement it.

A review skill would grade the artifact on its own merits. `learn` grades it against what you already have. The first time I ran it, I pointed it at the material for a new skill, and its plan is what built that skill.

---

## Anatomy of a skill

A skill is a `SKILL.md` file with YAML frontmatter and a body. The frontmatter handles routing and permissions.

```yaml
---
name: commit
description: >
  Create well-formatted commits with conventional-commit format. ALWAYS invoke
  when the user says "commit", "commit this", "make a commit", or asks to save
  work to git. NOT for pushing or for staging review.
model: sonnet            # or: agent: <subagent>   (one of these is mandatory)
allowed-tools: Bash, Read, Grep
disable-model-invocation: false
---

# Commit

[The body: the procedure, in the order it should run.
 Reference files for detail the model loads only when needed.]
```

- **`description` is what triggers the skill.** The model matches a request against it. Put the verbs and exact phrases that should fire it first, and name what should *not* fire it. A vague description is the most common reason the wrong skill fires or the right one stays silent.
- **`model` or `agent` is mandatory.** A skill without one runs on your most expensive model every time. Use your strongest model for judgment, a mid model for code, and a fast one for routing and summaries.
- **`allowed-tools` sets its permissions.** Give a skill the tools it needs and no more. One that wraps a single CLI doesn't need write access to your whole filesystem.
- **`disable-model-invocation`** means only you can run it, with `/skill-name`. Use it for anything destructive or expensive.

### Progressive disclosure inside a skill

Keep the body short. Detail goes in reference files the model reads only when the task gets there:

```
skills/research-sweep/
  SKILL.md              # the routing + the spine of the procedure
  references/
    sources.md          # the per-source query patterns
    synthesis.md        # the two-pass synthesis spec
```

### The final-input contract

A skill that changes something outside the machine (pushes a branch, deploys, calls an API that writes) takes exact, finished input and never composes it. Put that at the top of the skill body, so a vague "deploy the thing" gets refused.

---

## Which model to pin

| Task type | Pin to |
|-----------|--------|
| Research, synthesis, multi-source verification | your strongest model |
| Architectural judgment, hard tradeoffs | your strongest model |
| Code writing and multi-step reasoning | a mid model |
| Status, audit, long-output reports | a mid model (small models truncate) |
| Log and file summarization, simple CLI runs | a fast model |

---

## Keeping the library current

Skills go stale. The API they wrap changes, a trigger turns out to be too broad, or a correction shows a gap. I keep up with a linter, the learning loop, guardrails on automatic edits, and a weekly review.

**A linter.** A `lint-skill` pass checks that the frontmatter is valid, a model or agent is pinned, protected blocks are balanced, and the description contains trigger phrases. It's cheap, so it always runs.

**The learning loop.** When you correct the agent, the [learning loop](05-learning-loop.md) works out what caused the failure and edits the skill there:

| If the failure was... | The fix lands in... |
|-----------------------|---------------------|
| right skill fired, instructions wrong | the SKILL.md **body** |
| wrong skill fired, or right one stayed silent | the `description:` **triggers** |
| wrong tool access | the `allowed-tools` / `model` **frontmatter** |
| external (API down, missing dep) | nowhere in the skill. Log it; fix the environment. |

A lot of loops get the last row wrong. If you log an outage as a skill bug, a later pass will "fix" a skill that was never broken.

**Guardrails on automatic edits.** A skill body collects edits over time, so limit what the loop can change:

- **Protected blocks.** Fence the parts that must not change (a final-input contract, a NEVER rule, a model pin) so the loop can't touch them:

  ```
  <!-- protected:start reason="safety contract" -->
  ...content the loop may never auto-edit...
  <!-- protected:end -->
  ```

- **A list of rejected edits.** When you veto a change, log it. The loop checks that list before it proposes anything, so it doesn't bring you the same idea twice.

Also, make small edits. When a correction lands, change the one line or add the one bullet. If you let a model rewrite the whole section each time, it gets shorter and blander and loses detail.

**A regular look at the whole library.** Weekly works. What overlaps, what has gone stale, which two skills should be one, and what should go? The per-correction loop only ever sees one skill, so it can't catch this.

---

## If you share yours

Share the pattern and a few generic examples like the ones in [`skills/`](../skills/). Your full list of skill names says a lot about what you work on. Check each file for private paths, hosts and systems first. The mapping step of a `learn` skill is an easy one to miss, because it points at your own notes and memory.
