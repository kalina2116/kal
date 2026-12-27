"""Text to Voice Chatbot: you type, the bot answers with text and voice."""

import pyttsx3

# word to look for : answer
ANSWERS = {
    "morning": "Good morning!",
    "hey": "Hey! How are you?",
    "what is up": "Not much. What about you?",
    "nice to meet you": "Nice to meet you too.",
    "see you": "See you soon!",
    "welcome": "Thank you!",
    "sorry": "No problem.",
    "please": "Sure, I will try.",
    "yes": "Great!",
    "no": "Okay, no problem.",
    "ok": "Okay!",
    "good": "That is nice.",
    "bad": "I am sorry to hear that.",
    "tired": "Please take some rest.",
    "hungry": "Go and eat something tasty.",
    "thirsty": "Drink some water.",
    "bored": "You can read a book or play a game.",
    "family": "Family is very important.",
    "mother": "Mothers are very special.",
    "father": "Fathers are very special.",
    "friend": "Good friends help each other.",
    "love": "Love and kindness are important.",
    "home": "Home is a nice place to rest.",
    "university": "University is a place for higher learning.",
    "class": "Pay attention in class and ask questions.",
    "homework": "Do your homework step by step.",
    "math": "Math is the study of numbers.",
    "english": "Practice English every day.",
    "amharic": "Amharic is a language of Ethiopia.",
    "science": "Science helps us understand the world.",
    "history": "History tells us about the past.",
    "book": "Reading books is a good habit.",
    "library": "A library has many books.",
    "programming": "Programming means giving instructions to a computer.",
    "code": "Code is a set of instructions.",
    "github": "GitHub is a website for sharing code.",
    "jupyter": "Jupyter is a tool for running Python.",
    "anaconda": "Anaconda helps us use Python.",
    "chatbot": "A chatbot is a program that talks with people.",
    "robot": "Robots are machines that can do tasks.",
    "phone": "A phone helps us talk to people.",
    "game": "Games are fun, but take breaks.",
    "movie": "Movies can be fun to watch.",
    "dance": "Dancing is good exercise.",
    "travel": "Travel helps us see new places.",
    "injera": "Injera is a popular Ethiopian food.",
    "water": "Water is important for life.",
    "fruit": "Fruits are good for health.",
    "weather": "I cannot check the weather.",
    "time": "I cannot tell the time.",
    "sun": "The sun gives us light and heat.",
    "moon": "The moon goes around the Earth.",
    "earth": "Earth is our home planet.",
    "africa": "Africa is a large continent.",
    "animal": "There are many kinds of animals.",
    "dog": "Dogs are friendly animals.",
    "cat": "Cats are cute animals.",
    "lion": "The lion is a strong wild cat.",
    "health": "Sleep well, eat well and exercise.",
    "doctor": "Doctors help sick people.",
    "job": "Every job needs effort and learning.",
    "money": "Spend money carefully.",
    "dream": "Work step by step for your dream.",
    "hello": "Hello! How can I help you?",
    "hi": "Hi! Nice to meet you.",
    "selam": "Selam! How are you?",
    "good morning": "Good morning! Have a nice day.",
    "good afternoon": "Good afternoon!",
    "good evening": "Good evening!",
    "good night": "Good night! Sleep well.",
    "how are you": "I am fine, thank you.",
    "i am fine": "That is good to hear.",
    "your name": "My name is Chatbot.",
    "who are you": "I am a simple chatbot.",
    "how old are you": "I am a new program.",
    "where are you from": "I live inside your computer.",
    "who made you": "A student made me with Python.",
    "what can you do": "I can chat with you and speak.",
    "help": "Ask me about school, sport, food or Python.",
    "school": "School helps us learn new things.",
    "teacher": "Teachers help us learn.",
    "student": "Students learn every day.",
    "exam": "Study well and you can do it.",
    "study": "Study a little every day.",
    "python": "Python is a programming language.",
    "computer": "A computer is a machine that works with data.",
    "internet": "The internet connects computers around the world.",
    "ai": "AI means artificial intelligence.",
    "sport": "Yes, I like football.",
    "football": "Football is a very popular sport.",
    "food": "I do not eat, but injera sounds good.",
    "coffee": "Ethiopia is famous for coffee.",
    "ethiopia": "Ethiopia is a beautiful country in East Africa.",
    "capital of ethiopia": "The capital of Ethiopia is Addis Ababa.",
    "music": "I like music.",
    "color": "My favorite color is blue.",
    "why": "Because I am a simple chatbot.",
    "joke": "Why was the computer cold? It left its Windows open.",
    "i am sad": "I am sorry. Talking to a friend or family member can help.",
    "i am happy": "I am happy for you!",
    "thank": "You are welcome.",
}


def speak(text):
    """Show the answer and say it aloud."""
    print("Bot:", text)
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()


def get_answer(message):
    """Find the first known word or phrase in the message."""
    words = message.lower().replace("?", "").replace("!", "").replace(".", "").replace(",", "")
    padded = f" {words} "
    # check longer phrases first
    for key in sorted(ANSWERS, key=len, reverse=True):
        if f" {key} " in padded or (key == "thank" and "thank" in words):
            return ANSWERS[key]
    return "Sorry, I do not understand."


def main():
    speak("Hello! I am your chatbot. Type bye to stop.")
    while True:
        message = input("You: ").strip()
        if message.lower() == "bye":
            speak("Goodbye!")
            break
        if message:
            speak(get_answer(message))


if __name__ == "__main__":
    main()
