import os
from langchain_groq import ChatGroq
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

# Get Groq API key securely from environment
api_key = os.getenv("GROQ_API_KEY")

# Initialize the LLM safely
llm = ChatGroq(
    model="llama-3.1-8b-instant",
    temperature=0.7,
    api_key=api_key
)
