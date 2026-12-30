<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/logo-banner-dark.png">
    <img src="assets/logo-banner-transparent.png" alt="Claudelicious" width="640">
  </picture>
</p>

<h1 align="center">Claudelicious</h1>

<p align="center">How I set up Claude Code, with docs, hooks, skills and templates you can copy.</p>

---

This repo is for people who already use Claude Code and want it to remember things between sessions, follow their rules, and run some jobs without them. It covers my whole setup: rules, skills, hooks, memory, session search, a searchable notes vault, other model providers, scheduled jobs and always-on agents.

If you're looking for one skill, hook or MCP server, go to [awesome-claude-code](https://github.com/hesreallyhim/awesome-claude-code), which is a good catalog of them. This repo is about how those pieces fit together, and it's all wired around a homelab.

Docs 00 to 19 build one setup, which I call a harness. Docs 20 to 24 are about running several of them at the same time.

---

## Find what you need

| You want to... | Go to |
|----------------|-------|
| Set up the basics in your first week | [QUICKSTART.md](QUICKSTART.md) |
| Read the whole thing as one long story | [STORY.md](STORY.md) |
| Get the overview in 10 minutes | [00 The map](docs/00-the-map.md) + [Philosophy](PHILOSOPHY.md) |
| Stop repeating instructions every session | [01 Rules and context](docs/01-rules-and-context.md) |
| Build a small set of skills that you use | [02 Skills](docs/02-skills.md) |
| Decide what to lift from someone else's repo, paper, or tool | [02 Skills](docs/02-skills.md#a-skill-that-decides-what-to-steal) |
| Stop the agent from doing dangerous things | [03 Hooks](docs/03-hooks.md) |
| Tell Claude what day it is | [03 Hooks](docs/03-hooks.md#time-injection) |
| Make Claude remember things across sessions | [04 Memory](docs/04-memory.md) |
| Correct a mistake once and have it stay fixed | [05 The learning loop](docs/05-learning-loop.md) |
| Pick up where you left off after a compaction | [06 Continuity](docs/06-continuity.md) |
| Search your own past sessions | [07 Session search (mneme)](docs/07-session-search-mneme.md) |
| Let Claude search your notes by meaning | [08 The second brain](docs/08-second-brain.md) |
| Run Claude Code on Kimi / MiniMax / GLM / Qwen | [09 Multi-provider](docs/09-multi-provider.md) |
| Send bulk coding to a cheaper flat-rate model | [09 Multi-provider](docs/09-multi-provider.md#sending-bulk-work-to-a-cheaper-model) |
| Schedule jobs inside Claude Code and on the machine | [10 Crons and scheduling](docs/10-crons-and-scheduling.md) |
| Build an agent that wakes up on a timer | [11 Always-on agents](docs/11-always-on-agents.md) |
| Keep the text it writes from sounding like AI | [12 Prose that doesn't read as machine-written](docs/12-prose-and-antislop.md) |
| Generate logos, infographics, diagrams | [13 Visual generation](docs/13-visual-generation.md) |
| Hand work to subagents or a workflow | [14 Subagents and workflows](docs/14-subagents-and-workflows.md) |
| Run a loop until the work is done | [15 Loops and autonomy](docs/15-loops-and-autonomy.md) |
| Use more than one machine | [16 The fleet](docs/16-the-fleet.md) |
| Tune `settings.json` | [17 Settings](docs/17-settings.md) |
| Connect mail, calendar, search, a browser | [18 MCP](docs/18-mcp.md) |
| Run with broad machine access and the guards for it | [19 Running wide open](docs/19-running-wide-open.md) |
| **Part Two: running several at once** | |
| Let an agent decide some things without asking | [20 The autonomy charter](docs/20-the-autonomy-charter.md) |
| Split one project across parallel agents | [21 Lanes and the cockpit](docs/21-lanes-and-the-cockpit.md) |
| Get one short list of what needs you | [22 The seam](docs/22-the-seam.md) |
| Check work you did not read | [23 Instruments](docs/23-instruments.md) |
| Save the expensive model for the hard parts | [24 The model budget](docs/24-the-model-budget.md) |

The files you can copy are in [`templates/`](templates/), [`hooks/`](hooks/), [`skills/`](skills/), [`settings/`](settings/), and [`mods/`](mods/). They use placeholders where mine have hostnames and paths, so swap in your own.

If you point an agent at this repo, have it start with [`AGENTS.md`](AGENTS.md).

---

## Mods

Mods are Claude Code plugins built on function hooks. A hook module subscribes to session events (a prompt, a tool call, a finished turn) and can draw a pane beside the session, show a toast, or add a line to the model's context. This repo is also a plugin marketplace for them:

```
/plugin marketplace add BioInfo/claudelicious
/plugin install command-center@claudelicious
```

There's one so far, [command-center](mods/command-center/). It opens a pane with the session's intent, running jobs, files changed, the last reply's open questions, and the pace of your 5-hour and 7-day limits.

---

## Terms

| Word | What it is |
|------|------------|
| **Model** | The LLM. |
| **Harness** | Everything around the model: rules, skills, hooks, memory. |
| **Agent** | A model in a harness, given a goal and the room to work on it. |
| **Skill** | A procedure the harness runs by name. |
| **MCP** | Model Context Protocol. How the harness reaches other systems. |

---

## How big my setup is

- A few dozen skills, cut down from well over a hundred.
- A dozen or so MCP servers.
- Four kinds of memory file, in a vault with tens of thousands of markdown documents.
- A handful of machines, from a laptop to a GPU box.
- A few named agents that wake on a timer. Together they cost less than a couple of lunches a month.

Running several full harnesses in parallel costs a lot more than lunch. [The model budget](docs/24-the-model-budget.md) covers that.

---

## More from me

I wrote a book on why you'd build one of these and how to bring a team along: **Builder-Leader: The AI Exoskeleton That Crosses the Gap** ([builder-leader.com](https://builder-leader.com)).

I also write two blogs. [AIXplore](https://ai.rundatarun.io) is the technical one and the closest to this repo. [Run Data Run](https://rundatarun.io) is about leadership and strategy.

---

## License

Dual-licensed by content type. The **code** you would copy into your own setup, everything in `templates/`, `hooks/`, `skills/`, and `mods/`, is **MIT** ([`LICENSE`](LICENSE)), so use it however you like. The **prose** (`docs/`, this README, and `PHILOSOPHY.md`) is **CC BY-NC 4.0** ([`LICENSE-docs`](LICENSE-docs)): share and adapt it with attribution, but not for commercial repackaging.
