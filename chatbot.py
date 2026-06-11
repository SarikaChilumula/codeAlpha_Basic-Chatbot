
print("==================")
print("  PYTHON CHATBOT  ")
print("==================")

name = input("Enter your name: ")
print(f"\nHello {name}! I am Chatbot")
print("Type 'bye' to exit.\n")

while True:
    user = input("you: ").lower()

    if user == "hello":
        print("Bot: hi! Nice to meet you.")

    elif user == "how are you":
        print("Bot: I am doing great. Thanks for asking!")    

    elif user == "what is your name":
        print("Bot: My name is Chatbot.")    

    elif user == "who created you":
        print("Bot: I was created by sarika chilumula using Python.")

    elif user == "help":
        print("Bot: Try asking:")
        print("     - hello")        
        print("     - how are you")
        print("     - what is your name")
        print("     - who created you")
        print("     - bye")

    elif user == "bye!":
        print("Bot: Goodbye! Have a nice day.")
        break

    else:
        print("Bot: sorry, I don't understand that.")        
