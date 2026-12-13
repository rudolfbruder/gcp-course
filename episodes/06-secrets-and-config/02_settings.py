"""Episode 06: settings from environment variables, checked when the program starts.

Reads the environment and the .env file. A missing COURSE_BUCKET stops the program at once,
with a clear message, instead of failing later somewhere deep in the code.
"""
from dotenv import find_dotenv
from pydantic_settings import BaseSettings, SettingsConfigDict

ROOT_ENV = find_dotenv(usecwd=True)   # the nearest .env, from this folder upwards (works in Jupyter too)


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=ROOT_ENV, env_prefix="COURSE_", extra="ignore")

    bucket: str
    bq_dataset: str               # the dataset you were given; it must exist
    model: str = "gemini-2.5-flash"


if __name__ == "__main__":
    settings = Settings()
    print(settings)
