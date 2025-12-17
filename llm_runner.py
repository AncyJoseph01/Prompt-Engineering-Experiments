import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def extract_json(text):
    start = text.find("{")
    end = text.rfind("}") + 1
    return text[start:end]

def run_prompt(prompt, text):
    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {"role": "system", "content": prompt},
            {"role": "user", "content": text}
        ],
        temperature=0
    )

    raw_output = response.choices[0].message.content
    return extract_json(raw_output)

