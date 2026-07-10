from app.agents.assistant import Assistant
from app.state.conversation import ConversationState

state = ConversationState()

print(state)


def main():

    assistant = Assistant()

    print("🍬 Welcome to Kronos Candies AI")
    print("Type 'exit' to quit.\n")

    while True:

        user = input("You: ")

        if user.lower() == "exit":
            break

        reply = assistant.chat(user)

        print(f"\nAssistant: {reply}\n")


if __name__ == "__main__":
    main()