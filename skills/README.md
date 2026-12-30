# skills/

Example Claude Code skills to read, copy one at a time, and adapt. [Doc 02](../docs/02-skills.md)
explains why a small set of skills works better than a big one.

## One for each kind of skill

The three kinds are from [`docs/02-skills.md`](../docs/02-skills.md):

| Skill | Kind | Shows |
|-------|-----------|-------|
| `commit/` | writes down a process you'd do by hand | a tight body, a mid-tier model pin, scoped `allowed-tools` |
| `artificial-analysis/` | wraps a tool you don't want to drive by hand | a skill that ships its own small CLI: it pulls live benchmark, price and speed data into a 3-5 row ranked answer that names the tradeoff, reads its key from a password manager or env var, and caches each endpoint for an hour |
| `research-sweep/` | removes a recurring annoyance | **progressive disclosure**: a short body plus `references/` loaded only when the task branches there |

## Full-size skills

| Skill | What it does |
|-------|----------------------|
| `grill-me/` | Asks you about a plan one question at a time until every open decision is settled. You start it yourself, because model invocation is turned off. |
| `council/` | Puts a decision to several [subagents](../docs/14-subagents-and-workflows.md) that can't see each other, runs a round of dissent, and writes one answer in the main thread. Comes with its own set of lenses. |
| `self-improving-agent/` | The work-order half of the [learning loop](../docs/05-learning-loop.md). It names a failure's cause before picking the file to edit, leaves skills alone when the cause was external, and keeps a list of vetoed changes so they don't come back. |
| `dream/` | Cleans up memory on a schedule. It prunes, merges, and resolves notes, and never deletes confirmed knowledge. |
| `designing-frontend-uis/` | Keeps UI work from looking like the default AI page, with a checklist the model has to pass before it ships. |
| `learn/` | Reads someone else's repo, paper or tool against what you already run, pulls out only what's new to you, checks each idea against your setup, and ends in borrow, build, install or skip. |
| `video/` | Makes explainer films. It has the orchestration plus a small reference engine (`mvid`: HyperFrames scenes, local Kokoro voice, a critic that measures frozen time, text read time, black frames and loudness, and an assembler with captions and a looped music bed). Three owner gates (storyboard, one prototype scene, the final watch), scenes timed to the recorded voice, parallel scene agents with strict directory ownership, a fresh critic every round, and a [lessons ledger](video/references/lessons.md) where each of the owner's corrections becomes a rule in the same session. |
| `dossier/` | Researches an AI company beyond its marketing site, compares it with 3 alternatives plus building it yourself, and ends in a verdict on taking the meeting, with prep questions. |

## Frontmatter

Every `SKILL.md` sets a `model:` or `agent:`, because a skill without one runs on your most
expensive model every time. `allowed-tools` lists only what the skill needs. `description:`
starts with the phrases that should and should not fire it, since that's what the model
matches against. Some also set `disable-model-invocation: true`, so only you can start them.

## Adapt before you use

The model aliases and CLI placeholders are examples, so put in your own models, agents, and
commands. If you share your version, take out your own paths and hosts and run a secret scan
over `skills/` first.
