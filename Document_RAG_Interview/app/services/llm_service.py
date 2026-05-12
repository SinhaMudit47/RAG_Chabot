from openai import OpenAI
from app.config import OPENAI_API_KEY

client = OpenAI(api_key=OPENAI_API_KEY)

SYSTEM_PROMPT = """
You are a helpful AI assistant.

Rules:
- Answer conversationally.
- Use document context when available.
- If answer is not found in the document, clearly say:
  'I could not find this information in the uploaded document.'
"""

def generate_response(query, history, context="", tool_result=""):

    messages = [
        {
            "role": "system",
            "content": SYSTEM_PROMPT
        }
    ]

    messages.extend(history)

    final_prompt = f"""
User Question:
{query}

Document Context:
{context}

Tool Result:
{tool_result}
"""

    messages.append({
        "role": "user",
        "content": final_prompt
    })

    stream = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=messages,
        stream=True
    )

    return stream