"""Mandarin-specific checks not covered by build_index.py."""
import glob
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
errors = []
latin_tone_number = re.compile(r"[A-Za-züÜvV][1-5](?:\b|$)")
hanzi = re.compile(r"[\u3400-\u9fff]")

for path in glob.glob(os.path.join(ROOT, "data", "*.json")):
    if path.endswith("index.json"):
        continue
    with open(path, encoding="utf-8") as handle:
        card_set = json.load(handle)
    for card in card_set["cards"]:
        prefix = f"{os.path.basename(path)}:{card['id']}"
        if latin_tone_number.search(card["pinyin"]):
            errors.append(f"{prefix}: use tone marks rather than tone numbers")
        if not hanzi.search(card["hanzi"]):
            errors.append(f"{prefix}: hanzi field contains no CJK character")
        if not hanzi.search(card["tts"]):
            errors.append(f"{prefix}: tts field contains no CJK character")
        if any("<" in card.get(field, "") for field in ("pinyin", "en", "hanzi", "tts", "note")):
            errors.append(f"{prefix}: card text must not contain HTML")

if errors:
    print("Problems found:\n  " + "\n  ".join(errors))
    sys.exit(1)
print("OK: Mandarin card fields passed focused checks")
