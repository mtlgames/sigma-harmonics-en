# Status

Updated at the end of every session. Keep it to what the next session needs; history is in git.

- **Released:** v0.9.1 (beta), 2026-10-18. The tools on main reproduce its ROM byte for byte (SHA-1 8550cfa4...).
- **Synced** with translate-retro-game 6798875 on 2026-12-28.
- **Seen in game before the sync:** opening, field menus, notebook, save/load, Descent grid, first battle (docs/re/verify.md).
- **Story review** done 2026-12-28 on branch `review-fixes`: 12,266 of 12,266 rows read, 102 lines fixed; rest in docs/polish.md.
- **Visual QA** on the same branch: menus, first battle and 14 dialogue events played in part; every redrawn screen and
  relabelled texture compared with the Japanese as rendered data. Build SHA-1 9f917f68....
- **Not seen in game:** events 04088 04324 04354 04420 04560 (no rows shown from a cold boot), the Super Reasoning board,
  choices, later battles, results and rank, clock change, credits, game over.
- **Next:** the owner decides on docs/polish.md, merging `review-fixes` and releasing v0.9.2.
- **Open:** "Hidden Movement III" Notebook button unseen; list of valid battle ids unknown; release gates `textcover`
  and `boxes` have no complete record yet (docs/boxes.tsv, docs/text_unshown.tsv), so `tools/release.py` stops there.
