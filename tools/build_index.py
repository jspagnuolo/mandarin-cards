"""Validate every Mandarin card set and rebuild data/index.json."""
import datetime
import glob
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")
errors, sets = [], []

for path in sorted(glob.glob(os.path.join(DATA, "*.json"))):
    name = os.path.basename(path)
    if name == "index.json":
        continue
    try:
        with open(path, encoding="utf-8") as handle:
            card_set = json.load(handle)
    except Exception as exc:
        errors.append(f"{name}: not valid JSON ({exc})")
        continue

    for key in ("id", "title", "decks", "cards"):
        if key not in card_set:
            errors.append(f"{name}: missing '{key}'")
    if any(key not in card_set for key in ("id", "title", "decks", "cards")):
        continue
    if card_set["id"] + ".json" != name:
        errors.append(f"{name}: id '{card_set['id']}' must match the file name")

    for deck_id, deck in card_set["decks"].items():
        if deck.get("kind") != "phrase":
            errors.append(f"{name}: deck '{deck_id}' kind must be phrase")
        if not deck.get("name"):
            errors.append(f"{name}: deck '{deck_id}' needs a name")

    seen = set()
    for index, card in enumerate(card_set["cards"]):
        card_id = card.get("id")
        if not card_id:
            errors.append(f"{name}: card #{index} has no id")
            continue
        if card_id in seen:
            errors.append(f"{name}: duplicate card id '{card_id}'")
        seen.add(card_id)
        if card.get("deck") not in card_set["decks"]:
            errors.append(f"{name}: card '{card_id}' uses unknown deck '{card.get('deck')}'")
        for key in ("pinyin", "hanzi", "en", "tts"):
            if not card.get(key):
                errors.append(f"{name}: card '{card_id}' needs '{key}'")

    sets.append({
        "id": card_set["id"],
        "file": name,
        "title": card_set["title"],
        "subtitle": card_set.get("subtitle", ""),
        "order": card_set.get("order", 100),
        "count": len(card_set["cards"]),
    })

if errors:
    print("Problems found:\n  " + "\n  ".join(errors))
    sys.exit(1)

sets.sort(key=lambda item: item["order"])
index = {"updated": datetime.date.today().isoformat(), "sets": sets}
with open(os.path.join(DATA, "index.json"), "w", encoding="utf-8") as handle:
    json.dump(index, handle, ensure_ascii=False, indent=1)
print(f"OK: {len(sets)} sets, {sum(item['count'] for item in sets)} cards")
for item in sets:
    print(f"  {item['order']:>4}  {item['id']:<18} {item['count']:>5}  {item['title']}")
