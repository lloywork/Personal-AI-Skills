# American English Audio

Use Microsoft Jenny (`en-US-JennyNeural`) via Edge TTS for the headword and every English example in a new batch. Use a different American English voice only if the user explicitly requests it, and apply that voice consistently throughout the batch. Send TTS only the English word, phrase, or example sentence to be spoken. Exclude the Vietnamese translation and surrounding source text.

When updating an example that already has audio, generate an MP3 of the new sentence. If audio generation fails, keep the old sentence and audio together until a replacement is ready or the user permits removing the old audio. For new notes, if retries fail and audio is optional, save the text and report which files are missing.

1. Use a Python interpreter that can import `edge_tts` and has `ffprobe` on `PATH`. If using a copy bundled with an add-on, locate the directory that contains the `edge_tts` package on the current machine and pass it with `--edge-tts-path`. Choose a Python version compatible with that copy. Use the current environment's proxy and dependency settings.
2. Create a UTF-8 JSON manifest in the session's temporary directory. Each item contains `filename` and plain English `text`:

   ```json
   [
     {"filename": "anki-cefr-a1-en-us-mandate-word-4bda4249e0a1.mp3", "text": "mandate"},
     {"filename": "anki-cefr-a1-en-us-mandate-ex1-7f1cff9e01f6.mp3", "text": "The board has a mandate to oversee the firm."}
   ]
   ```

   Use the `anki-cefr-a1-` prefix and label the file `word` or `ex1` through `ex3`. Calculate the filename's SHA-256 suffix from the voice ID and exact speech text; the example hashes are illustrative. Keep names stable across retries so valid audio can be reused, and generate a new name when the voice or speech text changes.
3. Resolve `scripts/synthesize.py` relative to the skill directory. Pass paths to the manifest and an existing temporary output directory on the current machine. Add `--voice <en-US-voice-id>` when requested.

   ```text
   python "<skill-dir>/scripts/synthesize.py" "<manifest.json>" "<existing-temp-dir>"
   ```

   The script validates the manifest, uses `HTTPS_PROXY` when set, retries transient failures, and checks MP3 format and duration with `ffprobe`. Use only the files listed in `ready`, even if a partial failure leaves other files in the directory. Avoid concurrent batches that could trigger rate limits.
4. Import each verified MP3 with `tools.anki.store_media_file` using an absolute `path` if accessible to MCP. If path access is restricted, pass the verified file's bytes as base64 in `data`. Confirm storage before writing `[sound:<filename>]`, and use the actual filename returned by MCP. Leave existing collection media in place unless the user requests its removal.
5. After verifying the saved notes and media, remove only the temporary files created for this task, following the session's cleanup rules. Keep temporary media out of the skill directory.
