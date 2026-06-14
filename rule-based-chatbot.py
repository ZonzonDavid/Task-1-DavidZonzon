#Needed when you want the chatbot to choose different replies randomly instead of giving the same reply every time.
import random

# This is a simple rule-based chatbot that responds to user input based on predefined rules.
print("Welcome to ZonzonBot!")

print("I am your Week 1 rule-based AI chatbot.")

print("Type 'bye', 'exit', or 'quit' to end the chat.")

print("First you can tell me your name.")

print("Then you can ask me what is AI?, what is Python?, what is your name?, what I can do, what is my purpose?, or just say hi! please always end with a question mark when asking questions, and I will do my best to respond. If I don't understand, I will save your input for my developer to improve me. Let's chat!")

# Predefined responses for greetings
greeting_responses = [
    "Hello! How can I help you today?",
    "Hi there! What would you like to learn?",
    "Hey! I am ready to chat with you."
]

responses = {
    "hello": "Hello! How can I help you?",
    "what is your name?": "My name is DecodeBot.",
    "what is ai?": "AI means Artificial Intelligence.",
    "what is python?": "Python is a beginner-friendly programming language.",
    "how are you?": "I am doing great and ready to help you learn.",
    "what can you do?": "I can respond to greetings, simple questions, AI topics, and exit commands.",
    "motivate": "Every expert started from the basics. Mastering if-else logic is a strong first step.",
    "help": "You can ask me about AI, Python, my name, what I can do, or type 'bye' to exit.",
    "thank you": "You're welcome! I'm here to help you learn.",
    "thanks": "You're welcome! I'm here to help you learn.",
    "what is your purpose": "My purpose is to assist you in learning about AI and programming concepts.",
    "python": "Python is a beginner-friendly programming language great for AI and automation!",
    "ai": "AI stands for Artificial Intelligence - machines that simulate human thinking and decision-making.",
    "machine learning": "ML is a subset of AI where systems learn patterns from data without being explicitly programmed.",
    "deep learning": "Deep learning uses neural networks with many layers to recognize complex patterns.",
    "data science": "Data science combines statistics, programming and domain knowledge to extract insights from data.",
}


aliases = {
    "hi": "hello",
    "hey": "hello",
    "sup": "hello",
    "what's up": "hello",
    "goodbye": "bye",
    "see you": "bye",
    "are you good?": "how are you?",
    "can you help me?": "help",
    "what can you do?": "what can you do?",
    #Aliases for questions without question marks
    "what is your name": "what is your name?",
    "what is ai": "what is ai?",
    "what is python": "what is python?",
    "what is your purpose": "what is your purpose?",
    "what is your use": "what is your purpose?"
}

# Main chat loop
user_name = None
awaiting_topic = False

while True:
    user_input = input("You: ")
    user_input = user_input.lower().strip()
    
    if user_input.startswith("my name is "):
        user_name = user_input.replace("my name is ", "").title()
        print(f"Bot: Nice to meet you, {user_name}!")
        continue

    # Check if the user input matches any alias
    if user_input in aliases:
        user_input = aliases[user_input]
    
    # Check if we are awaiting a topic after the user said "learn"      
    if user_input == "learn":
        print("Bot: Sure! What topic would you like to learn about? (try: ai, python, machine learning)")
        awaiting_topic = True
        continue
    
    
    # Search using keyword matching (same as your main logic)
    if awaiting_topic:
        reply = None
        
        for key in responses:
            if user_input == key or key in user_input:
                reply = responses[key]
                break
    
        if reply:
            print(f"Bot: Great choice! Here's what I know about '{user_input}':")
            print(f"Bot: {reply}")
        else:
            print(f"Bot: I don't have info on '{user_input}' yet - but ask later!")
    
        continue
    
    # Check for exit commands
    if user_input in ["bye", "exit", "quit"]:
        print("Bot: Goodbye! Keep learning and keep building.")
        break
    # Check for greetings

    elif user_input in ["hello", "hi", "hey", "good day"]:
        print("Bot:", random.choice(greeting_responses))
        print("Bot: What topic would you like to learn about today? (AI, Python, etc.)")
        awaiting_topic = True
    # Check for predefined responses
    else:
        reply = None

        
        for key in responses:
            print(f"CHECKING: '{key}' == '{user_input}' → {key == user_input}")
            if user_input == key or key in user_input:
                reply = responses[key]
                break

        if reply:
            print("Bot:", reply)
        else:
            print("Bot: I do not understand that yet. I will save it so my developer can improve me.")
            with open("unknown_inputs.txt", "a") as file:
                file.write(user_input + "\n")
    
            
            
"""""
This chatbot is designed to respond to specific user inputs based on predefined rules, responses stored in the dictionary.
It uses if-else statements to determine the appropriate response for each input. The chatbot can handle greetings, questions about AI and Python, and exit commands.
If the user input is not recognized, it saves the input to a file for future improvement of the chatbot's responses.
it also includes a feature to randomly select a greeting response from a list of predefined greetings, making the chatbot's interactions more dynamic and less repetitive.
it also includes an alias system to recognize different variations of user inputs and map them to the same response, enhancing the chatbot's ability to understand user queries.
it uses key in user_input to allow for more flexible matching of user inputs, enabling the chatbot to respond to inputs that contain the key phrases rather than requiring an exact match.
it creates a follow-up question when the user says "learn" to ask for a specific topic, and then provides information based on the user's response, making the chatbot more interactive and engaging.
it is a simple implementation of a rule-based chatbot, which can be further expanded with more complex rules and responses as needed.
Published on GitHub: https://github.com/ZonzonDavid
"""""
