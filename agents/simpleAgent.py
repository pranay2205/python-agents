from langchain.agents import create_agent
from langgraph.checkpoint.memory import InMemorySaver
from llm.model_factory import get_llm


memory = InMemorySaver()

def create_my_agent():

    llm = get_llm()

    agent = create_agent(
        model=llm,
        system_prompt="""
        You are a helpful AI assistant.

        Use the available tools whenever calculations
        are required.

        Explain your answers clearly.
        """,
        checkpointer=memory
    )

    return agent