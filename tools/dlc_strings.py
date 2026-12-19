"""Build extra language rows that translate the Underdogs DLC's English text.

The DLC keeps its text in DLC/Underdogs/dlc.json, keyed by language id, and
only knows the built-in ids ("japanese", ...). Under the mod's language,
"japanese_fix", it falls back to its English text. Some of that English text
is still translated in game (the DLC's "Who are you?" showed as the mod's
あんたは誰だ？), so the game looks some text up by its English wording.

This writes two CSVs for LanguageAddStrings, keyed by the English text:
  dlc_underdogs_en.csv  english:      <English text> -> <English text>
  dlc_underdogs_ja.csv  japanese_fix: <English text> -> <DLC's Japanese text>
For speaker lines ("[KEEPER]: ...") it also adds the text with the prefix
removed, since the dialogue box shows it without one.

Usage: python3 -I tools/dlc_strings.py <dlc.json> <out_dir>
"""
import csv
import json
import os
import sys

PREFIX_EN = "[KEEPER]: "
PREFIX_JA = "[KEEPER]："


def main(dlc_json, out_dir):
    with open(dlc_json, encoding="utf-8-sig") as f:
        strings = json.load(f)["strings"]
    en, ja = strings["english"], strings["japanese"]

    pairs = {}
    for key, en_text in en.items():
        ja_text = ja.get(key)
        if not ja_text or ja_text == en_text:
            continue
        pairs.setdefault(en_text, ja_text)
        if en_text.startswith(PREFIX_EN):
            ja_bare = ja_text[len(PREFIX_JA):] if ja_text.startswith(PREFIX_JA) else ja_text
            pairs.setdefault(en_text[len(PREFIX_EN):], ja_bare)

    os.makedirs(out_dir, exist_ok=True)
    for name, col in (("dlc_underdogs_en.csv", 0), ("dlc_underdogs_ja.csv", 1)):
        with open(os.path.join(out_dir, name), "w", encoding="utf-8-sig", newline="") as f:
            w = csv.writer(f, lineterminator="\r\n")
            w.writerow(["Descriptor", "Text"])
            for en_text, ja_text in pairs.items():
                w.writerow([en_text, (en_text, ja_text)[col]])
    print(f"✓ {len(pairs)} DLC rows written to {out_dir}")


if __name__ == "__main__":
    main(*sys.argv[1:3])
