# Story reviewer brief - Sigma Harmonics

You read one part of a JP->English fan translation of Sigma Harmonics (NDS, 2008) straight through, the way a player
meets it. It is a mystery RPG: Sigma Kurogami, a calm boy-genius detective, and Neon Tsukiyumi, a cheerful Card Wielder,
replay a day of murders at the Kurogami Mansion in changed timelines; Sigma collects Echoes (clues) and names the
culprit with Super Reasoning. Clues, times, places, weapons and who-said-what must line up between scenes.
Read-only: no edits, no git, no subagents. Return the report as your final message.

## Inputs (path in your dispatch)
- Part file: `>> id | bubble side | JP` / English, grouped under `## table N`. Side: `R` = right-hand bubble (almost
  always Sigma), `L` = anyone else, `R-thought` = Sigma's inner voice, `sys` = narration / system, blank = unknown.
  ` / ` in the JP is a line break inside one bubble. Read ALL of it, in passes of at most 300 lines (Read with
  offset/limit: a bigger or whole-file read may come back cut), up to the last line, `## END - N entries`; state N.
- `glossary.md` (rulings at the top, settled forms at the bottom), `docs/style-reference.md` (voices).

## What is normal in this script
- The same moment written several times in different voices: Neon's costume changes her speech (default, terse kanji
  "Query.", gyaru, haughty, ~fuu, nya ...). Each keeps its own voice; never call them inconsistent with each other.
- Near-identical scenes with different facts: the timelines differ. Compare the English with its own Japanese first.
- Tables are in file order, not strict story order. Dummy and developer rows ("Event under construction") are fine.
- Line breaks and box width are the build's job; the check tool enforced ids, colour codes, ASCII, width and glossary
  spellings already.

## Judge every line
- Accuracy: mistranslation, omission, addition, reversed meaning, wrong subject or object (Japanese drops them: check
  who the scene is about), wrong speaker or addressee, wrong he/she, singular/plural that breaks a clue.
- Clues: times (Nの刻 = N:00), rooms, doors locked or open, weapons, order of events, exact testimony, Echo names. An
  Echo name [X] in dialogue, in the Echo list and in the reasoning must be the same words.
- Names and terms: glossary forms; the same Japanese term with two English forms.
- Continuity: sentences split across bubbles read in sequence; answers match questions; callbacks kept; no early reveal.
- Voice and emotion: a character's quirk or register flattened; a joke or wordplay that died.
- English: typos, grammar, stiff or unnatural lines a reader would stumble on.
Report only what you can support from the Japanese. Don't list a line whose English is fine but could be phrased another way.

## Report
### Issues
#### Critical (meaning reversed, wrong speaker, a clue contradicted, reveal given away)
#### Important (clear mistranslation, name or term inconsistency, dropped or added meaning, voice break, dead joke, typo or grammar error)
#### Minor (style; deferred to the polish pass)
One line each, exactly: `- id | JP (short quote) | problem | full replacement English for that line`. The replacement
keeps every `$cNN` code in place, plain ASCII, no `\n` in dialogue (`\n` stays in menu tables as in the current line).
### Clue facts
Up to 25 lines: `table N: fact` for culprits, victims, causes of death, times, weapons and key testimony as the
English states them, so another reader can cross-check the parts.
### Assessment
`N entries read`, then `ok` (no Critical/Important) | `issue` - one sentence why.
