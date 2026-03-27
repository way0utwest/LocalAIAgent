import os
import requests
from dotenv import load_dotenv

def check_local_llm():
    """Check if local LLM server is accessible"""
    try:
        # Check Ollama
        response = requests.get("http://localhost:11434/api/tags", timeout=5)
        if response.status_code == 200:
            models = response.json().get('models', [])
            if models:
                print("✓ Ollama is running!")
                print("Available models:")
                for model in models:
                    print(f"  - {model['name']}")
                return True
            else:
                print("⚠️ Ollama is running but no models installed.")
                print("Install a model with: ollama pull llama2")
        else:
            print("❌ Ollama server not responding")
    except requests.exceptions.RequestException:
        print("❌ Ollama not running on localhost:11434")
        print("Start Ollama with: ollama serve")
    
    return False

def main():
    # Load environment variables from .env file (if needed for other local servers)
    load_dotenv()
    
    print("Local LLM Setup Check")
    print("=" * 25)
    
    if check_local_llm():
        print("\n✓ Ready to use local LLM!")
    else:
        print("\n⚠️ Local LLM setup needed:")
        print("1. Install Ollama: https://ollama.ai/")
        print("2. Run: ollama serve")
        print("3. Pull a model: ollama pull llama2")
    
    print("\nHello from codingagent!")


if __name__ == "__main__":
    main()
