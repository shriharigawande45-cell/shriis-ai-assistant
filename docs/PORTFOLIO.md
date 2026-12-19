# Portfolio / Internship Presentation

## Project title
**Shrii's AI: A Local Multimodal Assistant with Intelligent Tool Routing**

## Project summary
Built a Python/Streamlit AI assistant using Ollama for local LLM conversations and SQLite for persisted chat sessions. Integrated bounded document extraction, web-search results, a safe calculator, optional voice interaction, vision-capable model support, and local task management. Iteratively built, debugged, and tested the application on Windows.

## Bullet points for an early-career resume

- Developed a local AI assistant using **Python, Streamlit, Ollama and Llama 3.2**, including a configurable chat UI and multiple persisted conversations.
- Integrated **PDF/Word/Excel/text extraction**, voice transcription and playback, web search snippets, and a safe calculator to extend question answering.
- Implemented **SQLite database persistence**, explicit long-term memory storage, local task tracking, and optional model-based second-pass review.
- Debugged package compatibility and Python errors while building and testing successive versions of the application on Windows.

## Honest explanation in interviews (30 seconds)

"Shrii's AI is a personal AI assistant I built in Python using Streamlit and Ollama. I wanted more than a basic chatbot, so I added conversation persistence, memory, tool routing, document readers, and optional voice and vision features. My main learning was bringing separate Python libraries into one working application, debugging real errors, and testing different user flows. It runs on my laptop, and I am preparing a clean GitHub release to demonstrate the project."

## Engineering challenges worth discussing

1. Why tool calling needs validation and bounded loops.
2. Why an AI model's training knowledge differs from live web search.
3. Why SQLite persistence differs from session-state history.
4. Why speech-recognition dependencies can fail because of incompatible libraries.
5. Limitations of extracting text from scanned PDFs or heavily formatted spreadsheets.
6. Privacy risks when a local project and its runtime data are published together.

## Avoid overstating

Do not claim that the assistant is deployed publicly, works on all devices, performs autonomous Windows automation, guarantees factual accuracy, or is production secure unless tested and verified.
