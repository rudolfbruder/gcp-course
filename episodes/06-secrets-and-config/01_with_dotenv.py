"""Episode 06: the simplest way: python-dotenv and os.environ."""
import os

from dotenv import load_dotenv

load_dotenv()                                   # copies .env into os.environ
bucket = os.environ["COURSE_BUCKET"]            # [] fails loudly when the setting is missing
model = os.environ.get("COURSE_MODEL", "gemini-2.5-flash")   # .get() for settings with a default
print(bucket, model)
