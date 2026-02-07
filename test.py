import os
from langchain_community.llms import Ollama
import streamlit as st
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

## Prompt Template

prompt=ChatPromptTemplate.from_messages(
    [
        ("system", "you are helpful assistant. Please respond to the question asked"),
        ("user", "Question:{question}")
    ]
)


## Streamlit Framework
st.title("Langchain Demo with Gemma Model")
input_text = st.text_input("What you have in your mind?")


##calling Model
llm=Ollama(model="gemma:2b")
output_parser = StrOutputParser()
chain = prompt|llm|output_parser


if input_text:
    st.write(chain.invoke({"question":input_text}))