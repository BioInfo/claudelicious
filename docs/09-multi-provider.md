# 09. Claude Code on other models

You can point Claude Code at Kimi, MiniMax, GLM, or a local Qwen and keep every skill, hook, and memory you built. You switch models with one command.

It takes some tuning, because the harness assumes Anthropic's API in a few places.

---

## The architecture

Don't put a provider's raw API key in the client. Route everything through a gateway, such as a self-hosted LiteLLM instance. The gateway holds the real keys, and the client carries a virtual key that only works on the gateway. That gives you spend per host, rate caps, and one place to rotate credentials.

```
Claude Code client
   ANTHROPIC_BASE_URL  = <gateway-host>:4000
   ANTHROPIC_AUTH_TOKEN = <virtual key>
        │
        ▼
   LiteLLM gateway  ──►  maps model name → provider API
                    ──►  holds the real keys (kimi, minimax, glm, qwen)
                    ──►  logs spend per key
```

Claude Code speaks the Anthropic API, and the gateway translates that to whatever the provider speaks.

---

## The launcher

Wrap each provider in a shell function that sets the environment and then launches `claude`. The shared part clears the Anthropic variables and points the client at the gateway:

```bash
# shared, runs for every non-Anthropic mode
unset ANTHROPIC_MODEL ANTHROPIC_API_KEY CLAUDE_CODE_OAUTH_TOKEN
export ANTHROPIC_BASE_URL="$GATEWAY_URL"
export ANTHROPIC_AUTH_TOKEN="$(pass show <your-vk-path> | head -1)"
export API_TIMEOUT_MS=3000000
```

Then an alias per provider sets the model and the output ceiling. Claude Code has three model tiers (Opus, Sonnet, Haiku), so a provider with one model needs all three pointed at it or tier routing fails:

```bash
# example: a single-model provider
export ANTHROPIC_DEFAULT_OPUS_MODEL="<provider-model>"
export ANTHROPIC_DEFAULT_SONNET_MODEL="<provider-model>"
export ANTHROPIC_DEFAULT_HAIKU_MODEL="<provider-model>"
export CLAUDE_CODE_MAX_OUTPUT_TOKENS=64000   # provider-specific
claude --dangerously-skip-permissions \
       --disallowedTools WebSearch WebFetch \
       --append-system-prompt "$PROVIDER_PROMPT"
```

I use one short alias per engine, `c<provider>`, plus one that goes back to Anthropic.

---

## What to change or turn off

| Setting | Why | What to do |
|---------|-----|------------|
| `ANTHROPIC_BASE_URL` / `ANTHROPIC_AUTH_TOKEN` | route to the gateway, authenticate with a virtual key | set both |
| The three tier model vars | a single-model provider has no Opus/Sonnet/Haiku split | point all three at the one model |
| `CLAUDE_CODE_MAX_OUTPUT_TOKENS` | providers cap output lower than Anthropic | set per provider (32K to 64K) |
| `CLAUDE_CODE_DISABLE_ADAPTIVE_THINKING` | adaptive thinking is an Anthropic-API feature | set to `1` for providers that do not support it |
| `WebSearch` / `WebFetch` | the built-in web tools bypass your gateway and call Anthropic | disable with `--disallowedTools`, route web through an MCP instead |
| agentic child endpoint | a `claude -p` child needs reasoning_content preserved | use the gateway's coding/anthropic endpoint (a generic `/v1` drops reasoning and the child loops) |

For the disabled web tools, tell the model in the appended system prompt that the gateway has no WebSearch or WebFetch and that it should use your self-hosted scraping MCP. If you don't, it wastes turns finding out.

---

## Quirks by provider

I've run all of these.

- **Kimi.** Strong, with a large context, but parallel tool calls fail at a meaningful rate on a busy week. Use sequential calls and send heavy fan-out elsewhere. Thinking is set by keywords in the prompt (`[[think]]` / `[[fast]]`).
- **MiniMax.** Limits concurrent tool calls hard. Keep tool use sequential.
- **GLM.** Handles concurrency well and has a high output ceiling. A good default for fan-out.
- **Qwen (local).** No rate limit, because it's your own hardware. Parallel calls are fine. Turn off adaptive thinking, which it doesn't support.

When a provider returns a 429 or times out, switch models. Retrying the same one usually gets you another 429.

---

## Adding a provider

1. Add the model to your gateway with the provider's key, and give it a route name.
2. Mint a virtual key for the client and store it in your password manager.
3. Write a launcher alias: set the base URL and auth token, point the three tier vars at the model, set the output ceiling, and disable adaptive thinking if needed.
4. Disable WebSearch and WebFetch, and append the system prompt that points web work at your MCP.
5. Test it with a tool call and a multi-step task before you trust it. A "hello" doesn't tell you much. Check that spend is logging on the gateway.

---

## Sending bulk work to a cheaper model

Once you have a flat-rate model wired up, you don't have to spend the flagship's quota on grunt work. Send the flat-rate model mechanical refactors, near-identical edits and boilerplate.

I wrap this in a `delegate` skill that launches the cheap engine as a `claude -p` child through the gateway. **It's opt-in.** It runs only when you name it, and a plain "handle this" stays on the flagship.

**Keep judgment and architecture on the flagship**, in your main context.

**Match the engine to the work.** Engines differ: one may handle parallel batch edits well, while another is better at a long tool loop or one big read. If you send a fan-out job to an engine that wants sequential calls, you get a wall of rate-limit errors.

**Check everything yourself.** The flagship writes the full spec before the child launches: the task, the scope, the acceptance criteria, and the check that proves it's done. Afterwards the flagship reads the git diff and runs that check.

---

## If you share yours

Replace the gateway host, the virtual-key path, and any model route names with placeholders. Never put a raw provider key in a launcher.
