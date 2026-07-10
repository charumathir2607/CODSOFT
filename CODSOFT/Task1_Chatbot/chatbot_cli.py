import re

def get_response(user_input):
    user_input = user_input.lower().strip()

    if re.search(r'\b(hi|hello|hey|hola|greetings)\b', user_input):
        return "Hey there! How can I help you with your AI journey today?"

    elif re.search(r'\b(how are you|how\'s it going|how do you do)\b', user_input):
        return "I'm doing great, just processing some data! How are you doing?"

    elif re.search(r'\b(what is your name|who are you|your name)\b', user_input):
        return "I am a simple rule-based AI chatbot built for the CodSoft internship!"

    elif re.search(r'\b(codsoft|internship|tasks|projects)\b', user_input):
        return "CodSoft internship is a best platform for beginners to upgrade their skills. You've got this!"

    elif re.search(r'\b(help|can you do|features)\b', user_input):
        return "I can chat with you, answer basic questions about your internship, and say goodbye. Try asking my name!"

    elif re.search(r'\b(bye|goodbye|exit|quit|see you)\b', user_input):
        return "Goodbye! Good luck with your coding!"

    else:
        return "I'm not sure I understood that. I'm still learning! Could you try phrasing it differently?"


print("=" * 50)
print("CodSoft AI Chatbot (CLI Version)")
print("Type 'bye' to exit")
print("=" * 50)

print("\nBot: Hello! I'm your CodSoft AI companion. How can I assist you today?\n")

while True:
    user_input = input("You: ")

    response = get_response(user_input)

    print("Bot:", response)

    if re.search(r'\b(bye|goodbye|exit|quit|see you)\b', user_input.lower()):
        break