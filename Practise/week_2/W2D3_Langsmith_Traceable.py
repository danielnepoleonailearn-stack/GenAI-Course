import os
import dotenv
from langsmith import traceable

dotenv.load_dotenv()
    
os.environ["OPENAI_API_KEY"] = os.getenv("API_KEY")
os.environ["LANGSMITH_API_KEY"] = os.getenv("LANGCHAIN_API_KEY")
os.environ["LANGSMITH_TRACING"] = "true"
os.environ["LANGSMITH_PROJECT"]= "LangsmithFirstProject"

@traceable
def function1():
    return "Hello from function 1"

print(function1())