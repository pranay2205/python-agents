from langgraph.graph import StateGraph, START, END, MessagesState

from langgraph.prebuilt import ToolNode, tools_condition

from langgraph.checkpoint.memory import InMemorySaver

from langchain_core.messages import SystemMessage,HumanMessage

from llm.model_factory import get_llm

from tools.calculator import multiply, add
from tools.webSearch import web_search

# STEP 1: Initialize LLM

llm = get_llm()


# STEP 2: Register tools

tools = [multiply, add, web_search]


# STEP 3: Bind tools to LLM

llm_with_tools = llm.bind_tools(tools)


# STEP 4: Define LLM node

def call_llm(state: MessagesState):

    

    system_message = SystemMessage(
        content="""
        You are a helpful mathematical AI assistant.

        You can use multiplication and addition tools.

        Use tools whenever calculations are required.

        Explain your final answer clearly.
        """
    )

    response = llm_with_tools.invoke(
        [system_message] + state["messages"]
    )

    return {
        "messages": [response]
    }


# STEP 5: Create tool node

tool_node = ToolNode(tools)


# STEP 6: Build graph

builder = StateGraph(MessagesState)


# Register nodes

builder.add_node("llm", call_llm)

builder.add_node("tools", tool_node)

# Define edges

builder.add_edge(START, "llm")

# Conditional routing

builder.add_conditional_edges(
    "llm",
    tools_condition
)

# After tool execution, return to LLM

builder.add_edge("tools", "llm")

# STEP 7: Add conversation memory

memory = InMemorySaver()

# STEP 8: Compile graph

agent = builder.compile(
    checkpointer=memory
)

def reply_to(message: str, session_id: str) -> str:
    result = agent.invoke(
        {"messages": [HumanMessage(content=message)]},
        config={"configurable": {"thread_id": session_id}},
    )
    return result["messages"][-1].content
