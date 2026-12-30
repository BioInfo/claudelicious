# 08. The second brain

[mneme](07-session-search-mneme.md) searches your sessions. This searches the vault: your notes, memories, learnings, and project docs. Once you have tens of thousands of files, `grep` isn't enough. Related notes often use different words, and an exact search only finds the term you typed.

Every memory, learning and journal is already in the vault as markdown, so embedding the vault lets the agent search all of it by meaning.

---

## The data flow

```
vault (markdown files)
   │  nightly indexer on the GPU box
   ▼
chunk  →  dense embedding  +  sparse BM25 tokens
   │
   ▼
Qdrant (vector DB on the GPU box)
   collections, versioned behind an alias
   dense vectors + sparse vectors + a cross-encoder reranker
   │  REST API on the GPU box
   ▼
MCP proxy (thin client, runs where Claude Code runs)
   translates tool calls → HTTP, resolves local file paths, does MOC rollup
   │
   ▼
Claude Code session
   tools: search_vault, search_all, list_collections, get_document
```

---

## The parts

**The vault comes first.** Everything is written there as plain markdown, and the index is built from it. You can replace the whole search stack and lose nothing.

**The indexer runs on the GPU box.** A nightly job splits each changed file into chunks, computes a dense embedding and a sparse BM25 representation, and writes them to Qdrant. It only touches what changed.

**Qdrant holds the index.** Each chunk has a dense vector (similar meaning), a sparse vector (exact terms), and a payload with the file path and text. A cross-encoder reranks the results. Collections are versioned (`v1`, `v2`, ...) and an alias points at the current one, so you can switch to a new index without changing the clients that use the alias.

**Search has three modes.** `dense` is pure similarity. `hybrid` is dense plus BM25, merged. `agentic` breaks the query down and expands it, runs hybrid search, and then reranks. Agentic is the default in a session because it handles a vague question better.

**The proxy is thin.** On the workstation, the MCP server is a small HTTP client with no local model and no local vector database. It turns tool calls into REST calls, maps the GPU box's file paths to local ones, and does the MOC rollup below.

---

## MOC rollup

When a hub note (an index, a map of content, a README) comes up in the results, the proxy reads it, follows its `[[wikilinks]]`, and adds the linked notes to the end of the results. The original ranking stays the same. There are limits: only the top few hubs expand, and each one adds a bounded number of notes.

A hub note is a set of related notes somebody picked by hand. Following its links pulls in related notes you didn't search for.

---

## Memory and learning feed the vault

[Memory](04-memory.md), [learning](05-learning-loop.md), and [continuity](06-continuity.md) all write to the vault, and the indexer picks them up:

```
a correction → a feedback memory in the vault
a promotion  → a learning entry in the vault
a session    → a journal in the vault
   │
   ▼  nightly indexer embeds the new files
   ▼
next session: "what did we decide about the backup pipeline?"
   → surfaces the feedback and reference notes by meaning,
     even though they use their own words and you forgot the filename
```

---

## Running the index

**A thin client with the model somewhere else.** The model and the database live on a machine with a GPU, and the workstation runs only the proxy. To upgrade the embedding model you reindex on the GPU box, and no client code changes. The box has to be reachable, which a private network handles.

**Update every client when you upgrade.** When you promote a new collection or move the alias, any machine or CLI that names a default collection has to change in the same pass. If you miss one, the old collection still answers with worse results and nothing errors.

---

## If you share yours

The architecture is fine to publish. Take out the GPU host, the IP, the collection names, and the proxy paths. Never publish the vault or its index.
