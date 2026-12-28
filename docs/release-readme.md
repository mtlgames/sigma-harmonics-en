# Sigma Harmonics (Nintendo DS) - English patch v{VERSION}

Unofficial fan translation of **Sigma Harmonics** (シグマ ハーモニクス, Square Enix / Think Garage, 2008) into English.
This is a patch only. It contains no game data; you need your own dump of the Japanese game.

## What is translated
- All dialogue, menus, notebook, skill and Echo names, location names, tutorials and system text
- Full-screen and sprite graphics that contained text: chapter and time cards, title screen, Super Reasoning menus,
  battle labels, Notebook buttons, the staff credits
- Dialogue bubbles are laid out left-to-right for the way the game is held (sideways, like a notebook), instead of the
  Japanese top-to-bottom column

## How to apply
1. You need the Japanese ROM: `Sigma Harmonics (Japan).nds`
   - {BASE}
   - MD5 721cf278bf87208f35ab77d51b1459c0
2. Apply `Sigma_Harmonics_EN_v{VERSION}.xdelta` with an xdelta patcher (xdelta3 command line, [xdelta UI](https://www.romhacking.net/utilities/598/), Delta Patcher):
   `xdelta3 -d -s "Sigma Harmonics (Japan).nds" Sigma_Harmonics_EN_v{VERSION}.xdelta "Sigma Harmonics (English).nds"`
3. The patched ROM should be: {PATCHED}.

Start a **new game or load a save** with the patched ROM. Existing save files work (checked with an end-game save);
savestates made with another build do not.

## Changes since v0.9.1
- The whole script was read again against the Japanese: over 300 lines changed (wrong speaker or clue names, stiff or
  unclear lines) and names made the same everywhere. Clues, hints and room names now match between story, menus and hints.
- Super Reasoning: long Echo descriptions no longer run off the screen, and long Echo names no longer overlap.
- Glossary, Notebook and battle Job Change labels that were cut off now fit.
- Graphics: cleaner menu buttons, clock and rank screens; the last Japanese label on the Great Clock screen is now English.
- The console's menu shows the English title.

## Tested on
DeSmuME (x64). Not tested on real hardware or other emulators.

## Known limits
- Skill names on the Descent grid and under the battle cards that are too wide for one line are shown on two lines of a
  tiny capital-letter font. Some players also find the dialogue font hard to read.
- Every line of dialogue was checked in the game's speech bubble, and the menus, sample story scenes, battles and Super
  Reasoning were checked in the game, but it has not been played from start to finish. If you find a problem, please
  report it with a screenshot.

## Credits
- Translation, ROM tool-chain and QA: minhnhattonthat, with extensive AI assistance (Claude by Anthropic) for translation drafts, the
  patching tools and testing. The translation was machine-assisted and has not been proofread by a native speaker.
- Romanisation of names follows official / fan sources (the chocomog257 guide), otherwise Hepburn.
- Staff credits in the patch are English transliterations checked against a published credits list.
- Sigma Harmonics is (c) Square Enix / Think Garage. This project is not affiliated with them. Please buy the game.
  Do not distribute patched ROMs.
