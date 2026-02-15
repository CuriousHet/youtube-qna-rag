from langchain_google_genai import GoogleGenerativeAIEmbeddings
from config import EMBEDDING_MODEL
from dotenv import load_dotenv
import os
from pathlib import Path

env_path = Path(__file__).resolve().parent.parent.parent / ".env"
load_dotenv(dotenv_path=env_path)

def get_embedding_model():
    return GoogleGenerativeAIEmbeddings(model=EMBEDDING_MODEL)