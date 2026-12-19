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
removed, since the dialogue box shows it without one. Puppy item names and
descriptions are filled in from the DLC's templates ("[COAT] [BREED] Puppy")
for every breed and coat, since the game shows them already filled in.

Lines with only [NAME] (and [KEEPER]) in them, such as the "Pet [NAME]"
prompt, are filled in for every name in the DLC's pet and cat name lists,
since the game shows them with the name already in. Checked in game: this
works for the interaction prompts ("Nuggetをなでる"), but Nina's dialogue
lines with a name stay English even so. A pet the player renamed keeps the
English prompts. Bark bubbles ("Woof!|Arf!") are stored as choices
and shown one at a time, so each choice gets its own row too.

Rows from extra_strings.csv (Descriptor,English,Japanese) are added as they
are: text for things the game has no rows for in any language, such as the
names of new items (init.script points those items at these descriptors with
ItemSetName / ItemSetDescription).

Usage: python3 -I tools/dlc_strings.py <dlc.json> <out_dir> [extra_strings.csv]
"""
import csv
import json
import os
import sys

PREFIX_EN = "[KEEPER]: "
PREFIX_JA = "[KEEPER]："


def fill(template, values):
    for tag, value in values.items():
        template = template.replace(tag, value)
    return template


def main(dlc_json, out_dir, extra_csv=None):
    with open(dlc_json, encoding="utf-8-sig") as f:
        data = json.load(f)
    strings = data["strings"]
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

    for key, en_text in en.items():
        ja_text = ja.get(key, "")
        en_parts, ja_parts = en_text.split("|"), ja_text.split("|")
        if len(en_parts) > 1 and len(en_parts) == len(ja_parts):
            for e, j in zip(en_parts, ja_parts):
                pairs.setdefault(e, j)

    names = []
    for list_key in ("pet_names_m", "pet_names_f", "cat_names_m", "cat_names_f"):
        names += [n for n in data.get(list_key, []) if n not in names]
    keeper = {"[KEEPER]": en.get("keeper_name", "Nina")}, {"[KEEPER]": ja.get("keeper_name", "ニーナ")}
    for key, en_text in en.items():
        ja_text = ja.get(key)
        if not ja_text or "[NAME]" not in en_text:
            continue
        rest = en_text.replace("[NAME]", "").replace("[KEEPER]", "")
        if "[" in rest:
            continue
        for n in names:
            e = fill(en_text, {"[NAME]": n, **keeper[0]})
            j = fill(ja_text, {"[NAME]": n, **keeper[1]})
            pairs.setdefault(e, j)
            if e.startswith("Nina: "):
                j_bare = j[len("ニーナ："):] if j.startswith("ニーナ：") else j
                pairs.setdefault(e[len("Nina: "):], j_bare)

    breeds = [k for k in en if k.startswith("breed_") and k in ja]
    coats = [k for k in en if k.startswith("coat_") and k in ja]
    for b in breeds:
        tags = lambda lang: {"[BREED]": lang[b]}
        for t in ("item_puppy_name_breed", "item_puppy_desc_breed"):
            pairs.setdefault(fill(en[t], tags(en)), fill(ja[t], tags(ja)))
        for c in coats:
            tags = lambda lang: {"[BREED]": lang[b], "[COAT]": lang[c]}
            t = "item_puppy_name_coat"
            pairs.setdefault(fill(en[t], tags(en)), fill(ja[t], tags(ja)))

    rows = [(en_text, en_text, ja_text) for en_text, ja_text in pairs.items()]
    if extra_csv:
        with open(extra_csv, encoding="utf-8-sig", newline="") as f:
            rows += [tuple(r[:3]) for r in list(csv.reader(f))[1:] if len(r) >= 3 and all(r[:3])]

    os.makedirs(out_dir, exist_ok=True)
    for name, col in (("dlc_underdogs_en.csv", 1), ("dlc_underdogs_ja.csv", 2)):
        with open(os.path.join(out_dir, name), "w", encoding="utf-8-sig", newline="") as f:
            w = csv.writer(f, lineterminator="\r\n")
            w.writerow(["Descriptor", "Text"])
            for row in rows:
                w.writerow([row[0], row[col]])
    print(f"✓ {len(rows)} rows written to {out_dir}")


if __name__ == "__main__":
    main(*sys.argv[1:4])
