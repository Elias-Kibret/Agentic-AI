from dotenv import load_dotenv

from langchain_anthropic import ChatAnthropic

load_dotenv()

llm = ChatAnthropic(
    model_name="claude-haiku-5-5",
    max_tokens_to_sample=96,
)

response = llm.invoke("Write a complete robot-love story in 50 words or fewer.")

print(response.content)