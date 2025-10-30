# Groq Chatbot

FastAPI backend + elegant static frontend chatbot powered by the Groq LLM. The backend exposes a simple `/api/chat` endpoint that forwards conversation history to Groq and serves a stylish HTML/CSS chat interface. The system automatically searches the internet for queries requiring current information (e.g., news, weather, prices).

## Prerequisites

- Python 3.9.5
- A Groq API key ([https://console.groq.com](https://console.groq.com))

## Quick Start

1. Copy and configure the environment file:

   ```powershell
   Copy-Item backend/.env.example backend/.env
   # Edit backend/.env and add your GROQ_API_KEY
   ```

2. Run the startup script:

   ```powershell
   .\start.bat
   ```

   This will start the backend server and open the chatbot in your browser.

## Manual Setup

1. Copy the example env file:

   ```powershell
   Copy-Item backend/.env.example backend/.env
   ```

2. Edit `backend/.env` and paste your `GROQ_API_KEY`.
3. Install dependencies and run the server:

   ```powershell
   cd backend
   pip install -r requirements.txt
   python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
   ```

## Frontend

The backend serves the static HTML/CSS chat experience directly. Open `http://localhost:8000` in your browser to use the chatbot.

## Running Tests

Backend tests use `pytest`:

```powershell
cd backend
pytest
```

## Docker Compose

Build and launch the service:

```powershell
Copy-Item backend/.env.example backend/.env
# Update backend/.env with your Groq key first

docker compose up --build
```

The chatbot UI and API are available at `http://localhost:8000`.

## Project Structure

```
backend/
  app/
    config.py
    groq_client.py
    main.py
    routers/
    schemas.py
  tests/
frontend/
   index.html
```

## Next Steps

- Customize the chat styling in `frontend/index.html`.
- Extend `backend/app/routers/chat.py` with conversation persistence or user auth.
- The chatbot automatically searches the internet for current details when detecting relevant keywords in user queries.
