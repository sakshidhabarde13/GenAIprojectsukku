from langchain_community.llms import ollama
from langchain_ollama import OllamaLLM
import streamlit as st
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

#creating prompt

prompt = ChatPromptTemplate.from_messages(
    [
        ("system",'You are helpful assistant,please respond to the question asked'),
        ("user","Question:{question}")
    ]
)

st.title('MY GPT')
input_text = st.text_input('What question do you have in mind')

#let's create LLM chain system
llm = OllamaLLM(model="gemma2:2b")
output_parser = StrOutputParser()
chain = prompt | llm | output_parser

if input_text:
    st.write(chain.invoke({"question":input_text}))
