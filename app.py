from google import genai
from dotenv import load_dotenv
import os

# Load .env variables
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print("Error: GEMINI_API_KEY not found in .env")
    exit()

# Gemini Client
client = genai.Client(api_key=api_key)

def main():
    user_input = input("Describe your table or SQL requirement: ")

    prompt = f"""
You are an expert SQL Generator.

Rules:
1. Generate only SQL code.
2. Support CREATE, INSERT, UPDATE, DELETE, SELECT.
3. Use MySQL syntax.
4. Choose proper datatypes.
5. Add primary keys when appropriate.
6. No explanation.
7. No markdown symbols.

User Request:
{user_input}
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    print("\nGenerated SQL:\n")
    print(response.text)

if __name__ == "__main__":
    main()