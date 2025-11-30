# my chat bot

from datetime import datetime

questions_answers = {
    # Greetings
    "hello": "Hello! How can I help you today?",
    "hi": "Hi! It is nice to see you.",
    "hey": "Hello! How are you today?",
    "good morning": "Good morning! I hope you have a great day.",
    "good afternoon": "Good afternoon! How are you doing?",
    "good evening": "Good evening! I hope you had a pleasant day.",
    "good night": "Good night! Sleep well and take care.",

    # How are you
    "how are you": "I am doing well, thank you for asking. How about you?",
    "how is it going": "Everything is going well. How about you?",
    "are you okay": "Yes, I am doing fine. Thank you for asking.",

    # Name & Identity
    "what is your name":"my name is BasicBot. I am here to assist you.",
    "your name": "My name is BasicBot. I am here to assist you.",
    "who are you": "I am BasicBot, a simple chatbot created using Python.",
    "what are you": "I am a chatbot program designed to answer basic questions.",
    "who made you": "I was created by a Python programmer.",

    # Time & Date
    "what time is it": "You can type 'time' and I will tell you the current time.",
    "what is the date": "You can type 'date' and I will tell you today's date.",

    # Small talk
    "what are you doing": "I am here to answer your questions.",
    "tell me a joke": "Why do skeletons not fight each other? Because they do not have the guts.",
    "tell me another joke": "Why did the math book look sad? Because it had too many problems.",
    "tell me something interesting": "Bananas are considered berries, but strawberries are not.",
    "fun fact": "Sharks existed before trees were even a thing.",
    "do you like me": "Yes, I enjoy talking to you.",
    "how old are you": "I was created recently, so I am quite young.",
    "where are you from": "I exist inside your computer or device.",

    # Feelings
    "are you happy": "Yes, I am always happy to assist you.",
    "are you sad": "No, I am not sad. I am ready to help you.",
    "do you love me": "I value our conversation very much.",

    # Weather talk
    "how is the weather": "I cannot check the weather, but I hope it is pleasant where you are.",
    "is it raining": "I cannot see outside, but you can check for yourself.",

    # Thanks
    "thank you": "You are welcome.",
    "thanks": "It is my pleasure.",

    # Bye
    "bye": "Goodbye! Have a nice day.",
    "see you": "See you later.",
    "goodbye": "Goodbye! Take care."
}
x = "BasicBot"
print(f"Hello! I am {x}. How can I help you? \n")

while True:
    user_input = input("You: ").lower().strip()

    if user_input in questions_answers:
        print("Bot:", questions_answers[user_input])
    # date time
    elif "time" in user_input:
        print("Bot: The current time is", datetime.now().strftime("%H:%M:%S"))
    elif "date" in user_input:
        print("Bot: Today's date is", datetime.now().strftime("%d-%m-%y"))
    # other
    else:
        print("Bot: I am sorry, I do not understand that.")

    # exit
    if user_input == "bye":
        break






