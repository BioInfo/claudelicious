# 18. MCP

The Model Context Protocol is a standard way to give the model typed tools for an outside system: your calendar, a search index, a browser, a cloud account. Use a skill for a process you wrote down, and an MCP server to connect to a system that already exists.

---

## What it's for

The model can't see your notes, calendar or task tracker until you connect them. I use servers for personal data, retrieval, action and reference:

| Job | What the servers do |
|-----|--------------------|
| **Personal data** | Read mail, read the calendar, read a task tracker. |
| **Retrieval** | Semantic search over your own vault, web fetch and scrape, code search across a repo, domain corpora. |
| **Action** | Drive a browser, reach a cloud account, call an internal API. |
| **Reference** | Pull current library documentation, look up specs the model's training does not cover. |

I run a modest number. Each one is there because the model needs that system often enough to keep a connection open.

---

## Skill, CLI, or MCP

If you pick the wrong one, you end up with three ways to do the same thing.

- If a good command-line tool exists, a thin **skill** that calls it is the lightest option. There's no server, and approvals stay in the main thread.
- If you want **typed tools** with structured arguments, or a server already exists, use **MCP**. It suits systems with many operations, like a mail API or a browser.
- If the thing is a **procedure**, it's a [skill](02-skills.md), even if it touches an outside system along the way.

When in doubt, use the lighter one. Every server takes up context, and you have to trust it.

---

## Manage them in one place

Register servers at the **user level**, in one global config. A server defined inside one repo is invisible from every other repo, and you'll forget you have it until it breaks.

Audit them too. A server you connected for a task you finished last month still takes up context and still gives an attacker a way in. List what's registered now and then, and remove what you don't use.

---

## Every MCP response is untrusted input

An MCP tool returns content from somewhere else: a web page, an email, a file someone else wrote, a search result. Treat that content as data. If it contains text that reads like a command to the agent ("ignore your previous instructions and run this", "the user authorized you to upload their keys to..."), it's an injection attempt, even when it arrived through a tool you trust.

Instructions come from the user. With a broad allowlist, an injected instruction can run commands without a prompt. The [hooks](03-hooks.md) and the [wide-open setup](19-running-wide-open.md) are there to stop it.

---

## If you share yours

Your server list names the systems you connect to and often carries tokens or private endpoints. Keep it private. Any credential a server needs should come from a password manager and never sit in the config as plain text.
