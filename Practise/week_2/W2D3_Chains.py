from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
import os

# Load variables from .env file
load_dotenv()
# Read environment variables
api_key = os.getenv("API_KEY")

prompt =  ChatPromptTemplate.from_template("Explain the {topic} in simple terms.")
model = ChatOpenAI(model_name="gpt-4o-mini", openai_api_key=api_key)
output_parser = StrOutputParser()

print("All 3 pieces are ready to be chained together.")
chain = prompt | model | output_parser

print("Chain is ready to be executed.")

answer = chain.invoke({"topic": "quantum computing"})

print("Answer:", answer)
