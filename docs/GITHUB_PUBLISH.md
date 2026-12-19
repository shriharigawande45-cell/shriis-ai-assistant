# Publishing on GitHub (Windows)

## 0. Confirm you are using your actual verified source

This portfolio kit intentionally **does not include a substitute `app.py`**. Copy your own working `C:\AI_chatbot\app.py` only after verifying that the correct Version 18 app runs on your laptop. Keep your original folder as backup.

## 1. Assemble a *new* release folder

1. Create `C:\Shriis_AI_Release`.
2. Extract the portfolio kit into that directory.
3. Copy `C:\AI_chatbot\app.py` into `C:\Shriis_AI_Release\app.py`.
4. Do **not** copy `memory.txt`, `chat_history.db`, `.env`, or personal document uploads.
5. Add an optional `C:\Shriis_AI_Release\.streamlit\config.toml` copied from your working app.
6. Confirm requirements work in a clean environment if feasible.

## 2. Initialize Git locally

From Git Bash / Command Prompt (Git must be installed):

```bat
cd C:\Shriis_AI_Release
git init -b main
git status --short
git add .
git diff --cached --name-only
```

Only proceed if the staged file list has no secrets, `memory.txt`, databases or private uploads.

```bat
git commit -m "Prepare Shrii's AI portfolio release"
```

## 3. Create a remote repository

In GitHub, create a **new empty repository**, suggested name `shriis-ai-assistant`, with your chosen visibility. Do not initialize it with a README if you've already committed locally; this avoids an unnecessary merge. Copy its remote HTTPS URL.

```bat
git remote add origin https://github.com/YOUR-USERNAME/shriis-ai-assistant.git
git push -u origin main
```

Replace `YOUR-USERNAME` with your own GitHub username. Authenticate using the method offered by GitHub or your Git client; do not paste passwords or tokens into tracked files.

## 4. Finish the portfolio

- Capture and review five genuine screenshots and optionally a short local demo video.
- Update the README to reflect *only features you really tested*.
- Select a license deliberately if you're comfortable allowing reuse.
- Put repository and demo links on your resume or LinkedIn once published.

## Documentation

Official GitHub guide: https://docs.github.com/en/get-started/importing-your-projects-to-github/importing-source-code-to-github/adding-locally-hosted-code-to-github
Ignore rules: https://docs.github.com/en/get-started/git-basics/ignoring-files
