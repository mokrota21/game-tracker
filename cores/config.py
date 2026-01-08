from pydantic_settings import BaseSettings
from dotenv import load_dotenv
import os

file_path = os.path.join(os.path.dirname(__file__), ".env")
load_dotenv(file_path)

class Settings(BaseSettings):
    steam_api_key: str | None = None

settings = Settings()