import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv(override=True)


class Settings:
    """
    Central configuration for the application.
    """

    MODEL = "gpt-5.5"

    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")


settings = Settings()

client = OpenAI(
    api_key=settings.OPENAI_API_KEY
)