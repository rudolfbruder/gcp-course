"""Episode 09: call Gemini directly, without ADK. No API key: Vertex AI uses your identity."""
import os

from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client(vertexai=True,
                      project=os.environ["GOOGLE_CLOUD_PROJECT"],
                      location=os.environ.get("GOOGLE_CLOUD_LOCATION", "europe-west4"))

response = client.models.generate_content(
    model=os.environ.get("COURSE_MODEL", "gemini-2.5-flash"),
    contents="Explain in two sentences what a cloud bucket is.",
)
print(response.text)
