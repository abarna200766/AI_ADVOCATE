import google.generativeai as genai
from legal_prompt import build_prompt
from logger import log_query
from fallback_db import fallback_data

# 🔑 Your API Key
genai.configure(api_key="AIzaSyBu7exqosVR0f9Q2yZFhK3fF6D5MRrjY6s")

try:
    model = genai.GenerativeModel("gemini-1.0-pro")
    ai_available = True
except Exception:
    ai_available = False

print("=" * 60)
print(" AI ADVOCATE – LEGAL ASSISTANCE CHATBOT ")
print(" (AI + Dynamic Fallback Mode)")
print(" Type 'exit' to quit ")
print("=" * 60)

def fallback_answer(user_query):
    user_query_lower = user_query.lower()
    for key, value in fallback_data.items():
        if key.lower() in user_query_lower:
            return value
    # Generic fallback if no keywords match
    return (
        "⚠️ AI Advocate (Fallback Mode)\n"
        "This system provides legal awareness only.\n"
        "Please consult a qualified lawyer for professional advice."
    )

while True:
    user_query = input("\nUser: ")

    if user_query.lower() == "exit":
        print("\nAI Advocate: Thank you for using AI Advocate.")
        print("This system provides legal awareness only.")
        break

    prompt = build_prompt(user_query)

    try:
        if ai_available:
            response = model.generate_content(prompt)
            answer = response.text
        else:
            raise Exception("AI not available")

    except Exception:
        # Dynamic fallback response
        answer = fallback_answer(user_query)

    print("\nAI Advocate:\n", answer)
    log_query(user_query, answer)
