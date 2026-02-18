#IMPORTS
import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_openai import ChatOpenAI

load_dotenv()

def get_model(provider="groq"):
    if provider == "groq":
        return ChatGroq(
            model_name="llama-3.3-70b-versatile",
            temperature=0.7,
            api_key=os.getenv("GROQ_API_KEY")
            )
    elif provider == "local":
        return ChatOpenAI(
            model="meta-llama-3.1-8b-instruct",
            temperature= 0.7,
            api_key=("LOCAL_API_KEY"),
            base_url="http://127.0.0.1:1234/v1"
        )
    