from agents.langraphAgent import agent

from langchain_core.messages import HumanMessage,AIMessage


def main():

    print("LangGraph AI Agent Started!")

    # Conversation identifier
    thread_id = "pranay-session-1"

    config = {
        "configurable": {
            "thread_id": thread_id
        }
    }

    while True:

        question = input("\nYou: ")

        if question.lower() in ["exit", "quit"]:
            break

        # Invoke graph
        result = agent.invoke(
            {
                "messages": [
                    HumanMessage(content=question)
                ]
            },
            config=config
        )
        for message in result["messages"]:

           if isinstance(message, AIMessage) and message.tool_calls:
              for tool_call in message.tool_calls:
                 print(f"\n🔧 Tool called: {tool_call['name']}")

              if tool_call["name"] == "duckduckgo_search":
                print("🔍 Searching the web...")

           elif message.type == "tool":
               print(f"📦 Tool result received: {message.name}")

        # Display final response
        print("\nAI:")

        print(result["messages"][-1].content)

        # for chunk in agent.stream(
        #     {"messages": [HumanMessage(content=question)]},
        #     config=config,
        #     stream_mode="updates"
        # ):

        #     for node_name, node_output in chunk.items():

        #       if node_name == "llm":
        #          for message in node_output.get("messages", []):
        #            if message.tool_calls:
        #                 for tool_call in message.tool_calls:
        #                   print(
        #                     f"\n🔧 Calling tool: {tool_call['name']}"
        #                   )
        #            elif message.content:
        #                final_answer = message.content

        #       elif node_name == "tools":
        #          print("\n✅ Tool execution completed")

        #     print(final_answer)
if __name__ == "__main__":
    main()