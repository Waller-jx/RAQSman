from langchain.agents import initialize_agent, AgentType
from langchain.chat_models import ChatOpenAI
from agent.tools import TOOLS
from config import *

def build():
    llm = ChatOpenAI(model=LLM_MODEL, temperature=0)
    return initialize_agent(TOOLS, llm, agent=AgentType.OPENAI_FUNCTIONS, verbose=True)
