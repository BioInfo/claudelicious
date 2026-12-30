# 16. The fleet

You don't need several machines for any of this. Every pattern works on one laptop. But once you have a second machine, it helps to know which job goes where.

**Give each machine a role, and make one of them the source of truth.** If you have a pile of equal machines, you get sync conflicts and nobody can say which copy is right.

---

## The roles

You might put several of these on one box, and that's fine.

| Role | What it is | What runs there |
|------|-----------|-----------------|
| **Canonical workstation** | Where you work. The source of truth. | The vault, the skills, the full config, the password store. Interactive browser-driving (it has a display). Edits originate here. |
| **Always-on node** | A machine that stays on all the time. | Scheduled jobs, the heartbeat agents, anything that has to run whether or not you are at the keyboard. Lightweight self-hosted services. |
| **GPU box** | The heavy-compute machine. | Local models, the embedding and reranking for the [second brain](08-second-brain.md), the search index, the model gateway, training and batch jobs. |
| **Edge node** | A small, cheap, low-power machine. | Lightweight services, a test environment, anything that should stay on but doesn't belong on the workstation. |
| **Production host** | A box that faces outward. | The public web services, kept separate from everything personal. |

Move the scheduled jobs and agents off the workstation and onto the always-on node, and your automation stops depending on whether your laptop is awake.

---

## Pick one source of truth

Pick the canonical machine once and stick with it. It holds the vault, the skills, and the config, and everything else receives.

If you don't, two machines drift, each collects edits, and a sync flattens one into the other and drops work without an error. To prevent it, edits start on the canonical machine and flow outward, and the other machines are receive-only. If you want one area to flow back from one machine, open that exception on purpose.

Don't use file modification times to decide which copy is right. Use the designated machine and version history.

Two live sessions can still edit the same shared file at the same moment. The second one can overwrite the change you just made, and the service still comes back up green. Never restore your own copy over a shared file. Re-apply your change on top of whatever is there now, add only the files you touched, and read the result back.

---

## What moves between them

- **Config and skills** go out from the canonical workstation, so every machine runs the same harness.
- **The vault** is replicated, so the second brain and the agents on every machine read the same notes. One-way by default.
- **Heartbeats** are the small timestamp files from [scheduled jobs](10-crons-and-scheduling.md). They're collected so one health check can see every machine and alert when a job goes stale.

Call services by a stable network name. `localhost` assumes the service is on the same box as the caller, and with several machines it often isn't.

---

## Why bother

The agents run on the always-on node, the models on the GPU box, and the public services on the production host. You can close your laptop and the jobs keep running.

---

## If you share yours

Take out every hostname, IP, and tailnet address. A full map of your machines tells people a lot about what you run, so share the roles and a generic example.
