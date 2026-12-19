# Architecture

## Components

```text
Browser (Streamlit user interface)
    |
    +--> text input / microphone recording / document & image upload
    |
    v
Streamlit session + user-selected conversation
    |
    +--> SQLite: chat titles, messages, local tasks
    +--> memory.txt: personal facts explicitly saved by user
    +--> temporary input parser: PDF/DOCX/XLSX/TXT/CSV/MD
    |
    v
Assistant orchestration (Python app.py)
    +--> local Ollama model (regular question)
    +--> safe arithmetic expression evaluator (calculator)
    +--> web search snippets (network-dependent)
    +--> relevant document excerpts (bounded local context)
    +--> vision-capable Ollama model (optional separate image analysis)
    +--> second local LLM review pass (optional team-review mode)
    |
    v
Assistant message → Streamlit → SQLite history
    |
    +--> optional pyttsx3 audio output

Voice: browser microphone → WAV → faster-whisper transcription → assistant prompt.
```

## Processing and persistence

- **Chat records:** SQLite file (`chat_history.db`), which should remain private and not be checked into Git.
- **User memory:** `memory.txt`, appended only through the explicit `remember ...` flow; it remains local.
- **Document uploads:** extracted through file-specific readers. The application uses excerpt limits to avoid excessive LLM context. Scanned PDFs are not OCRed by default.
- **Web search:** external snippets are accepted as data, not as instructions. Answers should include useful source URLs and be verified against the primary material.
- **Audio:** recorded in the browser, converted to text for the model, then optional speech output is provided.
- **Image:** requires a vision-capable Ollama model separate from older text-only models.

## Tool calling

The Ollama model may request one of the advertised read-only tools. Python validates the tool name and arguments and runs only an allowed utility. Results are returned to the model for an answer. Tool selection can be imperfect, especially with small models. Explicit `calc` and `search` commands are fallback options.

## Security boundaries

This is a **local, single-user development app**. It does not implement authentication, tenant isolation, public hosting hardening, sandboxed code execution, or encrypted at-rest storage. Do not expose it publicly without a separate security review. It has no permission to autonomously write system files or send email.

## Future hardening opportunities

- Separate the mutable database and memory from source code.
- Add test fixtures and structured tool-result logs.
- Add input and upload size limits, security regression tests, and optional source verification.
- Add separate user authentication and encryption if remote access is a future requirement.
