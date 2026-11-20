
import os
from pathlib import Path

from dotenv import load_dotenv
from google import genai

# Load API key
load_dotenv(Path(__file__).resolve().parent / ".env")

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY not found in .env")

client = genai.Client(api_key=api_key)

print("\nAVAILABLE GEMINI MODELS")
print("=" * 50)

for model in client.models.list():
    actions = model.supported_actions or []

    if "generateContent" in actions:
        print(model.name)
