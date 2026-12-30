<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/logo-banner-dark.png">
    <img src="assets/logo-banner-transparent.png" alt="Claudelicious" width="520">
  </picture>
</p>

# The story

I've built a Claude Code setup that remembers my corrections and runs jobs overnight, and I think it's worth the trouble. This is how the parts fit together. The [README](README.md) is the index, and [PHILOSOPHY](PHILOSOPHY.md) has the ideas in short form.

---

## Why people stop at Copilot

Most people who use these models are further from the frontier than they think. They opened a coding assistant, watched it write a function in four seconds, and decided they'd arrived.

I think of it as five levels:

```
Chatbot  →  Copilot  →  Agent  →  Harness  →  Dark Factory
```

Almost everyone stops at the second one. You ask a question and paste in the answer. It's faster than typing the code yourself, but you're still working the same way.

People argue a lot about which model is best this month. The models are getting closer to each other, and the one you pick today isn't the one you'll use in six months. You keep the memory, skills, hooks and scheduled jobs when you swap the model.

At levels three through five, the model has your rules and notes, and it can run without you.

---

## Five words

People use these five words to mean different things. Here's how I use them.

| Word | What it is |
|------|------------|
| **Model** | The LLM. |
| **Harness** | Everything around the model. |
| **Agent** | A model in a harness, given a goal and the room to pursue it. |
| **Skill** | A repeatable procedure the harness invokes by name. |
| **MCP** | Model Context Protocol. How the harness reaches your mail, your calendar, your files, your own services. |

---

## The architecture

A harness is built in layers. Each layer does one job and feeds the others.

**Context.** Every session loads a small set of standing instructions before you say a word: who you are, how you work, and the conventions that always apply. It's tempting to put everything here. The model reads every standing instruction on every turn, even when the rule only helps one task in fifty. The top file stays short, and the detail lives one layer down and loads when a task calls for it.

**Capability.** This is what the harness can do. Skills are named procedures, MCP servers connect it to other systems, and subagents take parallel or heavy work so the main thread stays clean.

**Enforcement.** Some things have to happen every time, and a model under load will skip a written rule. Those things get a hook. Inject the current date on every prompt, because the model is terrible at knowing what day it is. Refuse a recursive delete before it runs. Ask before a command pipes the internet into a shell. Scan for secrets before a push.

**Memory and the learning loop.** When you correct the agent, memory writes a note so the next session doesn't repeat the mistake. The learning loop writes a work order that names the skill, rule or agent file that caused it, so the mistake gets fixed at the source.

**The vault.** Every memory, learning, session journal and project note is written here as plain markdown. It's under version control, you can read it with `cat`, and no vendor owns it. The search index can be rebuilt from these files.

**Continuity and search.** Handoff notes carry the work through a summary and into the next session. The second brain embeds the whole vault into a vector index so the agent can search its own notes without knowing the filename. A separate system searches your past sessions, so you can ask "when did we solve this before" and get the session.

**Autonomy.** On top of all that, the harness can run unattended. You can point it at other models through a gateway, schedule jobs on the machine and inside Claude Code, and run agents that wake on a timer, do a slice of work, and stay quiet when there's nothing to say.

---

## The loop

```
You correct the agent once
   │
   ├─►  memory writes a durable note          (the reminder)
   ├─►  the learning loop writes a work order  (names the file to fix)
   │
   ▼
the broken skill / rule / agent gets edited at the source
   │
   ▼
all of it lands in the vault as plain markdown
   │
   ▼
the vault gets embedded and becomes semantically searchable
   │
   ▼
the next session starts already knowing what this one learned
```

A copilot forgets you when the window closes. A harness wakes up tomorrow knowing what annoyed you today.

The files are the source of truth, so the index is always built from something you can read and correct by hand.

---

## Cutting the skill library

Most "here is my setup" repos show a wall of skills as if the wall were the achievement.

Skills need retiring, like any other business process. I cut this library from well over a hundred skills to a few dozen. A smaller set is easier to search and maintain. In a bloated library, half the skills never fire, or overlap with something else, or contradict a neighbor, and the agent has to consider all of them on every turn.

I also run:

- A dozen or so MCP servers for things like the calendar, search, and the homelab's own services.
- Four kinds of memory file over tens of thousands of vault documents, all plain markdown.
- A handful of machines: a laptop, a GPU box, and a couple of always-on nodes.
- A few named agents, each with its own role and memory, for less than the cost of a couple of lunches a month.

---

## The night it ran without me

At the top levels, the harness runs while you're away.

The simplest version is a loop. You tell the harness to repeat something on an interval, or to keep going until a job is done. Next is a scheduled job on the machine that fires whether or not Claude Code is open. The last is an agent that wakes on a timer, picks up where it left off, does some work, and writes the result into the same vault everything else reads from. I run a few of those, and they coordinate through shared files.

One night I took a research loop from a public experiment, almost verbatim, changed two lines of configuration, pointed it at a GPU box and left it running overnight. By morning it had run well over a hundred experiments and beaten its baseline by better than twenty percent.

The machine had more than a hundred gigabytes of GPU memory available, and the agent had chosen to use six. Nobody would have guessed that without running the experiments, and nobody was going to run that many by hand. The agent did it overnight for the price of the electricity.

The loop it ran is simple:

> **Change. Measure. Decide. Repeat.**

I think the same loop would work on marketing copy or a pricing model. You need a problem where you can say what better looks like and measure it.

---

## Why I bother

I get more done in a day, and I can get from an idea to a working version a lot faster. Do that for a year and you're working on different problems than you were, because trying things got so cheap.

I think of the harness as an exoskeleton. An exoskeleton makes the person inside it stronger, and that person is still responsible for what it does. When the harness ships something wrong, I'm responsible for it.

I only let the harness do as much as I trust it to do. Plenty of people have the same models and the same tools and don't get far with them. You have to check that it can do a job before you hand the job over. I trust mine because the hooks always run and I can read every file. It's how I can sleep while the thing runs.

---

## Four of them at once

A few weeks after all of that was working, there was a morning with four harnesses running. They were working on different parts of the same project without waiting for prompts. One was writing docs. One was running experiments. Two were somewhere in between. My whole job that morning was to read one short list of things the four of them couldn't decide alone, rule on three of them, and go make coffee.

In a kitchen it's called running the pass. You stand at one station while the cooking happens at the others, check what comes through, and send back what's wrong.

I call each harness a lane. Each one has a markdown file, its charter, that lists what it can decide without me. Without a charter, all four would keep stopping to ask me things.

I'd also rename the last level. I called it Dark Factory, but I still have to make some of the decisions. There's one session, the cockpit, that runs no loop and exists to read the list and rule on it.

This layer is weeks old and still settling. I trusted it too early a few times, so I wrote [a doc](docs/23-instruments.md) on how to check work you didn't read.

There are five short docs on running several harnesses, starting at [the second diagram on the map](docs/00-the-map.md#running-more-than-one-part-two). Read them when one harness of yours has been boring for a month.

---

## Where to start

Move up one level from where you are. If you're at Copilot, that means your first skill and your first memory file. If you already have skills, it means the learning loop that keeps them current.

Start at [the map](docs/00-the-map.md), pick one pattern, adapt it to your own paths and hosts, and use it for a while.

---

## Going deeper

My book, **[Builder-Leader: The AI Exoskeleton That Crosses the Gap](https://builder-leader.com)**, covers why to build a harness, what it does to your career and how to bring a team along.

I write about this as it develops on two blogs: **[AIXplore](https://ai.rundatarun.io)** for the technical side and **[Run Data Run](https://rundatarun.io)** for leadership and strategy.
