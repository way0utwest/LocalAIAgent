import sys
import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

# Option 1: Ollama (default local setup)
# Make sure Ollama is running: ollama serve
# Install a model: ollama pull llama2 (or mistral, codellama, etc.)
client = OpenAI(
    base_url="http://localhost:11434/v1",  # Ollama's OpenAI-compatible API
    api_key="ollama"  # Required but unused for Ollama
)

# Option 2: Other OpenAI-compatible local servers
# Uncomment and modify as needed:
# client = OpenAI(
#     base_url="http://localhost:5000/v1",  # text-generation-webui
#     api_key="not-needed"
# )

# Check if query argument is provided
if len(sys.argv) < 2:
    print("Usage: python 1_test.py 'your question here'")
    print("Example: python 1_test.py 'What is the capital of France?'")
    sys.exit(1)

query = sys.argv[1]

try:
    response = client.chat.completions.create(
        model="gemma3",  # Change to your installed model name
        max_tokens=1024,
        messages=[{"role": "user", "content": query}],
    )
    
    print(response.choices[0].message.content)
except Exception as e:
    print(f"Error: {e}")
    print("Make sure your local LLM server is running!")