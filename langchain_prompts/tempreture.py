from langchain_ollama import ChatOllama
from dotenv import load_dotenv
import os
load_dotenv()

llm = ChatOllama(model="deepseek-r1:7b", temperature=0.7, max_completions_tokens=10)
result = llm.invoke("Hello, how are you?")
print(result.content)
