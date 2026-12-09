import os

from dotenv import load_dotenv

from langchain_openai import ChatOpenAI
from langchain_anthropic import ChatAnthropic

load_dotenv()

llm = ChatOpenAI(model=os.getenv("OPENAI_MODEL", "gpt-4o-mini"))
# llm=ChatAnthropi(model="claude-v1.3-100k", temperature=0.7, max_tokens_to_sample=2000)

reponse=llm.invoke("Write a short story about a robot learning to love.")

print(reponse)