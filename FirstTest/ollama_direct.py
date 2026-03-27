"""
Direct Ollama API example (without OpenAI compatibility layer)
This uses Ollama's native API format
"""
import sys
import json
import requests
from dotenv import load_dotenv

load_dotenv()

def query_ollama_direct(prompt, model="llama2"):
    """Direct API call to Ollama"""
    url = "http://localhost:11434/api/generate"
    
    payload = {
        "model": model,
        "prompt": prompt,
        "stream": False  # Set to True for streaming responses
    }
    
    try:
        response = requests.post(url, json=payload)
        response.raise_for_status()
        
        result = response.json()
        return result.get("response", "No response received")
    
    except requests.exceptions.RequestException as e:
        return f"Error connecting to Ollama: {e}"

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python ollama_direct.py 'your question here'")
        sys.exit(1)
    
    query = sys.argv[1]
    response = query_ollama_direct(query)
    print(response)