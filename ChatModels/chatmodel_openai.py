from langchain_ollama import ChatOllama

# Initialize the model with the exact name you have in Ollama
# (Ensure you have run `ollama pull deepseek-r1` in your terminal first)
chat_model = ChatOllama(model="deepseek-r1:7b")

# Invoke the model
result = chat_model.invoke("Hello, how are you?")

# Print the content of the response
print(result.content)