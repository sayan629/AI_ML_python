from agno.agent import agent
from agno.models.openai import OpenAIResponses
from agno.models.groq import Groq

def build_agent():
    return Agent (
        model = OpenAIResponses(id="gpt-6.1-sol"),
        markdown = True,
        
    )
    