import requests

def ask_llm(context, question):
    prompt = f"""
You are an enterprise pharma analytics assistant.

STRICT RULES:
- Do NOT write paragraphs.
- Respond ONLY in numbered bullet points.
- Each bullet must represent ONE distinct reason.
- Do NOT merge multiple reasons into one point.
- Base answers ONLY on the context.
- If multiple products are mentioned, include ONLY the asked product.

FORMAT:
1. ...
2. ...
3. ...

CONTEXT:
{context}

QUESTION:
{question}
"""


    res = requests.post(
        "http://localhost:11434/api/generate",
        json={
            # "model": "llama3.1:8b",
            "model": "qwen2.5:3b",
            "prompt": prompt,
            "stream": False
        }
    )

    return res.json()["response"]


# from together import Together
# import os

# client = Together(
#     api_key=os.getenv("TOGETHER_API_KEY")
# )

# def ask_llm(context, question):
#     prompt = f"""
# You are an enterprise chat analytics assistant.

# Use ONLY the context below.

# CONTEXT:
# {context}

# QUESTION:
# {question}

# Give structured, factual insights.
# """

#     response = client.chat.completions.create(
#         model="meta-llama/Meta-Llama-3.1-8B-Instruct-Turbo",
#         messages=[
#             {"role": "user", "content": prompt}
#         ],
#         temperature=0.2,
#         max_tokens=600
#     )

#     return response.choices[0].message.content


