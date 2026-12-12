# Changelog

## 4.2.1

- `ste_check.py` counts words in any alphabet. Before, a word had to start with a Latin letter, so a Russian sentence had 0 words and no length finding.
- `ste_check.py` splits sentences before a capital letter of any alphabet, a digit or an opening quote (`"`, `'`, `(`, `«`, `“`, `„`). Before, only a Latin capital started a new sentence, so a Russian paragraph was one sentence.
- A number with a Russian unit (`10 мин`, `2 ч`, `5 ГБ`, `100 ₽`) counts as one word, and text in guillemets (`«…»`) counts as one word, as quoted text in English does.
- New tests in `tests/test_ste_check.py` (`TestNonLatinText`), including a check that Latin text gives the same counts as before.
- README: the note on Russian text now lists the rules to run on Cyrillic text.

## 4.2.0

- Profile for your languages, field, reader and terms: `.ste80/profile.md` in a project or `~/.ste80/profile.md`. Template: `profile.example.md`. SKILL.md reads it before Pass 1.
- Language packs in `references/lang/`. First pack: `ru.md`, a corpus of Russian AI tells from fsbtactic-code/pishi-normalno (MIT).
- The profile section in SKILL.md is shorter and has precedence rules: the project profile replaces the home profile, avoid and prefer apply only to edited prose, keep wins over avoid, and a language pack only adds tells. "How to work" starts with reading the profile.
- Examples no longer add facts: the dashboard and DNS examples now carry their details in the source text.
- Removed the STE overview image from a post by Karpathy. The README links to the post.
- `ste_check.py --avoid FILE` flags your own phrases, with an optional preferred word (`phrase -> preferred`). Rule name: `avoid`. Template: `avoid.example.txt`.

## 4.1.1

- Fork of `Dodaios/ste80-humanizer` (the original returned 404 on 9 December 2026; the fork starts from commit `dc94757`, as installed on 8 December 2026), maintained at `konon4/ste80-humanizer`. Install with `npx skills add konon4/ste80-humanizer`.
- Removed the promotional line and the third-party install and trending badges from the README.
- New README section on Russian text, with example requests.
- The skill text and the checker are the same as in 4.1.0.

## 4.1.0

- `ste_check.py` has new flags: `--select` and `--ignore` run or skip named rules, `--list-rules` shows all rule names, and `--max-findings N` lets a run with N findings or fewer pass. Contributed by @mvanhorn in #5.
- `ste_check.py` reads inline comments: `<!-- ste-check-disable -->`, `<!-- ste-check-enable -->` and `<!-- ste-check-disable-next-line -->`, each with optional rule names. An unknown rule name gives a `directive` finding.
- `ste_check.py --compare ORIGINAL REWRITE` lists numbers, code, CLI flags, URLs, quotes and hedges that a rewrite lost. Contributed by @mvanhorn in #6.
- New unit tests in `tests/`. CI runs them.

## 4.0.0

- SKILL.md is now 217 lines instead of 573, and about 2,650 words instead of 6,250. Pass 1 and Pass 2 are compact tables with one example per group.
- The full entries for the 26 AI tells moved to `references/ai-tells.md`. The worked example moved to `references/worked-example.md`.
- AGENTS.md now sets a limit of 500 lines for SKILL.md.

## 3.2.1

- LICENSE is now a plain MIT license. The blader/humanizer MIT notice moved to `THIRD_PARTY_NOTICES.md`.

## 3.2.0

- Cut SKILL.md down to what the model needs. The story of Karpathy's post, the note about the graphic and the sources moved out. They are in the README.
- Fixed a sentence in the README that had an AI tell.

## 3.1.0

- Renamed from `humanizer-ste80` to `ste80-humanizer` ("STE80 Humanizer"). Install with `npx skills add Dodaios/ste80-humanizer`. The slash command is now `/ste80-humanizer`.

## 3.0.0

- Rewrote SKILL.md from top to bottom for readability.
- New section "How to read this skill": two passes, §1 to §26 for AI tells, S1 to S15 for structure, the same fields in every entry.
- New section "The method": Karpathy's full tip, the ladder from writing to diagrams, HTML and video, why STE works on LLMs, a table of what 100% and 80% mean, and a note on errors in the graphic that came with his post.
- Pass 1 now covers all 26 patterns of blader/humanizer in the same order (adds hyphenated pairs, vague association, repeated heading, borrowed authority with prestige lists, and others), each with Watch for, Problem, and new Before/After examples. The MIT notice of blader/humanizer is in LICENSE.
- Pass 2 has 15 S-rules, each with 80% and Strict levels and examples.
- New worked example that shows the text after Pass 1 and after Pass 2.
- Return formats now include file mode, embedded mode and review mode.

## 2.0.0

- Renamed from `ste80` to `humanizer-ste80`. The skill is now a general humanizer that uses STE80 as its method.
- New Part 1: 23 AI tells in five groups (staging, rhythm, inflation, formatting, chat residue), inspired by Wikipedia's "Signs of AI writing" and blader/humanizer.
- Part 2: the 23 STE80 structure rules, now in compact form. The full rules with before and after examples moved to `references/ste80-rules.md`.
- New modes: Humanize (default), Light, Strict STE.
- New sections: Voice (match a writing sample), "Human quirks" to keep, contradiction flag in the fidelity rules.
- `ste_check.py` now also flags AI tells: not-X-but-Y, chatbot openers and closers, run-ups, fake depth, stacked hedges, vague authority, "-ing" riders, inflated significance and curly quotes.
- New eval case: `humanize-linkedin-post`.

## 1.0.0

- First release.
- 80% mode (default) and strict mode.
- 23 rules in six groups (sentences, verbs, words, structure, punctuation, what 80% relaxes), with before and after examples.
- Fidelity rules: keep every fact, keep uncertainty at its strength, add nothing.
- `references/word-swaps.md`: plain alternatives in ten groups, including typical LLM vocabulary.
- `references/strict-mode.md`: paraphrased ASD-STE100 Issue 9 rule sections and a final checklist.
- `scripts/ste_check.py`: dependency-free heuristic linter.
