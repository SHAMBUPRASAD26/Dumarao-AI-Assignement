import os
import json
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

def parse_query_llm(question):
    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

    prompt = f"""
You are a parser. Convert this question into JSON:

Keys:
- intent (homework_status, performance, upcoming_quizzes, list_students)
- filters: grade, class_section, region, start_date, end_date

Question: {question}

Return ONLY JSON.
"""

    res = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": prompt}]
    )

    text = res.choices[0].message.content.strip()
    return json.loads(text)
