"""Episode 06: settings from environment variables, checked when the program starts.

Reads the environment and the .env file. A missing COURSE_BUCKET stops the program at once,
with a clear message, instead of failing later somewhere deep in the code.
"""
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_prefix="COURSE_", extra="ignore")

    bucket: str
    bq_dataset: str = "course"
    model: str = "gemini-2.5-flash"


if __name__ == "__main__":
    settings = Settings()
    print(settings)
