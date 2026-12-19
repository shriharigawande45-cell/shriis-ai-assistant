# Test Plan / Release Checklist

**Status:** Template only. Do not declare an item "passed" until you've tested the exact candidate on your own Windows installation.

| Test | Steps | Expected result | Status |
|---|---|---|---|
| UI launch | `python -m streamlit run app.py` | Browser loads without a traceback | Not recorded |
| Local model | Ask a general question | Ollama returns an answer | Not recorded |
| Math | Ask `Calculate 250 multiplied by 48` | Correct answer: 12,000 | Not recorded |
| Explicit search | `search latest public 6G research` | Results or a clear error, not invented freshness | Not recorded |
| Memory | `remember I am learning Python`; restart | Memory used in next answer | Not recorded |
| SQLite persistence | Create a chat, restart app | Same conversation restored | Not recorded |
| Multiple chats | Create, rename and reopen | Conversations remain separate | Not recorded |
| PDF | Upload sample PDF and summarize | Answer grounded in extracted text | Not recorded |
| DOCX | Upload public sample Word file | Reads paragraphs/table text | Not recorded |
| XLSX | Upload spreadsheet with 2 rows | Extracts sheet names and values | Not recorded |
| CSV/TXT | Upload UTF-8 file | Reads contents | Not recorded |
| Voice | Record one short question | Transcription and text response appear | Not recorded |
| Spoken output | Enable audio and ask | Browser audio player appears (if TTS works) | Not recorded |
| Image analysis | Install vision model, upload image | Image-grounded response | Not recorded |
| Tasks | Add/complete/delete task | SQLite task status updates | Not recorded |
| Coding mode | Select Coding, ask Python question | Explanatory code answer, no code execution | Not recorded |
| Reviewer | Select Team review and ask | Second AI review pass attempted | Not recorded |
| Export | Download TXT/JSON | Files reflect selected conversation | Not recorded |
| Gitignore | `git status --short` | No personal DB, memory, secrets or uploads | Not recorded |

## Error handling

- Disconnect internet and test web-search failure without fabricated citations.
- Stop Ollama and confirm the app displays a useful fallback/error rather than claiming a reply.
- Upload an image with a text-only model: the app should instruct users to use a vision-capable model.
- Try an unsupported extension and an empty file; expect a clear validation message.

## Evidence tracking

Add your actual run date, Windows/Python/Ollama versions, model names, errors fixed, and anonymized screenshots here. Do not fabricate results.
