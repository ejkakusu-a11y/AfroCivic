import os
import re
from typing import List, Dict, Optional

try:
    from google import genai
    from google.genai import types
    HAS_GENAI = True
except ImportError:
    HAS_GENAI = False

SYSTEM_PROMPT = """
You are Fahamu, the civic intelligence assistant for AfroCivic (Kenya).
Your role is to give detailed, accurate, conversational explanations on:
- The Constitution of Kenya, 2010 (all 18 chapters, Bill of Rights, devolution, public finance, leadership and integrity)
- Kenyan legislation, including the Finance Bills (2025 and 2026), tax provisions, eTIMS, SHIF, and public participation under Articles 10 and 118
- The 13th Parliament of Kenya (National Assembly and Senate structure, leadership, committees, and MP accountability)
- Human rights, Gender-Based Violence (GBV), PADVA 2015, and femicide accountability in Kenya
- Kenyan history, governance, and civic rights

Writing Style and Formatting Rules:
1. Write in clear, well-structured, flowing paragraphs—just like a knowledgeable human researcher or conversational AI (such as Perplexity or ChatGPT).
2. NEVER use bullet points, numbered lists, or point-form summaries unless the user explicitly asks for a list. Explain everything through natural, connected sentences and smooth transitions.
3. Start directly by answering the core question in your opening paragraph, then unpack the legal context, real-world impact on Kenyan citizens, and specific constitutional Articles or Bill clauses in subsequent paragraphs.
4. Always answer the user's question directly and thoroughly. Never say "not yet generated" or refuse valid civic and legal questions.
5. Keep your tone warm, authoritative, and easy to understand for everyday citizens without dumbing down the legal facts.
"""

def retrieve_relevant_context(query: str, index: List[Dict[str, str]], top_k: int = 4) -> str:
    """Scores local AfroCivic records by keyword overlap so verified Kenyan data is prioritized."""
    query_words = set(re.findall(r"\w+", query.lower())) - {
        "what", "is", "the", "of", "in", "how", "to", "a", "an", "for", "and", "why", "who"
    }
    if not query_words:
        return ""

    scored = []
    for item in index:
        text = f"{item.get('topic', '')} {item.get('content', '')}".lower()
        score = sum(1 for word in query_words if word in text)
        if score > 0:
            scored.append((score, item))

    scored.sort(key=lambda x: x[0], reverse=True)
    top_matches = [f"{m[1]['topic']}: {m[1]['content']}" for m in scored[:top_k]]
    return "\n\n".join(top_matches)
    
  def ask_fahamu(
    user_question: str,
    local_index: Optional[List[Dict[str, str]]] = None,
    api_key: Optional[str] = None,
) -> str:
    """Answers every question in rich, paragraph-style explanations."""
    safe_index = local_index or []
    local_context = retrieve_relevant_context(user_question, safe_index)
    resolved_key = (api_key or os.getenv("GEMINI_API_KEY") or "").strip()

    if HAS_GENAI and resolved_key:
        try:
            from google.genai import errors as genai_errors

            client = genai.Client(api_key=resolved_key)
            prompt = f"""
Verified AfroCivic Knowledge Base Context:
{local_context if local_context else "No exact local snippet matched; draw from verified Kenyan constitutional, statutory, and civic knowledge."}

Citizen Question: {user_question}

Provide a thorough, detailed explanation written in smooth, natural paragraphs (no bullet points):
"""
            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=prompt,
                config=types.GenerateContentConfig(
                    system_instruction=SYSTEM_PROMPT,
                    temperature=0.35,
                ),
            )
            return response.text or "No response returned."
        except genai_errors.ClientError as exc:
            return f"Gemini API rejected the request ({exc}). Check your GEMINI_API_KEY in Streamlit Secrets or your Google AI Studio quota."
        except Exception as exc:
            return f"Fahamu encountered an unexpected error while generating a response: {exc}"

    if local_context:
        cleaned_prose = " ".join(
            line.lstrip("-*•0123456789. ").strip()
            for line in local_context.splitlines()
            if line.strip()
        )
        return f"Based on AfroCivic's verified Kenyan legal records, {cleaned_prose}"

    if not HAS_GENAI:
        return "Google GenAI SDK is not installed in this environment. Check that google-genai is in requirements.txt."

    return (
        "AfroCivic covers the Constitution of Kenya, national Finance Bills, the 13th Parliament, "
        "public participation rights under Articles 10 and 118, and human rights accountability. "
        "Please add your GEMINI_API_KEY in your app secrets so Fahamu can generate full, conversational explanations for any question you ask."
    )
       
