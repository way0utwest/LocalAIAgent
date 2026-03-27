import sys
import os
from openai import OpenAI
from dotenv import load_dotenv
from pathlib import Path

load_dotenv()

# Option 1: Ollama (default local setup)
# Make sure Ollama is running: ollama serve
# Install a model: ollama pull mistral (or llama3.2, qwen2.5, etc.)
client = OpenAI(
    base_url="http://localhost:11434/v1",  # Ollama's OpenAI-compatible API  
    api_key="ollama"  # Required but unused for Ollama
)

def read_file_content(file_path: str) -> str:
    try:
        content = Path(file_path).read_text(encoding='utf-8')
        return content
    except Exception as e:
        return f"Error reading file: {e}"

def main():
    if len(sys.argv) < 2:
        print("Usage: python 2_read.py \"your query\"")
        return
        
    query = sys.argv[1]
    
    # Check if the query mentions reading a file
    if "read" in query.lower() and (".md" in query or ".txt" in query or ".py" in query):
        # Extract likely filename from the query
        words = query.split()
        filename = None
        for word in words:
            if "." in word and (word.endswith('.md') or word.endswith('.txt') or word.endswith('.py')):
                filename = word
                break
        
        if filename:
            print(f"[Reading file: {filename}]")
            file_content = read_file_content(filename)
            
            if file_content.startswith("Error"):
                print(file_content)
                return
            
            # Limit content size for better performance (roughly 1000 characters)
            if len(file_content) > 1000:
                file_content = file_content[:1000] + "\n\n[Content truncated for performance...]"
                print(f"[File is large, using first 1000 characters]")
                
            # Include file content in the prompt
            enhanced_query = f"{query}\n\nHere is the content of {filename}:\n\n{file_content}"
        else:
            enhanced_query = query
    else:
        enhanced_query = query
    
    try:
        response = client.chat.completions.create(
            model="gemma3:latest",  # Try gemma3 model instead
            max_tokens=1024,
            messages=[{"role": "user", "content": enhanced_query}],
            timeout=30,  # Add timeout to prevent hanging
        )
        
        print(response.choices[0].message.content)
        
    except Exception as e:
        print(f"Error: {e}")
        print("\nMake sure:")
        print("1. Ollama is installed and running (ollama serve)")
        print("2. You have the mistral model installed (ollama pull mistral)")
        print("3. The Ollama API is available at http://localhost:11434")

if __name__ == "__main__":
    main()