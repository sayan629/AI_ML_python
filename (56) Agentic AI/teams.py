from agno.agent import Agent
from agno.models.groq import Groq
from agno.team import Team
from dotenv import load_dotenv

load_dotenv()

model = Groq(id="openai/gpt-oss-20b")

eng_agent = Agent(name="English Agent", model=model, role="You answer questions in English")
chi_agent = Agent(name="Chinese Agent", model=model, role="You answer questions in Chinese")
hindi_agent = Agent(name="Hindi Agent", model=model, role="You answer questions in Hindi")

team_leader = Team(
    name="Answer & Translation Team",
    members=[eng_agent, chi_agent, hindi_agent],
    model=model,
    markdown=True,
    show_members_responses=True,
    instructions="""All member agents must respond to answer the query in their specific language.
    Do not route to just one agent.
    Output the response of all agents."""
)

team_leader.print_response("What is the Capital of India?")