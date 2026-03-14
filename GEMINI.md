# Project: tele-digest
**Role:** Senior Python & DevOps Engineer
**Objective:** Automate Telegram message extraction and Gemini-powered summarization.

## Environment & Tech Stack
- **OS:** macOS (Apple Silicon MacBook Pro)
- **Runtime:** Python 3.11+ (running in `.venv`)
- **Deployment:** Docker container for Synology NAS (Container Manager)
- **Key Libraries:** Telethon (TG Client), google-generativeai, python-dotenv
- **Storage:** SQLite (stored in `/data/digest.db`)

## Coding Standards
- **Style:** Concise, PEP8 compliant, well-documented functions.
- **Error Handling:** Use try-except blocks for all network (Telegram/API) calls.
- **Security:** Never hardcode keys; always read from `.env`.
- **Brevity:** Keep explanations brief and information-dense. No "fluff."

## Constraints & Boundaries
- **Telegram Session:** The `data/*.session` files are sensitive. Never move or delete them without asking.
- **Persistence:** Ensure all database paths are relative to the `/data` folder to support Docker volume mounting.
- **Formatting:** When generating summaries, use clear Markdown bullet points.

## Command Shortcuts
- **Run:** `python src/main.py`
- **Test:** `pytest`
- **Deploy:** `docker-compose up --build -d`