# CodeAlpha Task 4: Basic Chatbot

# Function to generate chatbot responses
def chatbot_response(user_input):

    user_input = user_input.lower()

    if user_input == "hello":
        return "Hi! Welcome to the chatbot."

    elif user_input == "hi":
        return "Hello! How can I help you?"

    elif user_input == "how are you":
        return "I'm fine, thanks! How are you?"

    elif user_input == "what is your name":
        return "I'm Python Chatbot."

    elif user_input == "what can you do":
        return "I can answer simple predefined questions."

    elif user_input == "who created you":
        return "I was created using Python programming."

    elif user_input == "thank you":
        return "You're welcome!"

    elif user_input == "bye":
        return "Goodbye! Have a nice day."

    else:
        return "Sorry, I don't understand that message."


# Main chatbot program
print("================================")
print("       PYTHON CHATBOT")
print("================================")

print("Chatbot: Hello! Welcome!")
print("Chatbot: Type 'bye' to exit.")

while True:

    user_message = input("\nYou: ")

    response = chatbot_response(user_message)

    print("Chatbot:", response)

    if user_message.lower() == "bye":
        break

print("\nChatbot session ended.")
