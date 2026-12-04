import os
import streamlit as st

def ask_legal_assistant(question, language="English"):
    api_key = st.secrets.get("GEMINI_API_KEY", os.getenv("GEMINI_API_KEY", ""))
    if not api_key:
        return ("AI assistant is not configured yet. Add GEMINI_API_KEY to "
                "`.streamlit/secrets.toml` or your environment variables, then restart the app.")
    try:
        from google import genai
        client = genai.Client(api_key=api_key)
        prompt = f"""You are a legal-awareness information assistant for India.
Answer in {language}. Give general, careful, plain-language information.
Do not claim to be a lawyer, do not guarantee outcomes, and do not invent statutes,
case citations, deadlines, fees, or legal procedures. If the question needs current
or case-specific advice, say so and recommend consulting a qualified Indian lawyer
or an appropriate Legal Services Authority. Ask the user not to share sensitive
personal data. Question: {question}"""
        response = client.models.generate_content(model="gemini-2.5-flash", contents=prompt)
        return response.text or "I could not prepare a response. Please try again."
    except Exception as exc:
        return f"AI service error: {exc}. You can still use the lawyer directory."
