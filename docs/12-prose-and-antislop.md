# 12. Prose that doesn't read as machine-written

A harness writes a lot of text: docs, READMEs, reports, commit messages, research notes, the summary at the end of a long job. Left to its defaults, a model writes in a style people recognize at a glance. It hedges and pads, it reaches for the same phrases ("it's worth noting", "here's the thing"), it says things are important without showing why, and every paragraph comes out the same length. Readers who notice start to skim, and they stop trusting the parts that were checked carefully.

I use two things to fix it: a rules file that names the tells, and a linter that checks files after the model writes them. Both are in **[Slopless](https://github.com/BioInfo/slopless)**, and the linter is called **slopcheck**.

---

## The rules file

It lives in the [rules layer](01-rules-and-context.md) as one file, so every session and every skill that writes text works from the same list. It has to be concrete enough to check. "Write clearly" doesn't help. List the words and sentence patterns to avoid:

- **Banned words and phrases.** The inflated verbs (delve, leverage, unlock), the empty intensifiers (crucial, robust, seamless), the stock openers and closers, the announcers ("here's why", "the real question is"), the copula dodges ("serves as", "functions as"). You can grep for all of these.
- **Structural tells.** Defining a thing by what it isn't ("it's not X, it's Y"), a closing line that restates the paragraph as an epigram, rule-of-three rhythm, three sentences of the same length in a row, a heading over every two paragraphs. No single word marks these, so a word list misses them.
- **House choices.** Some lines are taste: no em dashes, contractions where the sentence is just talking. Mark them as yours so nobody mistakes them for universal rules.

Keep the file short enough to load every session. A long one takes up context the task needs.

---

## The linter

A model can skip a rule it has read, so the check runs after the write. slopcheck reads a Markdown file and prints one line per hit, with a code, the matched text and the fix:

```
draft.md:1: [W02] intensifier: "crucial" -> cut the adjective; give the number or the effect
draft.md:3: [W24] copula-dodge: "serves as a" -> is / has
```

Wire it as a `PostToolUse` hook on Markdown writes (see [hooks](03-hooks.md)). The model sees the report in the same turn and fixes the lines before you read the file. If you install Slopless as a Claude Code plugin, it does this for you.

If the model keeps finishing writes without fixing the hits, use the deny-then-inject pattern from [03](03-hooks.md#deny-then-inject-making-a-rule-actually-fire). Deny the first doc write of the session and give the rules as the reason, so the model has read them before it writes anything.

---

## What the linter can't catch

It won't catch an invented detail that sounds helpful and isn't true, a paragraph that says nothing new, or a summary that repeats the doc it closes. So check in two passes:

1. **The linter.** Zero hits before anyone reads the file.
2. **The read.** A person, or the model reviewing its own output against the rules file, looks for claims with no source, padding, and structure that only exists for rhythm.

Reading takes judgment, so do it on a draft that's already past the linter.

---

## If you share yours

You can point to Slopless for the universal tells. If you share your house choices, label them as taste. Keep anything that names your projects, people or hosts private.
