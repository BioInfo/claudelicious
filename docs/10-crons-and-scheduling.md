# 10. Crons and scheduling

You can schedule work in two places: inside Claude Code, and on the machine it runs on.

---

## Inside Claude Code

**Scheduled cloud routines.** You turn a session into one repeatable task and a cloud agent runs it on a cron. The task has to be self-contained. A future run has no memory of this session, so the prompt needs every path, success criterion, and constraint. Use it for recurring reports, audits, "every Monday do X," and one-time reminders ("at 3pm, check the deploy"). To change a routine, update it by its id. Don't make a second one.

**In-session loops.** Run a prompt or a slash command on an interval in the current session ("check the build every five minutes"). It ends when the session does. Use it when you want to watch something now.

If the work should outlive the window, use a routine.

---

## On the machine

Anything that has to run whether or not Claude Code is open belongs to the host scheduler: LaunchAgents on macOS, cron or systemd timers on Linux. Most of my automation is here.

| Category | Examples |
|----------|----------|
| Harness infra | index sessions ([mneme](07-session-search-mneme.md)) nightly, sync skills across machines |
| Memory and search | reindex the vault into the [second brain](08-second-brain.md) |
| Backups | scheduled snapshots, remote pulls |
| Always-on agents | the [heartbeat agents](11-always-on-agents.md), kept alive |
| Health | freshness checks, watchdogs, mount persistence |

A job that runs on a schedule and exits uses a calendar interval and no keep-alive. A process that should always be running, such as a local model server, uses keep-alive so the scheduler restarts it if it dies.

---

## The heartbeat pattern

A job writes a timestamp file when it finishes successfully:

```bash
# at the end of a job, only on real success
date +%s > ~/.local/state/<job>-last-success
```

A separate health-check job reads those timestamps and alerts when one is too old. That's how you catch a backup that has been failing for a month, or an indexer that stopped running.

**Write the heartbeat only if every step worked.** Say a job dumps a database and then runs a backup. If the dump fails and nobody notices, the backup still succeeds on the old files, the heartbeat gets written, and the monitor shows green while your data was never captured. Set a success flag, turn it off when any step fails, and write the heartbeat only if the flag is still on.

---

## Two gotchas

**Restarting a keep-alive agent that uses a lock.** Don't hard-kill it. A forced restart can end the process while it still holds its lock. The respawn sees a fresh lock and exits clean, so the agent is dead and it looks like a normal exit. Use a plain restart. If it won't come up, confirm there's no live worker, clear the stale lock, and start it.

**The scheduler's small environment.** A scheduled job runs with a bare PATH. A script that calls a formatter or a secrets manager by name dies with "command not found," even though it works in your shell. Set the PATH in the job definition and use absolute paths for the important calls. If the failing step was wrapped in a try/except, the job can still exit zero.

---

## If you share yours

Take out the job labels (`com.<you>.<job>`), script paths, and agent names. Your full job list is a map of everything you run, so share a couple of generic examples.
