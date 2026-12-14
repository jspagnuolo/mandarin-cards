# Project notes

This is Joe's offline Mandarin speaking-and-listening flashcard app.

- Pinyin and English are the learning surfaces. Hanzi is secondary reference material.
- Every card needs stable `id`, valid `deck`, `pinyin`, `hanzi`, `en`, and `tts` fields.
- Keep phrases natural and useful in spoken Mandarin; do not manufacture examples merely to demonstrate grammar.
- Pinyin must use tone marks, not tone numbers. Preserve lexical tone spelling even when a note explains connected-speech tone sandhi.
- Verify new language content before committing it.
- Run `python3 tools/build_index.py`, `python3 tools/test_data.py`, and `node --check app.js` before committing.
- Test through a local HTTP server, including English-first, pinyin-first, and listen-first modes.
- Browser speech synthesis is a practice aid. Do not present it as authoritative pronunciation assessment.
