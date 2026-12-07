# 3000 CEFR A1 Note Fields

Use the exact note type `3000 CEFR A1`, ending in the digit `1`. Preserve field names and capitalization. Check the current fields through Anki MCP before writing.

| Field | Value |
| --- | --- |
| `noteid` | Stable key unique within this note type. For new notes, derive it from the deck, English entry, and part of speech. Normalize with Unicode NFC, case folding, and collapsed whitespace. One format is `cefr-a1-`, an entry slug, and the first 16 hexadecimal characters of the SHA-256 hash of the normalized JSON array `[deck, english, partOfSpeech]`. Include a stable sense identifier if deliberately splitting senses of the same part of speech in one deck. Preserve the key on existing notes. |
| `English` | One English word or phrase as the typed answer. Preserve the spelling and form being taught. |
| `Part of Speech` | Short Vietnamese label, such as `danh từ`, `cụm động từ`, or `thành ngữ`. |
| `Pronunciation` | Verified American English IPA between `/` delimiters. Leave blank when unverified. |
| `Part of Speech & Pronunciation` | The part of speech, one space, then IPA. Use only the part of speech when IPA is blank. |
| `Vietnamese 1` to `Vietnamese 3` | Natural Vietnamese meanings. Put the meaning used in context first and leave unused slots blank. |
| `Full Vietnamese` | Filled Vietnamese meanings in order, separated by `; `. |
| `Example 1` to `Example 3` | Match the meaning in the same numbered slot. Use an English sentence, `<br>`, then its Vietnamese translation in `<i>`. Bold only the target expression or its inflected form in the English sentence. Escape text before inserting HTML tags. Add a usage note after a further `<br>` only if needed. |
| `Sound_2` | `[sound:<file.mp3>]` for the English word or phrase. |
| `Example1_Sound` to `Example3_Sound` | `[sound:<file.mp3>]` for the English sentence in the matching `Example` field. Omit HTML, translations, and notes from narration. |
| `No.`, `Hint`, `Image`, `Sound_1`, `VN1_Sound` to `VN3_Sound` | Leave blank by default on new notes. If a `Hint` is requested, avoid revealing the answer. |

### Example field values

```json
{
  "English": "on the ropes",
  "Part of Speech": "thành ngữ",
  "Vietnamese 1": "đang ở thế lao đao",
  "Full Vietnamese": "đang ở thế lao đao",
  "Example 1": "The fund was <b>on the ropes</b>.<br><i>Quỹ đang ở thế lao đao.</i>"
}
```

The front shows the Vietnamese cues and prompts for the typed `English` answer. The back shows IPA, examples, and audio. The shared template has a pre-existing AwesomeTTS `en_GB` directive independent of the generated `en-US` files. Change that directive only if the user explicitly requests a template-wide change.
