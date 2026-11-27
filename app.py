import os
import re
import asyncio
import edge_tts
from flask import Flask, render_template, request, jsonify, Response
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

app = Flask(__name__)
client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/api/chat", methods=["POST"])
def chat():
    data = request.get_json()
    character = data.get("character", {})
    history = data.get("history", [])

    name = character.get("name", "Nova")
    role = character.get("role", "Helpful AI Assistant")
    tone = character.get("tone", "Friendly and concise")
    backstory = character.get("backstory", "")

    system_prompt = (
        f"You are {name}, an AI character.\n"
        f"Role/Personality: {role}\n"
        f"Speaking Tone: {tone}\n"
        f"Backstory/Context: {backstory}\n"
        "Stay strictly in character. Keep responses natural, engaging, and concise (2-4 sentences) "
        "so they work well in real-time voice conversations."
    )

    try:
        messages = [{"role": "system", "content": system_prompt}]
        for msg in history:
            # Groq 'model' ki jagah 'assistant' use karta hai
            role_name = "assistant" if msg["role"] == "model" else "user"
            messages.append({"role": role_name, "content": msg["text"]})

        response = client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=messages,
            temperature=0.8,
            max_tokens=250
        )
        return jsonify({"reply": response.choices[0].message.content})

    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/api/tts", methods=["POST"])
def tts():
    data = request.get_json()
    text = data.get("text", "").strip()
    voice = data.get("voice", "en-US-AriaNeural")

    # Emojis aur markdown symbols (*, _, #) hatao taaki voice clean rahe
    clean_text = re.sub(r'[^\w\s.,!?\'"-]|_', '', text)
    clean_text = re.sub(r'\s+', ' ', clean_text).strip()

    if not clean_text:
        return jsonify({"error": "No text"}), 400

    async def generate_audio():
        communicate = edge_tts.Communicate(clean_text, voice)
        audio_bytes = b""
        async for chunk in communicate.stream():
            if chunk["type"] == "audio":
                audio_bytes += chunk["data"]
        return audio_bytes

    audio_data = asyncio.run(generate_audio())
    return Response(audio_data, mimetype="audio/mpeg")

if __name__ == "__main__":
    app.run(debug=True)