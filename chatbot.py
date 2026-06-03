
# Simple Rule-Based Chatbot for Beginners
# This chatbot responds to user input based on pre-defined rules

# Define responses for different user inputs
responses = {
    "hello": "Hi there! How can I help you?",
    "hi": "Hello! Nice to meet you!",
    "how are you": "I'm doing great, thanks for asking!",
    "what is your name": "I'm a simple chatbot created for learning!",
    "bye": "Goodbye! Have a great day!",
    "help": "I can chat with you! Try saying hello, asking how I am, or type 'bye' to exit.",
    "what time is it": "I don't have access to the time, but I hope you're having a good day!",
    "thank you": "You're welcome!",
    "thanks": "Happy to help!",
}

# Function to get bot response
def get_response(user_input):
    # Convert user input to lowercase to match keys in responses dictionary
    user_input = user_input.lower().strip()
    
    # Check if user input matches any key in responses
    if user_input in responses:
        return responses[user_input]
    
    # If no exact match, return a default message
    else:
        return "I'm not sure about that. Try typing 'help' for suggestions!"

# Main chatbot function
def chatbot():
    print("🤖 Simple Chatbot Started!")
    print("Type 'bye' to exit\n")
    
    # Keep chatting until user says bye
    while True:
        # Get user input
        user_message = input("You: ")
        
        # Check if user wants to exit
        if user_message.lower() == "bye":
            print("Bot: Goodbye! Have a great day!")
            break
        
        # Get and display bot response
        bot_response = get_response(user_message)
        print(f"Bot: {bot_response}\n")

# Start the chatbot
if __name__ == "__main__":
    chatbot()
