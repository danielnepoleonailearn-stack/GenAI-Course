from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
import os

# Load variables from .env file
load_dotenv()

if os.getenv("LANGSMITH_TRACING") == "true":
    print("Langsmith tracing is enabled. You can view the traces at https://api.langchain.com/traces")
else:
    print("Langsmith tracing is disabled. Set LANGSMITH_TRACING=true in your .env file to enable tracing.")

prompt =  ChatPromptTemplate.from_template("Explain the {topic} in simple terms.")
model = ChatOpenAI(model_name="gpt-4o-mini", openai_api_key=os.getenv("OPENAI_API_KEY"))
output_parser = StrOutputParser()

print("All 3 pieces are ready to be chained together.")
chain = prompt | model | output_parser

#print("Chain is ready to be executed.")
prompts = ["Agentic ai qa usecases", "Services offered by Revinate", "Tirunelveli district in Tamilnadu"]
for p in prompts:
 print(model.invoke(p).content)

