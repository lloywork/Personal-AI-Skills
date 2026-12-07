# Card Content and American IPA

## Vocabulary, meanings, and examples

- Respect the requested count and scope. When selecting vocabulary from a source, prioritize words and phrases that help learners understand it, especially expressions whose meaning is hard to infer from their parts. `3000 CEFR A1` names the Anki note type; it does not limit the vocabulary to CEFR A1.
- Put the meaning used in the source first. Write a short, natural English sentence followed by its Vietnamese translation. Base examples on the source context when available. Paraphrase as needed without attributing new quotations, figures, or events to the source. Prefer the form shown on the card; add a brief base form or usage note only when helpful.
- Add a secondary meaning only when it is useful and distinct. If it is absent from the source, write a separate illustrative sentence. Pair each meaning with the example in the corresponding numbered field.

## Pronunciation sources

1. Look up the headword and its part of speech in Oxford Learner's Dictionaries or Cambridge Dictionary with OpenCode's built-in `websearch` and `webfetch`. Search with `NAmE`, `US pronunciation`, or `American English`. Fetch the entry directly if its URL is known. Check the part of speech when a dictionary has separate entries.
2. If the page fails to load or its extracted text omits IPA, check a `websearch` snippet from the same dictionary. Accept it only if the entry and relevant word form or part of speech match and the IPA is explicitly labeled `US` or `NAmE`. If the evidence is still insufficient, use the same built-in tools with the other dictionary. Move on after HTTP 403 rather than repeating the same fetch. Compare both entries when both are available and a pronunciation difference matters.
3. Keep the transcription consistent with one American variant. If a phrase or inflected form has no entry, derive its IPA only from checked component transcriptions and established pronunciation rules. State which forms were derived rather than listed directly.
4. Use `deepseek_search` or `deepseek_fetch` only on explicit request for the current task. If the evidence remains insufficient, leave `Pronunciation` blank and report the affected entries. Cite the dictionary entries actually used when sources are requested.
