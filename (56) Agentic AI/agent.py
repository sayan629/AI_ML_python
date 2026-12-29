from agno.agent import Agent
from agno.models.groq import Groq
from dotenv import load_dotenv

load_dotenv()

def build_agent():
    return Agent(
        model=Groq(id="openai/gpt-oss-20b"),
        markdown=True,
        instructions="You are a helpful and expert travel agent."
    )

groq_agent = build_agent()

groq_agent.print_response("My budget is 1L INR, should I travel to Goa or Phuket?")