print("Hi! I am your chatbot. Type 'bye' to exit.")

while True:
    user = input("You: ").lower()

    if user in ["hi", "hello", "hey"]:
        print("Bot: Hello! How can I help you?")
    elif "name" in user:
        print("Bot: I am a simple chatbot.")
    elif "how are you" in user:
        print("Bot: I am fine! What about you?")
    elif "python" in user:
        print("Bot: Python is a programming language.")
    elif user == "bye":
        print("Bot: Goodbye!")
        break
    else:
        print("Bot: Sorry, I don't understand.")