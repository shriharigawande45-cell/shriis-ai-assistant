# Shrii's AI Assistant

**A locally run, multimodal personal AI assistant** built with Python, Streamlit and Ollama. Built and iteratively tested by Shrihari as a hands-on AI engineering project.

> **Repository status:** Portfolio release / local development demonstration. This repository describes the features of the Windows installation. Individual features depend on installed models, optional dependencies, and local configuration. This is not a hosted service.

## Highlights

- Chat interface with a custom assistant personality and adjustable settings.
- Local LLM conversations through Ollama, with `llama3.2:latest` as the tested text model.
- Multiple conversations stored in a local SQLite database, with rename/delete and text/JSON export.
- Personal memory saved to `memory.txt` when explicitly requested.
- Optional microphone input, speech transcription (`faster-whisper`), and voice output (`pyttsx3`).
- Search snippets from a public web-search provider and calculation using an AST-based safe calculator.
- Extract and discuss content from PDF, DOCX, XLSX, TXT, CSV and Markdown uploads.
- Optional image analysis using a separately installed vision-capable Ollama model, such as `gemma3:4b`.
- Local task list (save, complete, delete) and selectable assistant modes including Coding, Study, Research, and an extra AI review pass.

**What it does not do:** It does not autonomously execute arbitrary code, send email, edit your documents, send reminders, or manage online accounts. A second-answer review is not independent verification of facts.

## Quick start (Windows)

### Prerequisites

- Windows computer with Python 3.12, pip, and adequate memory/disk capacity for local models.
- Ollama installed and running. Download a compatible local LLM using `ollama pull llama3.2` if needed.
- A microphone for voice features; internet access for initial model downloads and web search.

### Installation

```bat
cd C:\AI_chatbot
python -m pip install -r requirements.txt
ollama list
python -m streamlit run app.py
```

Open `http://localhost:8501` in your browser. The installed models are shown in Settings. To enable image understanding independently, use `ollama pull gemma3:4b`, then select that vision model.

**Private data:** Do not commit `chat_history.db`, `memory.txt`, voice recordings, API keys, `.env`, or personal uploaded documents. See [Security and Privacy](docs/SECURITY_PRIVACY.md).

## Demo prompts

1. **Chat and expertise:** `Explain 5G network slicing to an engineering student.`
2. **Calculator tool:** `Calculate 250 multiplied by 48.`
3. **Search tool:** `What's the latest publicly available research in 6G?` (verify displayed links)
4. **Document analysis:** Upload a sample PDF or spreadsheet; ask for a summary.
5. **Personal memory:** `remember I am learning Python` followed by `What should I practice next?`
6. **Voice:** Record a short spoken question; play the reply.
7. **Optional image analysis:** Use an installed vision model and a non-sensitive sample image.

## Technology stack

Python · Streamlit · Ollama · Llama 3.2 · SQLite · faster-whisper · pyttsx3 · pypdf · python-docx · openpyxl · DDGS

## Project structure

```text
Shriis_AI/
├── app.py                       # Copy your VERIFIED working application here
├── requirements.txt             # Dependency install list
├── .gitignore                   # Keep private files out of Git
├── .streamlit/
│   └── config.toml              # Optional theme, from your working project
├── README.md
├── docs/
│   ├── ARCHITECTURE.md
│   ├── DEMO_SCRIPT.md
│   ├── TEST_PLAN.md
│   ├── SECURITY_PRIVACY.md
│   ├── GITHUB_PUBLISH.md
│   └── PORTFOLIO.md
└── scripts/
    └── check_release.py
```

The local runtime may create `chat_history.db` and `memory.txt`. These are intentionally **not** included in this portfolio kit.

## Architecture

See [ARCHITECTURE.md](docs/ARCHITECTURE.md) for the data flow and components.

## Verification and limitations

The original application has been reported working on Shrihari's laptop. The portfolio package is documentation prepared from the described implementation; test results and screenshots are not fabricated. Run the [test checklist](docs/TEST_PLAN.md) on the exact source you publish. AI outputs may contain factual errors, model tool selection can vary, web search requires a connection, and scanned documents can require OCR.

## Publishing

Read [GITHUB_PUBLISH.md](docs/GITHUB_PUBLISH.md) before making the repository public. Review staged changes carefully to avoid publishing private data. Add genuine screenshots under `docs/screenshots/` after masking or removing personal information.

## Author

**Shrihari** · Engineering student interested in AI, machine learning, telecom and advanced technology.

## License

Not selected yet. Choose a license explicitly before you want to grant reuse permissions; do not assume that publicly visible code is automatically licensed for reuse.
