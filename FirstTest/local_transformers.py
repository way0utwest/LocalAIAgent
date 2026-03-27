"""
Hugging Face Transformers example for completely local LLM execution
This loads and runs the model directly in Python (no server needed)
Note: This requires more RAM and will be slower on first run
"""
import sys
import torch
from transformers import AutoTokenizer, AutoModelForCausalLM, pipeline
from dotenv import load_dotenv

load_dotenv()

class LocalLLM:
    def __init__(self, model_name="microsoft/DialoGPT-medium"):
        """
        Initialize local LLM. Some good options:
        - microsoft/DialoGPT-medium (lightweight, good for chat)
        - microsoft/DialoGPT-large (better quality, more RAM)
        - gpt2 (very lightweight, basic)
        - distilgpt2 (lightweight version of GPT-2)
        
        For more advanced models (requires more RAM):
        - microsoft/CodeGPT-small-py (for code)
        - EleutherAI/gpt-neo-125M (small GPT-Neo)
        """
        print(f"Loading model: {model_name}")
        
        self.tokenizer = AutoTokenizer.from_pretrained(model_name)
        self.model = AutoModelForCausalLM.from_pretrained(model_name, 
                                                         torch_dtype=torch.float16 if torch.cuda.is_available() else torch.float32)
        
        # Add padding token if it doesn't exist
        if self.tokenizer.pad_token is None:
            self.tokenizer.pad_token = self.tokenizer.eos_token
        
        print("Model loaded successfully!")
    
    def generate_response(self, prompt, max_length=150):
        """Generate response from the local model"""
        try:
            # Create text generation pipeline
            generator = pipeline(
                "text-generation", 
                model=self.model, 
                tokenizer=self.tokenizer,
                device=0 if torch.cuda.is_available() else -1
            )
            
            # Generate response
            result = generator(
                prompt, 
                max_length=max_length,
                num_return_sequences=1,
                temperature=0.7,
                do_sample=True,
                pad_token_id=self.tokenizer.eos_token_id
            )
            
            return result[0]['generated_text'][len(prompt):].strip()
        
        except Exception as e:
            return f"Error generating response: {e}"

def main():
    if len(sys.argv) < 2:
        print("Usage: python local_transformers.py 'your question here'")
        sys.exit(1)
    
    query = sys.argv[1]
    
    # Initialize the local LLM (this may take a while on first run)
    llm = LocalLLM()
    
    # Generate response
    response = llm.generate_response(query)
    print(response)

if __name__ == "__main__":
    main()