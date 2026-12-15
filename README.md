# ResolveAI — IT Support Voice Agent

A local single-user demonstration of voice-enabled IT support. The browser captures speech and reads responses aloud; FastAPI retrieves relevant troubleshooting articles and optionally calls Gemini. SQLite stores conversation history and user-confirmed escalation tickets.

## Run locally
Python 3.10+ and Chrome or Edge recommended.

```bash
python -m venv .venv
# Linux: source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
# Linux: cp .env.example .env
# Windows: Copy-Item .env.example .env
python -m uvicorn app:app --host 127.0.0.1 --port 8000
```
Open http://localhost:8000 and allow microphone access. For generative responses, obtain a Gemini API key from https://aistudio.google.com/apikey and set GEMINI_API_KEY in .env, then restart. Never commit the key. Without a key, the app uses keyword-based retrieval and predefined responses; this is not an LLM. Browser speech recognition may use an online browser service.

## Demo walkthrough
1. Click Start listening and say “My Wi-Fi is not working.”
2. Review the transcript, spoken response and retrieved article.
3. Ask a follow-up; Gemini mode includes recent conversation history.
4. Click Create ticket from last issue and show the persisted ticket.
5. Refresh to demonstrate conversation persistence.

## Architecture
Browser speech recognition → FastAPI → keyword knowledge retrieval → optional Gemini generation → browser speech synthesis. SQLite persists messages and tickets. Tickets are local records, not delivered to an external help desk.

## Trade-offs
Turn-based voice, not full-duplex streaming. Keyword retrieval, not vector embeddings. No authentication or tenant isolation; run locally with synthetic data only. No real ticket delivery or autonomous device actions. A public deployment requires authentication, authorization, rate limits and data retention controls. Browser microphone and Gemini behavior must be verified on the target device. The original assignment document was unavailable when this prototype was prepared.
