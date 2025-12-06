import os
from dotenv import load_dotenv

# Charge les variables du fichier .env
load_dotenv()

class Settings:
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
    print("GEMINI_API_KEY:", GEMINI_API_KEY)
    HF_TOKEN = os.getenv("HF_TOKEN")
    REPO_ID = os.getenv("REPO_ID")
    print("REPO_ID:", REPO_ID)

settings = Settings()