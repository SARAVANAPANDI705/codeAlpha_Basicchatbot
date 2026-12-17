
def chatbot():

    print("Welcome to CodeAlpha Chatbot!")

    while True:
        user = input("You: ").strip().lower()

        if user == "hello":
            print("Chatbot: Hi! How can I help you?")

        elif user == "how are you":
            print("Chatbot: I'm fine, thank you!")

        elif user == "what is your name":
            print("Chatbot: I am CodeAlpha Chatbot!")

        elif user == "good morning":
            print("Chatbot: Good morning! Have a nice day!")

        elif user == "thank you":
            print("Chatbot: You're welcome!")

        elif user == "bye":
            print("Chatbot: Goodbye! Have a nice day!")
            break

        else:
            print("Chatbot: Sorry, I don't understand.")


chatbot()
