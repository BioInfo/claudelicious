# 19. Running wide open

I run Claude Code with broad access on my personal machines, which I back up and can rebuild. Shell commands and MCP servers are open. File edits apply without a prompt. Long jobs run unattended overnight. None of this applies to a shared box or a work machine.

I built the guards before I opened anything up.

---

## Why I turned off most prompts

An agent that asks permission forty times an hour doesn't make you safer. You stop reading the prompts and hit approve without looking.

So I let the agent edit files and run commands freely, and I put the safety in code that runs whether or not I'm watching. I kept the few prompts I'd read.

---

## The threat to plan for

An agent with shell access could type `rm -rf /` by accident. The likelier attack is an **injected instruction**: text on a web page, in a repo file, or in an [MCP response](18-mcp.md) that tells the agent to chain an allowed command into something that leaks a secret or deletes your work.

How do you stop a hostile instruction that arrives through a channel you trust?

---

## The guards

In rough order of how much they do for me:

- **Hooks for anything that must never happen.** A recursive delete is refused before it runs. A command that pipes the internet into a shell, pairs a secret source with an outbound call, or redirects the API to an outside host stops for confirmation. A push is scanned for secrets first. These are [hooks](03-hooks.md) because an injected instruction can talk the model out of a written rule, and a chained command can slip past a deny list.
- **No secrets in cleartext.** Every key, token, and credential goes through a password manager. There's no `.env` full of keys on the disk for an agent to find.
- **Layered backups.** The worst case should be "restore from this morning." I keep versioned local snapshots plus an offsite copy.
- **A hard stop on anything that leaves the machine.**

---

## What still needs my approval

- **Inside the machine, it's open.** The agent can edit files, run commands and use my tools all night. The backups limit what a mistake can cost.
- **At the edge, it asks.** Pushing, deploying, deleting remote data, or moving money stops for me every time, however trivial it looks, because an injected instruction could do the most damage there.

---

## Before you copy this

This is a personal-risk choice on personal machines that I back up and can restore. Don't turn off safety on a shared box, a work machine, or anything you can't afford to lose and rebuild. Build the guards first, then open things up.

If you pass this setup on to someone, send the guards with it. Your own allow and deny entries belong in [settings](17-settings.md) and [hooks](03-hooks.md), adapted to your machine.
