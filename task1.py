# ============================================
# SMART RULE-BASED CHATBOT USING PYTHON
# Beginner-Friendly AI Internship Project
# ============================================

import random
import datetime

# Function to generate chatbot response
def chatbot_response(user_input):

    # Convert input to lowercase
    user_input = user_input.lower()

    # Greetings
    greetings = ["hello", "hi", "hey", "hii", "hola"]

    if any(word in user_input for word in greetings):
        responses = [
            "👋 Hello! How can I help you today?",
            "😊 Hi there! Nice to talk with you.",
            "🤖 Hey! I'm your smart chatbot.",
            "✨ Hello! Ask me anything."
        ]
        return random.choice(responses)

    # How are you
    elif "how are you" in user_input:
        return "😊 I'm doing great and always ready to chat with you!"

    # Name
    elif "your name" in user_input or "who are you" in user_input:
        return "🤖 I'm CodSoft Smart Chatbot created using Python."

    # Creator
    elif "who created you" in user_input:
        return "💻 I was created by a Python programmer as an AI internship project."

    # Time
    elif "time" in user_input:
        current_time = datetime.datetime.now().strftime("%I:%M %p")
        return f"⏰ Current time is {current_time}"

    # Date
    elif "date" in user_input:
        current_date = datetime.datetime.now().strftime("%d-%m-%Y")
        return f"📅 Today's date is {current_date}"

    # Good Morning
    elif "good morning" in user_input:
        return "☀️ Good Morning! Hope you have a wonderful day ahead."

    # Good Night
    elif "good night" in user_input:
        return "🌙 Good Night! Sweet dreams and take care."

    # Help
    elif "help" in user_input:
        return """
📌 I can help you with:
• Greetings
• Time and Date
• Basic AI questions
• Motivation
• Python information
• Simple chatting
"""

    # Python
    elif "python" in user_input:
        return "🐍 Python is a powerful and beginner-friendly programming language widely used in AI, web development, automation, and data science."

    # AI
    elif "artificial intelligence" in user_input or "ai" in user_input:
        return "🧠 Artificial Intelligence enables machines to think, learn, and solve problems like humans."

    # Motivation
    elif "motivate me" in user_input or "motivation" in user_input:
        quotes = [
            "🌟 Believe in yourself and keep learning.",
            "🚀 Small progress every day leads to success.",
            "💡 Consistency is more powerful than talent.",
            "🔥 Never stop improving yourself."
        ]
        return random.choice(quotes)

    # Weather
    elif "weather" in user_input:
        return "🌤️ I cannot check live weather yet, but you can connect me with a weather API in future."

    # Favorite color
    elif "favorite color" in user_input:
        return "🎨 I like blue because it represents technology and intelligence."

    # Joke
    elif "joke" in user_input:
        jokes = [
            "😂 Why do programmers prefer dark mode? Because light attracts bugs!",
            "🤣 Why was the computer cold? Because it left its Windows open!",
            "😄 Why do Python programmers wear glasses? Because they can't C!"
        ]
        return random.choice(jokes)

    # Thanks
    elif "thank you" in user_input or "thanks" in user_input:
        return "😊 You're welcome! Happy to help."

    # Goodbye
    elif user_input in ["bye", "exit", "quit"]:
        return "👋 Goodbye! Have a wonderful day."

    # Default intelligent response
    else:
        intelligent_responses = [
            "🤔 That's interesting. Can you tell me more?",
            "💡 I am still learning. Please ask me something simpler.",
            "😊 I may not know that yet, but I'm improving every day.",
            "📚 That's a good question. I will learn it in future updates.",
            "⚡ Sorry, I don't fully understand that yet."
        ]

        return random.choice(intelligent_responses)


# ============================================
# MAIN CHATBOT PROGRAM
# ============================================

print("=======================================")
print("🤖 WELCOME TO SMART RULE-BASED CHATBOT")
print("=======================================")
print("Type 'bye' to exit the chatbot.\n")

# Infinite loop
while True:

    # User input
    user_message = input("You: ")

    # Bot response
    bot_reply = chatbot_response(user_message)

    # Print response
    print("Bot:", bot_reply)

    # Exit condition
    if user_message.lower() in ["bye", "exit", "quit"]:
        print("🔴 Chatbot session ended.")
        break