import google.generativeai as genai

genai.configure(api_key="") #add google gemini api key here

model = genai.GenerativeModel("models/gemini-2.5-flash")

def analyze_text(text):
    prompt = f"""
You are a cybersecurity analyst.
Analyze the following message for phishing or social engineering.

Rules:
- Do NOT rewrite the text
- Do NOT give legal advice
- Just explain if it looks suspicious and why
- Be concise
- DO NOT ask asy follow up questions

Message:
{text}
"""

    response = model.generate_content(prompt)
    return response.text
