import google.generativeai as genai
import os

# 🔐 API KEY (better: env variable)
genai.configure(api_key="AIzaSyDt809RSoWnVCOKwmE8IRT2uumNdjwHueI")

model = genai.GenerativeModel("gemini-2.5-flash")

def process_text(user_text):
    prompt = f"""
You are a professional AI voice assistant for a call center.

User said:
"{user_text}"

Respond politely, clearly, and helpfully in 1-2 sentences.
If user has a problem, show empathy.
If question is unclear, ask a follow-up question.
"""

    response = model.generate_content(prompt)
    return response.text.strip()
