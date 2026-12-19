# ZeroSievert-JapaneseModified

## Keep zerosievertmod.vdf in sync with meta.ini

Whenever you change `meta.ini`, update `zerosievertmod.vdf` in the same change.
`make publish` uploads to the Steam Workshop from the vdf, not from meta.ini.

- `changenote` = `"<version> - <changeNote>"`, from meta.ini's `version` and
  `changeNote` (e.g. `"v2.3.0 - Support the latest game update ..."`).
- `title`: same as meta.ini's `title`.
- `description`: if meta.ini's `description` changes, make the same change in
  the vdf. The vdf uses real line breaks where meta.ini has literal `\n`. The
  vdf's description also has extra closing paragraphs that meta.ini doesn't;
  keep them.
- The vdf is gitignored (it's local, with Windows paths), so editing it
  creates no git diff. Say in your reply that you updated it.

## Underdogs DLC text

The DLC's text is in `DLC/Underdogs/dlc.json`, keyed by language id, so under
`japanese_fix` it falls back to English. `make deploy` runs
`tools/dlc_strings.py`, which turns the DLC's English/Japanese pairs into rows
keyed by the English text; `init.script` loads them with `LanguageAddStrings`.
Checked in game: this works for Nina's fixed dialogue lines and the
interaction prompts (rows are generated per pet name for those), but not for
the adoption screen, popups, bark bubbles, puppy item names or Nina's lines
that name the pet; the mod can't change those. Rows that don't take effect
(bark bubbles, Nina's lines with names) are kept anyway, in case a game
update starts translating that text: don't remove them.

The same script adds rows for container names in the game's `chest.json` that
differ from their English row only in case ("Marat Loginov" vs
"marat loginov"), which otherwise stay English in every language.

Items with no rows in the game's language files (new pet items) are pointed
at descriptors with `ItemSetName` / `ItemSetDescription` in `init.script`;
their English and Japanese text is in `extra_strings.csv`.

Don't register the mod's language as `japanese` to get the DLC text: the game
then loads its built-in Japanese at startup and ignores the mod's until the
player switches languages.
