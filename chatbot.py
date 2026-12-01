""" CodeAlpha Task 4: Basic Chatbot """

def get_response(user_input):
    text = user_input.strip().lower()

    # Exit conditions
    if text in ["bye", "goodbye", "exit", "quit", "see you"]:
        return None

    # Greetings
    if text in ["hello", "hi", "hey", "hii", "hello there"]:
        return "Hey! Nice to meet you 😊"

    if text in ["how are you", "how are you doing", "how its going"]:
        return "I'm doing great, thanks for asking "

    if text in ["what is your name", "your name", "who are you", "what's your name"]:
        return "I'm CodeBot a simple chatbot created for CodeAlpha internship."

    if text in ["help", "what can you do"]:
        return "You can talk to me about:\n- Greetings\n- How I'm doing\n- My name\n- Or just say bye to exit"

    if text in ["thank you", "thanks", "thank u"]:
        return "You're welcome Happy to help."

    if text in ["good morning"]:
        return "Good morning Hope you have a great day."

    if text in ["good night"]:
        return "Good night Sleep well."

    if text == "":
        return "Please type something so I can reply."

    # Default response
    return "Hmm, I didn't understand that. Type 'help' to see what I can talk about."


def main():
    print("=== CODEBOT ===")
    print("A simple rule-based chatbot")
    print("Type 'bye' anytime to exit\n")

    while True:
        user_input = input("You: ")
        reply = get_response(user_input)

        if reply is None:
            print("Bot: Goodbye Have a nice day 👋")
            break

        print("Bot", reply)


if __name__ == "__main__":
    main()