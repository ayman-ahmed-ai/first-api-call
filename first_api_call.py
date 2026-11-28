import os
from dotenv import load_dotenv
from openai import OpenAI

KEY_NAME = "GEMINI_API_KEY"
BASE_URL = "https://generativelanguage.googleapis.com/v1beta/openai/"
MODEL = "gemini-3.5-flash-lite"
INPUT_PRICE = 0.30
OUTPUT_PRICE = 2.50

load_dotenv()
api_key = os.getenv(KEY_NAME)

if not api_key:
    raise SystemExit(f"{KEY_NAME} is missing. Add it to your .env file.")

client = OpenAI(api_key=api_key, base_url=BASE_URL)

response = client.chat.completions.create(
    model=MODEL,
    messages=[
        {"role": "system", "content": "You are a patient tutor for an introduction to computer science class. Answer in plain English and keep it under 120 words."},
        {"role": "user", "content": "What is the difference between binary and decimal numbers, and why do computers use binary?"},
    ],
)

print(response.choices[0].message.content)

usage = response.usage

if usage is None:
    print("\nThis model did not return token counts. Try another model.")
else:
    input_tokens = usage.prompt_tokens
    output_tokens = usage.completion_tokens
    total_tokens = usage.total_tokens
    cost = (input_tokens * INPUT_PRICE + output_tokens * OUTPUT_PRICE) / 1_000_000

    print(f"\nModel:         {MODEL}")
    print(f"Input tokens:  {input_tokens}")
    print(f"Output tokens: {output_tokens}")
    print(f"Total tokens:  {total_tokens}")
    print(f"Estimated cost: ${cost:.6f}")