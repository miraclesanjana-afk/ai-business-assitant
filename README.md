# GrowthPilot — AI Business Workspace

GrowthPilot is a Streamlit-based AI business assistant that helps you plan, create, and grow your business. It combines a multi-conversation AI chat workspace with ready-made business tools and a content studio, powered by Google Gemini.

## Features

- **Dashboard** — business command centre with usage metrics, quick prompt bar, tool shortcuts, and recent activity.
- **AI Chat** — multi-conversation workspace with conversation history, suggested prompts, and prompt tips.
- **AI Tools** — one-click prompts for marketing strategy, social media content, sales copywriting, business ideas, analysis, market research, blogging, and growth planning.
- **Content Studio** — generate captions, reel scripts, LinkedIn posts, YouTube descriptions, blog articles, emails, and ad copy with configurable topic, audience, and tone.
- **Projects** — browse and reopen all conversations.
- **Analytics** — session overview of conversations, messages, and AI responses.
- **Settings** — workspace preferences placeholder.

Conversations are stored in Streamlit session state for the duration of the browser session.

## Tech Stack

- Python
- [Streamlit](https://streamlit.io/)
- [Google Gen AI SDK](https://pypi.org/project/google-genai/) (`google-genai`, Gemini API)
- python-dotenv

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/miraclesanjana-afk/ai-business-assitant.git
cd ai-business-assitant
```

### 2. Create a virtual environment and install dependencies

```bash
python -m venv .venv
.venv\Scripts\activate        # Windows
# source .venv/bin/activate   # macOS / Linux

pip install -r Requirements.txt
```

### 3. Configure your API key

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key_here
```

You can get a key from [Google AI Studio](https://aistudio.google.com/app/apikey). `.env` is gitignored — never commit your key.

### 4. Run the app

```bash
streamlit run app.py
```

Then open the URL printed in the terminal (usually http://localhost:8501).

## Project Structure

```
ai-business-assistant/
├── app.py             # Streamlit UI, pages, routing and styling
├── ai_engine.py       # Gemini client wrapper (ask_ai)
├── config.py          # Loads GEMINI_API_KEY from .env
├── Requirements.txt   # Python dependencies
├── .gitignore         # Excludes .env, .venv, __pycache__
└── README.md
```

## How It Works

1. `config.py` loads `GEMINI_API_KEY` from the `.env` file using `python-dotenv`.
2. `ai_engine.py` creates a Gemini client and exposes `ask_ai(messages)`, which converts chat history into Gemini's format and calls the configured Gemini model with the GrowthPilot system instruction.
3. `app.py` renders the workspace, manages conversations in `st.session_state`, and routes between pages.

## Notes

- AI-generated content should be reviewed before use.
- Conversations, analytics, and settings are session-only and reset on page refresh; persistent storage is planned.
