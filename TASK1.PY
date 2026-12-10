
def chatbot():
    print("Chatbot: Hello! Type 'bye' or 'exit' to end the conversation.\n")
    
    while True:
        user_input = input("You: ").strip().lower()
        
        if user_input in ["hello", "hi", "hey"]:
            print("Chatbot: Hi there! How can I help you today?")
        elif user_input in ["how are you", "how are you?"]:
            print("Chatbot: I'm fine, thanks for asking!")
        elif user_input in ["what is your name", "what's your name?"]:
            print("Chatbot: I am a simple rule-based Python chatbot.")
        elif user_input in ["bye", "exit", "goodbye"]:
            print("Chatbot: Goodbye! Have a great day!")
            break
        else:
            print("Chatbot: Sorry, I didn't understand that. Try asking something else.")

if __name__ == "__main__":
    chatbot()

