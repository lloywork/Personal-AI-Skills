# Anki MCP Operations

## Preflight and previews

- Use `execute` and discover exact tool signatures with `search` in the `anki` namespace. Call `tools.anki.model_field_names` for `3000 CEFR A1`. Call `tools.anki.model_templates` the first time you use the note type or when checking rendering or audio. If the note type or fields do not match, report the mismatch. Do not substitute another note type or alter its fields, templates, or CSS to proceed.
- Use the deck specified by the user or clearly identified by context. Check it with `tools.anki.list_decks`. For a requested article subdeck, preserve the article title in `Parent deck::Article title`, such as `WSJ::Article title`. Create a missing deck only when requested. If a write has no identifiable destination, ask which deck to use.
- Before generating or storing audio, find candidate duplicates with `tools.anki.find_notes` using the note type and `noteid` or `English` fields. Use `tools.anki.notes_info` to confirm the word, part of speech, and sense. Check the `noteid` across the entire note type. Skip the same entry and sense in the same deck even if an older note has a different key. A parent-deck search may include subdecks; use `tools.anki.present_card` to confirm the actual deck when needed. Keep separate notes for the same word only when the user intends to distinguish parts of speech or senses. Do not bypass duplicate detection with `allow_duplicate`.
- For previews, tests, or requests to leave Anki unchanged, show the proposed content without creating decks, notes, or collection media. When the user clearly requests creation and the destination is known, write directly unless they request a preview first.

## Write and verify

1. Use `tools.anki.add_note` or `tools.anki.add_notes` with the confirmed `deck_name`, `model_name: "3000 CEFR A1"`, and the mapped note fields. Respect MCP batch limits. If a write errors or disconnects, look up the key before retrying so a completed write is not duplicated.
2. Use `tools.anki.update_note_fields` or `tools.anki.update_notes` only when the user requests changes to existing notes. Read the relevant fields first and change only the requested content and any linked fields needed for consistency. Keep revised examples paired with their matching audio. Write through MCP instead of editing the Anki database directly.
3. Read saved notes back with `tools.anki.notes_info`. Confirm the note type, IDs, field values, IPA, and sound references. Check media with `tools.anki.get_media_files_names`. When rendering matters, inspect a representative card with `tools.anki.present_card` without rating it or changing its review schedule.
