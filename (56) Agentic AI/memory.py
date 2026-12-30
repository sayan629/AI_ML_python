from agno.agent import Agent
from agno.models.groq import Groq
from dotenv import load_dotenv
from agno.db.sqlite import SqliteDb
from rich.pretty import pprint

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

agent = build_agent()

user_id = "palsayan993@gmail.com"
agent.print_response("What is the capital of Australia?", user_id=user_id)
agent.print_response("What is the best time to visit it?", user_id=user_id)

memories = agent.get_user_memories(
    user_id=user_id
)

print("MEMORIES: ")
print(memories)