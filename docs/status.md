# Status

Updated at the end of every session. Keep it to what the next session needs; history is in git.

- **Released:** v1.0, 2026-12-28. The tools on main reproduce its ROM byte for byte (SHA-1 d64c8f74a97261a67e9319d3e3ecf55a9d168acd).
- **Synced** with translate-retro-game 6798875 on 2026-12-28.
- **Story review** done 2026-12-28: 12,266 of 12,266 rows read; docs/polish.md is all ticked.
- **Checked in game for v1.0:** every dialogue row in the real bubble (`tools/debug/rows.py`; row fed in, not reached by
  playing); every row of the menu, Notebook, Echo, Glossary, save/load, place-name and battle-bar tables on its own screen;
  the time change on the Great Clock, Super Reasoning in all chapters with a wrong answer, battles 1 and 119, a win's result
  window, both ways to lose, scenes of Movements III and IV.
- **Played for the guide, 2026-12-30:** all eight Movements to the end at rank S, with credits, rank screens and events 04088
  04324 04354 04560. Death Movement needed a memory setup (one-hit foes, full HP, no random fights).
- **Not seen in game:** ranks A, B and D, the save error messages, real hardware.
- **Not used by the game:** 04388 04726 04985 06365 (docs/re/verify.md). Rows without a draw record: docs/text_unshown.tsv.
- **Open:** the list of valid battle ids is unknown; issue #1 (font readability) waits for the reporter.
