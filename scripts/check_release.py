"""Read-only local consistency and private-file check for a portfolio source folder."""
from pathlib import Path
import ast
import sys

root = Path(__file__).resolve().parent.parent
app = root / 'app.py'
print('Shrii\'s AI: local release check')
errors = []

if not app.is_file():
    errors.append('Missing app.py. Copy the working one from your C:\\AI_chatbot project.')
else:
    try:
        ast.parse(app.read_text(encoding='utf-8'))
        print('[OK] app.py has valid Python syntax.')
    except Exception as error:
        errors.append('Python syntax issue in app.py: ' + str(error))

for needed in ('README.md', '.gitignore', 'requirements.txt', 'docs/ARCHITECTURE.md'):
    if not (root / needed).is_file():
        errors.append('Missing release file: ' + needed)

for confidential in ('memory.txt', 'chat_history.db', '.env', '.streamlit/secrets.toml'):
    if (root / confidential).exists():
        errors.append('PRIVATE FILE IN RELEASE FOLDER: ' + confidential)

if errors:
    for issue in errors:
        print('[CHECK]', issue)
    sys.exit(1)
print('[OK] Initial source/privacy checks passed. Review `git status` manually before publishing.')
