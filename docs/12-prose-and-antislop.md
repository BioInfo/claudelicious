# 12 - Prose that doesn't read as machine-written

A harness writes a lot of text: docs, READMEs, reports, commit messages, research notes, the summary at the end of a long job. Left to its defaults, a model writes that text in a style people recognize at a glance. It hedges and pads, it reaches for the same scaffolding phrases ("it's worth noting", "here's the thing"), it stamps importance on claims instead of showing it, and every paragraph comes out the same length. Readers who notice it start to skim. They also stop trusting the parts that were checked carefully.

The fix has two parts: a rules file that names the tells, and a linter that checks files after the model writes them. The worked version of both is **[Slopless](https://github.com/BioInfo/slopless)**, which ships the rules file and **slopcheck**, the linter.

---

## The rules file

The standard lives in the [rules layer](01-rules-and-context.md) as one file, so every session and every skill that writes text works from the same list. It has to be concrete enough to check. "Write clearly" changes nothing. A list of words and shapes does:

- **Banned words and phrases.** The inflated verbs (delve, leverage, unlock), the empty intensifiers (crucial, robust, seamless), the stock openers and closers, the announcers ("here's why", "the real question is"), the copula dodges ("serves as", "functions as"). These are greppable.
- **Structural tells.** Defining a thing by what it isn't ("it's not X, it's Y"), a closing line that restates the paragraph as an epigram, rule-of-three rhythm, three sentences of the same length in a row, a heading over every two paragraphs. No single word marks these, which is why they survive a word list.
- **House choices.** Some lines are taste, not tells: no em dashes, contractions where the sentence is just talking. Mark them as yours so nobody mistakes them for universal rules.

Keep the file short enough to load every session. The [attention budget](../PHILOSOPHY.md) applies here like everywhere else: a long style guide competes with the task it's meant to improve.

---

## The linter

A rule the model reads is a rule it can skip under load, so the check runs after the write. slopcheck reads a Markdown file and prints one line per hit, with a code, the matched text and the fix:

```
draft.md:1: [W02] intensifier: "crucial" -> cut the adjective; give the number or the effect
draft.md:3: [W24] copula-dodge: "serves as a" -> is / has
```

Wire it as a `PostToolUse` hook on Markdown writes (see [hooks](03-hooks.md)). The model sees the report in the same turn and fixes the lines before you read the file. Installed as a Claude Code plugin, Slopless does this for you.

If the model keeps finishing writes without fixing the hits, move the check earlier with the deny-then-inject pattern from [03](03-hooks.md#deny-then-inject-making-a-rule-actually-fire): deny the first doc write of the session and inject the rules as the reason, so the model has read them before it writes anything.

---

## What the linter can't catch

A word list catches words. It doesn't catch an invented specific that sounds helpful and isn't true, a paragraph that says nothing new, or a summary that repeats the doc it closes. So the check runs in two passes, cheap first:

1. **The mechanical pass.** The linter, against the banned list and the house choices. Zero hits before anyone reads the file.
2. **The read.** A person, or the model asked to review its own output against the rules file, reads for the things grep can't see: claims with no source, padding, structure that only exists for rhythm.

The order matters. The read costs judgment, so spend it on a draft that's already free of the obvious tells.

---

## Why this belongs in a cookbook about systems

It's tempting to treat prose quality as a soft concern next to hooks and vector search. But text is the harness's most visible output. A run of reports that read as filler teaches people to skim everything the harness produces, including the one line that mattered. The answer is the same one the rest of this cookbook gives: write the standard down, then check it mechanically instead of hoping.

---

## Ship / scrub

- The pattern (a rules file of words and structural tells, a linter on write, a mechanical pass before a read) is generic. Ship it.
- The universal tells are safe to share, and Slopless already publishes them. Point to it instead of maintaining a copy.
- House choices that are only your taste can ship as an example, labelled as taste. Anything in your rules file that names your projects, people or hosts stays private.
