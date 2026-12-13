"""Episode 09: ask Gemini for JSON that matches a pydantic model, and get the object back."""
import os

from dotenv import load_dotenv
from google import genai
from google.genai import types
from pydantic import BaseModel

load_dotenv()


class Invoice(BaseModel):
    supplier: str
    total: float
    currency: str


client = genai.Client(vertexai=True,
                      project=os.environ["GOOGLE_CLOUD_PROJECT"],
                      location=os.environ.get("GOOGLE_CLOUD_LOCATION", "europe-west4"))

text = "Invoice from Fake Supplies Ltd. Total to pay: 1,250.50 EUR."
response = client.models.generate_content(
    model=os.environ.get("COURSE_MODEL", "gemini-2.5-flash"),
    contents=f"Read this invoice and fill in the fields: {text}",
    config=types.GenerateContentConfig(response_mime_type="application/json",
                                       response_schema=Invoice),
)
invoice: Invoice = response.parsed
print(invoice)
print("Total:", invoice.total, invoice.currency)
