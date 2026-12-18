from openai import OpenAI
import os
from dotenv import load_dotenv
from pathlib import Path

# Get project root directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Load .env from project root
load_dotenv(BASE_DIR / ".env")

api_key = os.getenv("OPENAI_API_KEY")

print("API Key Loaded:", bool(api_key))

client = OpenAI(api_key=api_key)

def generate_response(prompt: str):
   response = client.responses.create(
      model="gpt-4o-mini",
      input=prompt,
   )

   return response.output_text