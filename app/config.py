import os
from dotenv import load_dotenv

# load .env file
load_dotenv()


# =========================
# GROQ API CONFIG
# =========================

GROQ_API_KEY = os.getenv("GROQ_API_KEY")


# =========================
# DATABASE CONFIG
# =========================

DB_HOST = os.getenv("DB_HOST")

DB_USER = os.getenv("DB_USER")

DB_PASSWORD = os.getenv("DB_PASSWORD")

DB_NAME = os.getenv("DB_NAME")

DB_PORT = os.getenv("DB_PORT")


# =========================
# VALIDATION
# =========================

if GROQ_API_KEY is None:
    raise ValueError("GROQ_API_KEY not found in .env file")