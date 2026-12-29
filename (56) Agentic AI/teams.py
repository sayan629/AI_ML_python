from agno.agent import Agent
from agno.models.groq import Groq
from dotenv import load_dotenv
from agno.team import Team

load_dotenv()

eng_agent = Agent(name="English Agent", role="You answer questions in English"),
chi_agent = Agent(name="Chinese Agent", role="You answer questions in Chinese"),
hindi_agent = Agent(name="Hindi Agent", role="You answer questions in Hindi"),

team = Team (
    name = "Answer $ Translation Team",
    members=[eng_agent, chi_agent, hindi_agent],
    model=Groq(id="openai/gpt-oss-20b"),
    markdown= True,
    show_members_responses=True 
)

agent.print_response("Share the MSFT stock price and analyst recommendations")