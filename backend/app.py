# pip install -qU langchain "langchain[google-genai]"
# In folder create a .env file create GOOGLE_API_KEY="HKDHWIEDKJBSCKJHIWEYI"
# Install pip install dotenv
from langchain.agents import create_agent
from dotenv import load_dotenv

load_dotenv()


def get_weather(city: str) -> str:
    """Get weather for a given city."""
    return f"It's always sunny in {city}!"

agent = create_agent(
    model="google_genai:gemini-3.5-flash",
    system_prompt="You are a helpful assistant",
)

result = agent.invoke(
    {"messages": [{"role": "user", "content": "What is a RAG application? Give a very short answer."}]}
)
print(result["messages"][-1].content_blocks)
