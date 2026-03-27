# Local LLM Setup Guide

You now have several options to replace Anthropic with local LLMs. Here are your choices:

## Option 1: Ollama (Recommended - Easy Setup)

**Setup:**
1. Install Ollama: https://ollama.ai/
2. Run: `ollama serve`
3. Install a model: `ollama pull llama2` (or `mistral`, `codellama`, etc.)

**Usage:**
- Use `1_test.py` (updated with Ollama support)
- Use `ollama_direct.py` for native Ollama API calls

**Pros:** Easy to set up, good performance, many model options
**Cons:** Requires separate server process

## Option 2: Hugging Face Transformers (Fully Local)

**Setup:**
1. Update dependencies: Add `torch` and `transformers` to pyproject.toml
2. Run: `pip install torch transformers`

**Usage:**
- Use `local_transformers.py`

**Pros:** No server needed, completely local, great for learning
**Cons:** Slower, uses more RAM, limited model selection for small models

## Option 3: Other OpenAI-Compatible Servers

**Examples:**
- **text-generation-webui**: Full-featured web interface
- **LM Studio**: User-friendly desktop app
- **LocalAI**: Docker-based solution

**Setup:** Install your preferred server, then modify the `base_url` in `1_test.py`

## Quick Start

1. **For Ollama (easiest):**
   ```bash
   # Install and start Ollama first
   ollama serve
   ollama pull llama2
   
   # Then test
   python FirstTest/1_test.py "Hello, how are you?"
   ```

2. **For Transformers (no server needed):**
   ```bash
   pip install torch transformers
   python FirstTest/local_transformers.py "Hello, how are you?"
   ```

## Model Recommendations

**Light models (good for testing):**
- Ollama: `llama2`, `mistral`
- Transformers: `microsoft/DialoGPT-medium`, `gpt2`

**Better quality (needs more RAM):**
- Ollama: `llama2:13b`, `codellama`, `mistral:7b-instruct`
- Transformers: `microsoft/DialoGPT-large`

**Code-specific:**
- Ollama: `codellama`, `deepseek-coder`
- Transformers: `microsoft/CodeGPT-small-py`

## Testing Your Setup

Run `python main.py` to check if your local LLM is properly configured.