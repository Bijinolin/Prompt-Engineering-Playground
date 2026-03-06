# Prompt Engineering Playground

A small web app to try different prompt patterns and generate prompts from a topic. Frontend + FastAPI backend.

## Structure

- **frontend/** — HTML, CSS, JS (no build step)
- **backend/main.py** — FastAPI app: serves UI and `/api/patterns`, `/api/generate`
- **common/prompts.py** — Prompt templates (edit to add your own)
- **common/prompt_utils.py** — Template rendering
- **app.py** — Optional CLI

## Run the website

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Start the server:
   ```bash
   uvicorn backend.main:app --reload
   ```

3. Open in the browser: **http://127.0.0.1:8000**

## Run the CLI

```bash
python app.py
```

Choose a pattern, enter your topic, and the generated prompt is printed.

## Add your own prompts

Edit `common/prompts.py`: add entries to `PROMPT_TEMPLATES` (use `{input}` for the user's topic) and `PROMPT_DESCRIPTIONS`.
