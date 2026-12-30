from agno.agent import Agent
from agno.models.groq import Groq
from dotenv import load_dotenv
from agno.db.sqlite import SqliteDb
from rich.pretty import pprint

load_dotenv()

db = SqliteDb(db_file="agno.db")

def build_agent():
    return Agent(
        db = db,
        model=Groq(id="openai/gpt-oss-20b"),
        markdown=True,
        add_history_to_context=True,
        update_memory_on_run=True,
        add_memories_to_context=True
    )

agent = build_agent()

user_id = "palsayan993@gmail.com"

agent.print_response("I am Sayan & I am a ML Engineer.", user_id=user_id)
agent.print_response("Who am I?", user_id=user_id)

memories = agent.get_user_memories(
    user_id=user_id
)

print("MEMORIES: ")
pprint(memories)