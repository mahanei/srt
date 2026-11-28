import os
from dotenv import load_dotenv

load_dotenv()

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
MODEL = os.getenv("MODEL", "google/gemini-2.0-flash-001")
BASE_URL = "https://openrouter.ai/api/v1"
SRT_FILE = "dastres-09_03_1405-12_11.srt"
OUTPUT_MD = "notes.md"
OUTPUT_HTML = "notes.html"
OUTPUT_PDF = "notes.pdf"
