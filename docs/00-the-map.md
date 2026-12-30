# 00. The map

A harness is built in layers. Each layer does one job and passes what it produces to the others. The number in each box is its doc.

```
                         ┌─────────────────────────────────────────┐
                         │              YOUR SESSION                │
                         └─────────────────────────────────────────┘
                                          ▲
            ┌─────────────────────────────┼─────────────────────────────┐
            │                             │                             │
   ┌────────┴────────┐          ┌─────────┴─────────┐         ┌─────────┴─────────┐
   │  CONTEXT layer  │          │  CAPABILITY layer │         │ ENFORCEMENT layer │
   │  rules + AGENTS │          │  skills + MCP +   │         │      hooks        │
   │  (01)           │          │  subagents (02)   │         │      (03)         │
   └─────────────────┘          └───────────────────┘         └───────────────────┘
            │                             │                             │
            └─────────────────────────────┼─────────────────────────────┘
                                          ▼
                         ┌─────────────────────────────────────────┐
                         │   MEMORY (04)  +  LEARNING LOOP (05)     │
                         │   durable facts  +  edits-at-the-source  │
                         └─────────────────────────────────────────┘
                                          │
                                          ▼
                         ┌─────────────────────────────────────────┐
                         │             THE VAULT                    │
                         │  every note, memory, learning, journal   │
                         │  written as plain markdown. the hub.     │
                         └─────────────────────────────────────────┘
                              │                          │
                              ▼                          ▼
                  ┌───────────────────────┐   ┌───────────────────────┐
                  │  CONTINUITY (06)      │   │  SECOND BRAIN (08)    │
                  │  journals, threads,   │   │  vault → embeddings → │
                  │  handoff, post-compact│   │  Qdrant hybrid search │
                  └───────────────────────┘   └───────────────────────┘
                              │                          ▲
                              ▼                          │
                  ┌───────────────────────┐              │
                  │  SESSION SEARCH (07)  │──────────────┘
                  │  mneme · LanceDB      │
                  └───────────────────────┘

           runs on top of all of it, unattended:
   ┌─────────────────────┐   ┌─────────────────────┐   ┌─────────────────────┐
   │  MULTI-PROVIDER (09)│   │   CRONS (10)        │   │ ALWAYS-ON AGENTS (11)│
   │  Anthropic, or      │   │  in-session +       │   │  Beacon: wake on a   │
   │  Kimi/MiniMax/GLM/  │   │  on-the-machine     │   │  heartbeat, do work, │
   │  Qwen via gateway   │   │  + heartbeats       │   │  stay quiet otherwise│
   └─────────────────────┘   └─────────────────────┘   └─────────────────────┘
```

## The layers

**Context (01).** What loads every session: the `AGENTS.md` / `CLAUDE.md` hierarchy and `rules/*.md`. It's kept short on purpose, because every line costs attention on every turn.

**Capability (02).** What the harness can do: skills (named procedures), MCP servers (mail, calendar, search, your own services), and subagents (forked workers for parallel or heavy work). Most of the effort goes into keeping the set of skills small.

**Enforcement (03).** What must happen every time: hooks. Inject the current time on every prompt, block recursive deletes, ask before a remote pipe to a shell, scan for secrets before a push, format on save.

**Memory (04) and learning (05).** Memory writes a note so the next session doesn't repeat the mistake. The learning loop writes a work order that names the skill, rule, or agent file to edit so the cause gets fixed.

**The vault.** Every memory, learning, session journal, and project note is written here as plain markdown. It's under version control, and any model can read it. Everything else reads from it.

**Continuity (06).** How a session survives compaction and how the next one resumes. Session journals are keyed by thread, a SessionStart hook puts the last session's open items into context, and a post-compact hook restores state when the window is summarized.

**Session search (07) and second brain (08).** `mneme` indexes your past sessions into LanceDB so you can ask "when did we solve this before." The second brain embeds the whole vault into Qdrant so the agent can search its own notes by meaning, even when it doesn't know the filename.

