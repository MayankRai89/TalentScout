# utils/gemini_client.py
import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("models/gemini-1.5-flash-latest")

def generate_response(conversation):
    messages = [
        {"role": role, "parts": msg}
        for role, msg in conversation
    ]

    chat = model.start_chat(history=messages[:-1])
    response = chat.send_message(messages[-1]["parts"])

    return response.text
