---
name: anki-flashcard
description: Creates, previews, or updates English–Vietnamese Anki vocabulary flashcards for Vietnamese speakers learning English, using the 3000 CEFR A1 note type. Use for words and phrases from lists, articles, passages, or files, and for edits to translations, bilingual examples, American IPA, or en-US audio. Excludes reviewing, rating, and counting cards.
compatibility: Designed for OpenCode with Anki MCP and built-in websearch and webfetch. Audio generation needs Python, edge_tts, ffprobe, and access to Edge TTS.
---

# English–Vietnamese Anki Flashcards

Teach English to Vietnamese speakers using the exact Anki note type `3000 CEFR A1`. Use an English word or phrase as the typed answer, Vietnamese meanings as cues, and English example sentences with natural Vietnamese translations.

## Workflow

1. Identify the requested words, phrases, or source material, the card count if specified, and whether to create, update, or preview. For writes, resolve the target deck or existing notes and read [Anki MCP operations](references/anki-mcp.md) to check the note type and duplicates before generating or storing audio. Preview and test requests are read-only: show the proposed content without writing to Anki.
2. Read [Card content and American IPA](references/card-content.md) for vocabulary selection, Vietnamese meanings, bilingual examples, and pronunciation lookup. Use OpenCode's `websearch` and `webfetch` by default. If Oxford lacks usable evidence, try Cambridge, or vice versa. Use DeepSeek only if the user explicitly requests it for this task. Leave `Pronunciation` blank where IPA cannot be verified and identify the affected entries.
3. Map the content to [3000 CEFR A1 fields](references/note-type.md). For new notes, include American English MP3s for the headword and each English example by default. Use Microsoft Jenny (`en-US-JennyNeural`) for all clips in the batch to keep the cards consistent, unless the user explicitly requests a different American English voice. When creating or replacing audio, follow [American English audio](references/audio.md) and run the bundled script. Resolve bundled files relative to this skill's directory and use the current machine's dependencies and temporary directory. Keep updated examples and their audio in sync.
4. For authorized writes, save through Anki MCP and read the results back. Report the target deck, actual numbers created or updated and skipped, and any missing IPA or audio. Sync with AnkiWeb only when requested.
