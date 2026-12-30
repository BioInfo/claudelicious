# Philosophy

These are the ideas behind the Claude Code setup in this repo. I call the setup a harness: everything around the model. Ideas 1 to 3 cover one harness, and idea 4 covers running several.

---

## 1. Build a system around the model

People work with these models at one of these levels:

```
Chatbot  →  Copilot  →  Agent  →  Harness  →  Dark Factory
```

Most people stop at level 2, Copilot. You ask a question and paste in the answer. You're faster, but you work mostly the same way you did before.

At levels 3 through 5 the model works inside a harness that keeps your rules and context and can run without you.

---

## 2. The attention budget

Every standing instruction costs attention on every turn, whether or not that turn needs it.

Load the detail only when a task needs it (**progressive disclosure**):

- The file that always loads stays short.
- Detail lives one layer down, in `rules/*.md`, in a skill's reference files, or in a doc the agent reads only when the task calls for it.
- You cut a rule because it's rarely relevant or because it conflicts with another one.

If the top file tries to hold everything, the agent stops following it.

---

## 3. A smaller library works better

Cut the skills you don't use.

A skill is a written procedure, and old ones need to be retired. A library of well over a hundred skills isn't stronger than one a third that size if half of them never fire, overlap, or contradict each other. The smaller one is faster to search, cheaper to maintain, and easier to trust.

The [learning loop](docs/05-learning-loop.md) fixes a [skill](docs/02-skills.md) you already have before it adds a new one.

---

## 4. The judgment budget

When several harnesses run unattended, you run out of attention before the model does. Every question an agent brings you costs attention on the day it lands, and if they bring you everything, you stop reading.

Give each agent a written [charter](docs/20-the-autonomy-charter.md) that says what it can decide alone. It handles those and only brings you the rest.

---

## The learning loop

When you correct the agent, this happens:

```
You correct the agent once
   │
   ├─►  memory writes a durable note          (the sticky note)
   ├─►  the learning loop writes a work order  (names the file to edit)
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

Agents that run on their own feed the same loop. When one brings you something its [charter](docs/20-the-autonomy-charter.md) should have covered, you edit the charter, the same way you'd edit a skill after a correction.

**The files are the source of truth.** The vault is plain markdown under version control, and no model or vendor owns it. The search index is built from the files and can be rebuilt from them. You can read everything the harness knows with `cat`.

**If it must happen every time, use a hook.** A model under load will skip a written rule. Blocking recursive deletes, injecting the current date and scanning for secrets before a push are all hooks.
