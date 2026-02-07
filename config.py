import os
from dotenv import load_dotenv

load_dotenv()

HF_API_KEY = os.getenv("HF_API_KEY", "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")
GROQ_API_KEY = os.getenv("GROQ_API_KEY", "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")
