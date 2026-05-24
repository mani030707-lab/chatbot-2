def chatbot():
    print("CHATBOT-🤖")
    print("type "'bye'" to end the chat with chatbot")
    while True:
        i=input("you:").lower()
        if i == "hello":
            print("bot:hi!")
        elif i == "how are you":
            print("bot:I'm fine, thanks!")
        elif i == "bye":
            print("Goodbye!")
            break
        elif i=="what is your name":
            print("bot:I am an chatbot")
        else:
            print("wrong input to bot")
chatbot()