**Multi-provider (09), crons (10), always-on agents (11).** Run the harness on a non-Anthropic model through a gateway, schedule work inside Claude Code and on the host machine, and stand up an agent like Beacon that wakes on a timer, does a slice of work, and stays quiet when there's nothing to say.

## Names you'll see in the docs

| Name | What it is | Doc |
|------|------------|-----|
| **mneme** | Search over your own Claude Code sessions, built on LanceDB. | [07](07-session-search-mneme.md) |
| **Beacon** | An agent that runs on a timer and does a chief of staff's job. | [11](11-always-on-agents.md) |
| **Slopless** | A rules file and linter that keep the harness's prose from reading as machine-written. | [12](12-prose-and-antislop.md) |
| **charter** | A file that says what one autonomous lane may decide alone and what it escalates. | [20](20-the-autonomy-charter.md) |
| **lane** | One autonomous harness with a charter, working on one slice of a larger project. | [21](21-lanes-and-the-cockpit.md) |
| **cockpit** | The operator's session. It runs no loop. It shows what needs a human and stages the rest. | [21](21-lanes-and-the-cockpit.md) |
| **seam** | The one ranked list where every lane's escalations reach a human. | [22](22-the-seam.md) |

## The rest of Part One

- **[12 Prose](12-prose-and-antislop.md)**: a rules file and a linter for the text the harness writes.
- **[13 Visual generation](13-visual-generation.md)**: logos, diagrams and hero images from one skill.
- **[14 Subagents and workflows](14-subagents-and-workflows.md)**: when to fork work, which model the fork runs, and workflows the harness writes itself.
- **[15 Loops and autonomy](15-loops-and-autonomy.md)**: three kinds of loop, and an overnight experiment.
- **[16 The fleet](16-the-fleet.md)**: the machines the harness runs on and what each one does.
- **[17 Settings](17-settings.md)**: the `settings.json` keys worth changing.
- **[18 MCP](18-mcp.md)**: how the harness reaches other systems, and why every MCP response is untrusted data.
- **[19 Running wide open](19-running-wide-open.md)**: the case for broad machine access, and the guards that have to come first.

For all of this as a narrative, read [the story](../STORY.md).

## Running more than one: Part Two

Docs 20 through 24 are about running several harnesses at once when you aren't watching any of them.

```
                    ┌────────────────────────────┐
                    │   YOU  ·  the cockpit       │  runs no loop of its own:
                    │   inspect · rule · stage    │  surfaces what needs a human
                    └──────────────┬──────────────┘
                                   │   the seam (22): one ranked human queue
              ┌────────────────────┼────────────────────┐
              ▼                    ▼                    ▼
       ┌────────────┐       ┌────────────┐       ┌────────────┐
       │  LANE A    │       │  LANE B    │       │  LANE C    │   each lane is a
       │  charter   │       │  charter   │       │  charter   │   FULL harness (the
       │  cursor    │       │  cursor    │       │  cursor    │   diagram above),
       └─────┬──────┘       └─────┬──────┘       └─────┬──────┘   held to a charter (20)
             └────────────────────┼────────────────────┘
                                  ▼
                    ┌────────────────────────────┐
                    │  SHARED FILES = the bus     │  handoff inbox · ledger · vault
                    │  lanes coordinate here      │  (files, never messages)
                    └────────────────────────────┘
```

Each lane is a full harness, the diagram at the top of this page, with a [charter](20-the-autonomy-charter.md) that says what it may decide alone. Lanes coordinate through shared files. You sit at the cockpit. It collects what needs a human from every lane and stages the rest.

- **[20 The autonomy charter](20-the-autonomy-charter.md)**: what a lane decides alone, what it escalates, and a log of every time that line moves.
- **[21 Lanes and the cockpit](21-lanes-and-the-cockpit.md)**: one project split across parallel lanes, and the operator session.
- **[22 The seam](22-the-seam.md)**: how escalations reach you and how that fails.
- **[23 Instruments](23-instruments.md)**: how to trust work you didn't read.
- **[24 The model budget](24-the-model-budget.md)**: judgment on the premium model, bulk work on cheaper ones.

[The philosophy](../PHILOSOPHY.md) calls the top level a Dark Factory. A person still works from the cockpit.
