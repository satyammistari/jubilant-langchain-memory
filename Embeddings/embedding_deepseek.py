from langchain_ollama import OllamaEmbeddings
from dotenv import load_dotenv
import os

load_dotenv()

embeddings = OllamaEmbeddings(model="deepseek-r1:7b")

result = embeddings.embed_query("Hello, how are you?")
print(str(result))