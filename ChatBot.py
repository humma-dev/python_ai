def chatbot():
    print("=== Simple Chatbot ===")
    print("Type 'bye' to exit.\n")

    while True:
        user_input = input("You: ").lower()

        if user_input == "hello":
            print("Bot: Hi! How can I help you?")

        elif user_input == "how are you":
            print("Bot: I'm fine, thanks!")

        elif user_input == "what is your name":
            print("Bot: My name is ChatBot.")

        elif user_input == "good morning":
            print("Bot: Good Morning! Have a great day.")

        elif user_input == "thank you":
            print("Bot: You're welcome!")

        elif user_input == "who created you":
            print("Bot: I was created using Python programming.")

        elif user_input == "what can you do":
            print("Bot: I can answer simple questions.")

        elif user_input == "where are you from":
            print("Bot: I live inside a computer program.")

        elif user_input == "tell me a joke":
            print("Bot: Why do programmers prefer dark mode? Because light attracts bugs!")

        elif user_input == "what is python":
            print("Bot: Python is a popular programming language")

        elif user_input == "bye":
            print("Bot: Goodbye! Have a nice day.")
            break

        else:
            print("Bot: Sorry, I don't understand that.")

chatbot()