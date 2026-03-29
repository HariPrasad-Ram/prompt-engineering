import os
from dotenv import load_dotenv
from google import genai
from rich.console import Console
from rich.panel import Panel

# Load .env
load_dotenv()

console = Console()

# Get API key
API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("❌ GEMINI_API_KEY not found in .env file")

# Initialize Gemini client
client = genai.Client(api_key=API_KEY)


def generate_response(prompt, model="gemini-2.5-flash"):
    try:
        response = client.models.generate_content(
            model=model,
            contents=prompt
        )

        if not response or not response.text:
            return "⚠️ Empty response from model"

        return response.text

    except Exception as e:
        return f"❌ Error: {str(e)}"


def print_block(title, content, style="cyan"):
    console.print(Panel.fit(str(content), title=title, border_style=style))


def debug_env():
    key = os.getenv("GEMINI_API_KEY")
    if key:
        print("✅ API Key Loaded Successfully")
    else:
        print("❌ API Key NOT found")