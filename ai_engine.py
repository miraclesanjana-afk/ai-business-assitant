from google import genai
from google.genai import types
from config import GEMINI_API_KEY

client = genai.Client(api_key=GEMINI_API_KEY)

def ask_ai(messages):
    # Convert Streamlit/OpenAI format to Gemini format
    gemini_contents = []
    for msg in messages:
        # Gemini uses "model" instead of "assistant"
        role = "model" if msg["role"] == "assistant" else "user"
        gemini_contents.append(
            types.Content(
                role=role,
                parts=[types.Part.from_text(text=msg["content"])]
            )
        )

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=gemini_contents,
        config=types.GenerateContentConfig(
            system_instruction="You are GrowthPilot, an expert AI business growth partner."
        )
    )
    return response.text

