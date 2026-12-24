import os
from dotenv import load_dotenv
from google import genai
def get_client():
    load_dotenv()
    GEMINI_API_KEY= os.getenv("GEMINI_API_KEY")
    if not GEMINI_API_KEY:
        return None
    client = genai.Client(api_key=GEMINI_API_KEY)
    return client
    
