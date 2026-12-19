# Security and Privacy

## Public vs. private source

**Safe to consider publishing (after reviewing):** `app.py`, requirements, docs, theme config, screenshots of non-sensitive demo content.

**Keep private:** `memory.txt`, `chat_history.db`, `.env`, `.streamlit/secrets.toml`, local model files, real resumes, personal uploaded PDFs/Excel, and recordings. `.gitignore` is included to reduce accidental commits, but you must inspect staged files before publishing.

```bat
git status --short
git diff --cached --name-only
```

Never commit credentials or personal information. If credentials were already committed, remove them from history and rotate them; adding an ignore rule does not erase old commits.

## Known security boundaries

- Single-user local Streamlit development app. No authentication or per-user authorization.
- Chat history and memory are stored in plain local files, not encrypted.
- Web search sends search text to an external search service; search engine providers can change.
- AI output may be incorrect and should not be trusted for important decisions without verification.
- The coding mode generates explanations/code but must not automatically run user-requested code.
- The local task list is deliberately not a privileged Windows automation agent.
- Avoid publishing local file paths, usernames, screen recordings with private data, or model metadata that reveals a specific private environment.

## Git checklist

1. Check `.gitignore` exists.
2. Review `git status --short` and `git diff --cached --name-only`.
3. Exclude or sanitize any identifying information before sharing screenshots.
4. Choose repository visibility intentionally. Public repository means public source, not private app data.
