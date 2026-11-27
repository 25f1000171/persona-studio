# PersonaStudio — AI Character Authoring & Voice Chat Tool

A lightweight web application built with **Python (Flask)** and the **Gemini API** that allows users to design, configure, and test custom AI characters in real time with voice interaction.

## Key Features
- **Character Authoring Panel:** Customize character name, role/personality, speaking tone, and backstory on the fly, or load built-in presets.
- **Real-Time Multi-Turn Chat:** Maintains conversation context while keeping the AI strictly in character.
- **Voice Interaction (STT & TTS):** Built-in browser Speech-to-Text (microphone input) and Text-to-Speech (auto-spoken replies) for hands-free testing.
- **Resilient API Handling:** Includes automatic retry logic for transient API demand spikes.

## Tech Stack
- **Backend:** Python, Flask, Google GenAI SDK (`gemini-3.8-flash`), Gunicorn
- **Frontend:** HTML5, CSS3, Vanilla JavaScript, Web Speech API

## Run Locally
```bash
git clone <your-repo-url>
cd persona-studio
python -m venv .venv
source .venv/Scripts/activate  # Windows Git Bash
pip install -r requirements.txt