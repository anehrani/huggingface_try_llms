import os
from dotenv import load_dotenv
from huggingface_hub import InferenceClient

# Load environment variables from .env file
load_dotenv()

# Initialize the client with your token from .env file
api_key = os.getenv("HUGGINGFACE_API_KEY")
if not api_key:
    raise ValueError("Please set HUGGINGFACE_API_KEY in your .env file")

client = InferenceClient(api_key=api_key)

# Example: Chat with a Large Language Model
response = client.chat.completions.create(
    model="meta-llama/Llama-3.2-3B-Instruct", 
    messages=[{"role": "user", "content": "Explain quantum physics to a 5-year-old."}],
    max_tokens=500,
)

print(response.choices[0].message.content)