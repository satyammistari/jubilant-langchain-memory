from langchain_ollama import ChatOllama
from dotenv import load_dotenv
import os
import streamlit as st
from langchain.prompts import PromptTemplate

load_dotenv()
llm = ChatOllama(model="deepseek-r1:7b", temperature=0.7, max_completions_tokens=10)
st.header("Chat with Ollama")


paper_input = st.selectbox( "Select Research Paper Name", ["Attention Is All You Need", "BERT: Pre-training of Deep Bidirectional Transformers", "GPT-3: Language Models are Few-Shot Learners", "Diffusion Models Beat GANs on Image Synthesis"] )

style_input = st.selectbox( "Select Explanation Style", ["Beginner-Friendly", "Technical", "Code-Oriented", "Mathematical"] ) 

length_input = st.selectbox( "Select Explanation Length", ["Short (1-2 paragraphs)", "Medium (3-5 paragraphs)", "Long (detailed explanation)"] )

template = PromptTemplate.from_json('template.json')



user_input = st.text_input("enter your prompt")
if st.button('summerize'):
    result = llm.invoke({
        'paper_input':paper_input,
        'style_input':style_input,
        'length_input':length_input
    })
    st.write(result.content)
