from agno.agent import Agent
from agno.models.groq import Groq
from dotenv import load_dotenv
from agno.db.sqlite import SqliteDb

load_dotenv()

db = SqliteDb(file_path="agno.db")
db.clear_memories()

def build_agent():
    return Agent(
        db = db,
        model=Groq(id="openai/gpt-oss-20b"),
        markdown=True,
        add_history_to_context=True
    )

groq_agent = build_agent()

groq_agent.print_response("Is it safe to travel Palestine?")