# Sigma Harmonics (NDS) English translation

Skill: translate-retro-game (plugin, enabled in .claude/settings.json); `python tools/skill.py` prints its folder (env
`TRANSLATE_SKILL` overrides). Read its SKILL.md before ROM, text or QA work. Human contributors: README.md, CONTRIBUTING.md.

## Commands (run from repo root; venv with `pip install -r requirements.txt`; Windows: `.venv/Scripts/python`)
- Build:    `python -X utf8 tools/build.py` -> build/sigma_en.nds (`--marker` id build, `--identity` check; checks rom.sha1 first)
- Check:    `python -X utf8 tools/check.py` (every test file + lint, in parallel; pre-commit and GitHub CI run it; ROM tests skip without ROM)
- Extract:  `python -X utf8 tools/text.py extract` (writes missing script/*.json only)
- Smoke:    `python -X utf8 tools/skill.py emu.py build/sigma_en.nds --out work/qa/smoke --route tools/routes/newgame.txt --shot-every 150 --smoke --sheet`
- Debug:    `python -X utf8 tools/debug/tour.py [TABLE..]` plays dialogue events from a cold boot (no save) ->
  work/qa/events/<table>/sheet.png + report.tsv (rows shown/total); `--rooms [N..]` warps to rooms, `--scenes` menus.
  `tools/debug/rows.py --only ID,..` draws single dialogue rows in the bubble. See tools/debug/.
- Review:   `python -X utf8 tools/batches.py chapters` + docs/story-reviewer-brief.md; fixes: `tools/batches.py fix FILE --dry`, then `fix FILE`
- Release:  `python -X utf8 tools/release.py --version X.Y` (all gates, patch, re-apply, audit, zip) -> release/.
  Never publish, push or upload without the maintainer's say-so.
- Clean:    `python tools/skill.py clean.py .` lists, `--yes` deletes. Don't copy clean.py here: old copies delete QA records.

## Paths
- Original ROM: `rom/Sigma Harmonics (Japan).nds` (gitignored, pinned in `rom.sha1`). Emulator: DeSmuME QA fork qa-6 in
  `tools/desmume/` (gitignored; `python tools/skill.py fetch_emu.py desmume`: headless, own ini per run, parallel-safe).
- Text: `script/NNNNN.json` (one per CPK string table; `id`, `jp`, `en`). Glossary + rulings: `glossary.md`. RE notes: `docs/re/README.md`.
- Table metadata (form, font per table): `tools/tables.json` (committed; regenerate with `tools/batches.py meta`, needs ROM).
- Code: `tools/` cpk.py (CPK/@UTF/CRILAYLA), rom.py (NitroFS cpk swap), strtab.py, text.py, build.py, nftr.py (fonts),
  scredit.py (screens, font/screens*.json), sprite.py (sprite cells, font/sprites.json), dlgfont.py (dialogue + arm9
  PATCH), gridfont.py (two-line skill names), echofont.py (long Echo
  names and Glossary terms). Fonts and licences: docs/fonts.md.
- Load a save: `--sav F.dsv --route tools/routes/continue.txt`. Make one without playing: tools/debug/capture.lua +
  mksave.py (card +0xa = room). Savestates go stale after any rebuild that changes file sizes (hang on loading).

## Rulings (why: docs/decisions.md)
- Game is played sideways; dialogue bubbles read left-to-right for the player via tools/dlgfont.py (font flags 2,
  arm9 patch, chunk glyphs). Bubble = 62 px x 12 lines, max 60 glyph records (else crash). RE: docs/re/README.md.
- A character with no glyph in the active font HANGS the game. Every char used must exist in every font that draws it.
- Batches: `tools/batches.py split|check|merge|pairs`; briefs docs/*-brief.md, style docs/style-reference.md. Echo names:
  `tools/echoes.py` -> build/echoes.tsv. Bisect a hang: tools/bisect_text.py. `--marker` skips dlgfont and gridfont.
- Player bug reports: GitHub issues (`gh issue list --label bug`). Copy the attached save into `work/states/`, reproduce
  in the emulator, fix, commit with `Fixes #N`, and update docs/status.md.

## Status
docs/status.md: done, next, open. docs/status.json: each phase's check (rules inside).
