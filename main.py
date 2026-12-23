from agents.simpleAgent import create_my_agent


def main():

    agent = create_my_agent()
    # Unique conversation identifier
    thread_id = "pranay-session-1"

    print("AI Agent Started!")
    print("Type 'exit' to stop.")
    print("Type 'new' to start a fresh conversation.")
    print("AI Agent Started!")

    while True:

        question = input("\nYou: ")

        if question.lower() in ["exit", "quit"]:
            break

        if question.lower() == "new":
            thread_id = input("Enter new conversation ID: ")
            continue

         # Pass conversation ID to LangGraph
        config = {
            "configurable": {
                "thread_id": thread_id
            }
        }
        result = agent.invoke({
            "messages": [
                {"role": "user", "content": question}
            ]
            config=config
        })
        
        print(
            "\nAI:",
            result["messages"][-1].content
        )


if __name__ == "__main__":
    main()