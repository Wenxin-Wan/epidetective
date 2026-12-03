"""Add or change strings of the Work and cancer section in both languages at once.

    python3 scripts/workplace/add_strings.py strings.json

strings.json is {"key": {"en": "...", "zh": "..."}, ...}. Every key must carry both
languages and neither may be empty; the script refuses otherwise, and it refuses to
leave i18n/workplace/en.json and zh.json with different keys. The files of fr, es and ru
(same keys as en, or fewer: a missing key shows the English string) are filled by the translators.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
LANGS = ("en", "zh")


def main(path):
    new = json.load(open(path, encoding="utf-8"))
    bad = [k for k, v in new.items() if set(v) != set(LANGS) or not all(str(v[l]).strip() for l in LANGS)]
    if bad:
        sys.exit("add_strings: these keys need a non-empty en and zh: %s" % bad)
    files = {l: os.path.join(HERE, "i18n", "workplace", l + ".json") for l in LANGS}
    data = {l: json.load(open(files[l], encoding="utf-8")) for l in LANGS}
    for k, v in new.items():
        for l in LANGS:
            data[l][k] = v[l]
    if set(data["en"]) != set(data["zh"]):
        sys.exit("add_strings: en and zh keys differ: %s" % sorted(set(data["en"]) ^ set(data["zh"])))
    for l in LANGS:
        with open(files[l], "w", encoding="utf-8") as fh:
            json.dump(data[l], fh, ensure_ascii=False, indent=1)
            fh.write("\n")
    print("add_strings: %d keys written; %d keys per language" % (len(new), len(data["en"])))


if __name__ == "__main__":
    main(sys.argv[1])
