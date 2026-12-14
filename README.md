# Mandarin Cards

Offline-first Mandarin flashcards for speaking and listening. Pinyin and English are primary; Chinese characters are included as a secondary reference and for accurate speech synthesis.

## Current scope

The first sample set, **Start speaking**, contains practical phrases, listening-repair language, travel basics, and a small Tai Chi vocabulary bridge. It is intentionally small enough to test the study method before expanding the curriculum.

Study directions:

- **English first** — recall and say the Mandarin.
- **Pinyin first** — recall the meaning.
- **Listen first** — play the phrase without a written clue, then identify it.

The audio controls use a Mandarin voice installed in the browser or operating system. Voice quality and offline availability vary by device; synthetic speech is a practice aid, not a substitute for correction from a native speaker or tutor.

## Run locally

```bash
python3 -m http.server 8000
```

Open `http://localhost:8000`.

## Validate card data

```bash
python3 tools/build_index.py
python3 tools/test_data.py
node --check app.js
```

## Layout

```text
index.html, style.css, app.js   app shell; no build step
sw.js                           service worker for offline use
manifest.webmanifest, icons/    install metadata
data/<set>.json                 one file per card set
data/index.json                 generated set index
tools/build_index.py            validates sets and rebuilds the index
tools/test_data.py              Mandarin-specific data checks
```

## Card format

```json
{
  "id": "repair-again",
  "deck": "repair",
  "pinyin": "Qǐng zài shuō yí biàn.",
  "hanzi": "请再说一遍。",
  "en": "Please say it again.",
  "tts": "请再说一遍。",
  "note": "Optional learning note"
}
```

Never rename an existing card ID after release: progress is stored against it in the browser.

## Publishing with GitHub Pages

Create a GitHub repository, push `main`, then enable Pages using the repository root. The app expects to be served over HTTP(S); opening `index.html` directly will not provide the service-worker/offline behavior.

## Source lineage

The structure and progress workflow were adapted from Joe's `italian-cards` repository. Mandarin-specific fields, listen-first study, speech controls, validation, and content are separate.
