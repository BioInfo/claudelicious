# dossier: how to use it

A skill for people who keep getting asked *"Have you seen `<AI company>`?"* It works out what an AI company does, compares it with 3 alternatives plus building it yourself, and tells you whether to take the meeting, with 2-3 questions to ask if you do. You get a markdown briefing you can read in 3 minutes.

## Install

```bash
git clone https://github.com/BioInfo/claudelicious.git
cp -r claudelicious/skills/dossier ~/.claude/skills/
```

Next Claude Code session, the skill auto-loads. Fires on `/dossier <company>` and on the natural-language triggers in the frontmatter (`"have you seen X"`, `"decode X"`, `"should I take a meeting with X"`, `"what does X do"`, etc.).

## How a run goes

You say one of:
- `/dossier Glean`
- `Have you seen Writer Enterprise?`
- `Decode Acme Decision AI - they want to talk to me about analytics tooling.`

If your trigger already names the use case and the relationship (warm or cold), the skill goes straight to research. If not, it asks two questions before starting:

1. **What specific use case are you evaluating them against?**
   This determines whether the 3 alternatives are commercial-flavored, R&D-flavored, infra-flavored, or methodology-flavored. Without this, the alternatives are generic.
2. **Warm or cold?**
   Warm (private event invite, intro from someone you trust, conference booth where they sought you out) vs cold (inbound LinkedIn, generic press, you stumbled across them). Warm changes the verdict math and surfaces the "why they probably reached out" angle.

Then it dispatches parallel research:
- `WebFetch` on the homepage and the vertical/use-case page.
- 3-4 `WebSearch` calls for substance: founder interviews, vertical case studies, competitive landscape, engineering blog.
- Vault search for adjacent capabilities you already have (and for prior mentions of the company in your notes).

Then it synthesizes:
- One-sentence decode (without their marketing vocabulary).
- Actual substance vs marketing, with evidence.
- 3 contextual alternatives + 1 contrarian.
- Verdict + 2-3 prep questions in quoted form.
- Gaps in the research (what to ask in the meeting).

Output lands at `~/vault/research/companies/<slug>/dossier.md`.

## The per-company directory

The skill creates a directory, not a single file:

```
~/vault/research/companies/
└── acme-decision-ai/
    ├── dossier.md          ← the skill writes here
    ├── contacts.md         ← you populate over time
    ├── meeting-notes/      ← you populate over time
    └── artifacts/          ← decks, PDFs, screenshots
```

The skill only ever writes `dossier.md`. Everything else in the directory is yours. The skill will refresh `dossier.md` in place on subsequent runs (preserving the prior verdict in a "Previous decode" section at the bottom).

## Customizing the vault path

If your vault isn't at `~/vault/`, edit the SKILL.md after install and replace `~/vault/research/companies/` with your actual path. The skill body references the path in 4-5 places.

## Optional enhancements

The skill works with stock Claude Code tools (`WebFetch`, `WebSearch`, `Read`, `Write`, `Bash`, `AskUserQuestion`). Three optional upgrades:

1. **Self-hosted firecrawl MCP** - better at JS-heavy SPA marketing sites where `WebFetch` returns thin content. Edit Step 3 to add `mcp__firecrawl__firecrawl_scrape` calls in parallel with `WebFetch`.
2. **Semantic vault search** - if your Obsidian vault is indexed in a vector database with an MCP server, swap the `Grep`/`Glob` vault lookups for the semantic search MCP. Finds adjacent capabilities you'd miss with keyword grep.
3. **Cached alternatives** - if you repeatedly evaluate companies in the same use case (e.g., developer-tools vendors), save the 3+1 alternative set once at `research/Alternatives/<use-case>.md` and reference it from future dossiers. The skill suggests this when it notices a repeated pattern.

## What this skill won't do

- **Identify specific people to contact.** It tells you what to ask, and finding who to email is up to you.
- **Decode non-AI companies.** v1 covers AI, data and ML only, because other companies need a different set of alternatives.
- **Run trend research.** Use a separate trend-research skill for that.
- **Replace your judgment.** It'll say "skip the meeting" when the research supports it, and you still decide.

## Why it always compares

A writeup of one company tells you what they do. It doesn't tell you whether to care, so every dossier has the 3 alternatives and the "build internal" option.

"Build internal" is there because a consultancy's markup can buy less than hiring 2-3 senior people directly would.

## Tone

The skill writes in plain professional register. No em-dashes. No filler LLM intensifiers (transformative, leverage, unprecedented). No "honestly" / "to be honest" hedging. Skeptical analyst tone - real revenue and real customers earn acknowledgement, vague claims earn skepticism. If you want a different register, edit Step 6 of the SKILL.md.
