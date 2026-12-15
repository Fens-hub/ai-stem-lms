
from dotenv import load_dotenv
from google import genai

# Load our private API key.
load_dotenv()

# Connect to Gemini.
client = genai.Client()

# Send our first prompt.
response = client.interactions.create(
    model="gemini-3.8-flash",
    input="Explain what an electrical circuit is in simple language for a 12-year-old learner."
)

# Display Gemini's response.
print("\nGemini says:\n")
print(response.output_text)
