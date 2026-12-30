# 07. Session search (mneme)

[Continuity](06-continuity.md) gives you the last session on this thread. It can't answer "when did I solve this before?" You have months of work in transcript files, and **mneme** makes it searchable.

You ask in plain language, and it finds the session where you debugged the same thing in March, even if you don't remember the words you used.

mneme is open source (MIT).

---

## What it indexes

Claude Code writes one JSONL transcript per session under `~/.claude/projects/<encoded-path>/<uuid>.jsonl`. mneme reads those and keeps the parts worth searching:

| Record type | Kept | Dropped |
|-------------|------|---------|
| `summary` | the summary text | |
| `user` | plain-text messages | tool-result blobs |
| `assistant` | the text it wrote | thinking blocks, tool-use calls |

It keeps text of roughly 20 to 2000 characters, which leaves out short noise and giant tool dumps.

---

## The pipeline

```
session JSONL transcripts
        │  parse: keep summary/user/assistant text, drop tool noise + thinking
        ▼
        chunks
        │  embed: a local sentence-embedding model, asymmetric
        │         (documents and queries get different prefixes)
        ▼
   LanceDB table   ── id, session_id, project_path, timestamp,
        │              chunk_type, content, vector[768]
        │  incremental: an mtime state file means only new/changed
        │               transcripts get re-embedded
        ▼
   + a full-text (BM25) index on the content column
```

A state file records the modification time of every transcript already processed, so a nightly run only embeds what changed. It saves after each batch, so a crash doesn't lose the work already done.

I run it on a nightly timer (see [10](10-crons-and-scheduling.md)), and last night's sessions are searchable in the morning.

---

## Search

Each mode is better and slower than the one before:

| Mode | How it ranks |
|------|--------------|
| `vector` | cosine similarity on the embedding |
| `fts` | BM25 keyword match |
| `hybrid` | both, merged with reciprocal-rank fusion |
| `rerank` | hybrid recall, then a cross-encoder reorders the top candidates |

The default is `rerank`. It pulls a wide set of candidates with hybrid search, then a cross-encoder scores each one against the query, which is more accurate than similarity alone. Results are grouped by session.

A small skill wraps the query so you can use it mid-session. Ask "have we hit this before," get the past sessions, and keep working.

---

## Share one index across machines

If Claude Code runs on more than one machine, it's tempting to install the pipeline on each one and let it embed its own transcripts. Don't. The indexes drift apart. One machine gets indexed because it runs the nightly job, a second has the search skill but nothing behind it, and a third collects sessions for months that never get embedded. Nobody notices until a query that should find an obvious session comes back empty.

Run the indexing and the vector store on one machine, and have the others query it over the network. Every host then gets the same answer.

---

## Sessions and notes stay separate

mneme indexes your **sessions**, which is what you and the agent did. The [second brain](08-second-brain.md) indexes your **vault**, which is your notes, memories, learnings, and docs.

---

## Setting up your own

The config uses a `~`-relative database path and an embedder you can swap. Point it at your own transcript directory, and run it on whichever machine is always on.

Your transcripts have everything you've ever typed at the agent. The index is local, so don't publish the `.lance` store or the transcripts.
