import re
import sys
import tkinter as tk
from tkinter import scrolledtext

def get_response(user_input):
    user_input = user_input.lower().strip()

    if re.search(r'\b(hi|hello|hey|hola|greetings)\b', user_input):
        return "Hey there! How can I help you with your AI journey today?"
    elif re.search(r'\b(how are you|how\'s it going|how do you do)\b', user_input):
        return "I'm doing great, just processing some data! How are you doing?"
    elif re.search(r'\b(what is your name|who are you|your name)\b', user_input):
        return "I am a simple rule-based AI chatbot built for the CodSoft internship!"
    elif re.search(r'\b(codsoft|internship|tasks|projects)\b', user_input):
        return "CodSoft internship is a best platform for beginners to upgrade their skills. You've got this"
    elif re.search(r'\b(bye|goodbye|exit|quit|see you)\b', user_input):
        return "Goodbye! Good luck with your coding!"
    elif re.search(r'\b(help|can you do|features)\b', user_input):
        return "I can chat with you, answer basic questions about your internship, and say goodbye. Try asking my name!"
    else:
        return "I'm not sure I understood that. I'm still learning! Could you try phrasing it differently?"

class ChatbotGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("CodSoft AI Chatbot")
        self.root.geometry("450x600")
        self.root.configure(bg="#1e1e2e") 

        header = tk.Frame(self.root, bg="#313244", height=60)
        header.pack(fill=tk.X)
        
        header_label = tk.Label(header, text="🤖 AI Assistant", font=("Arial", 14, "bold"), fg="#cdd6f4", bg="#313244", pady=15)
        header_label.pack()

        self.chat_display = scrolledtext.ScrolledText(self.root, wrap=tk.WORD, font=("Arial", 11), bg="#1e1e2e", fg="#cdd6f4", bd=0, highlightthickness=0)
        self.chat_display.pack(fill=tk.BOTH, expand=True, padx=15, pady=15)
        self.chat_display.config(state=tk.DISABLED) 

        input_frame = tk.Frame(self.root, bg="#1e1e2e")
        input_frame.pack(fill=tk.X, side=tk.BOTTOM, padx=15, pady=15)

        self.entry_field = tk.Entry(input_frame, font=("Arial", 12), bg="#313244", fg="#cdd6f4", bd=0, highlightthickness=1, highlightbackground="#45475a", highlightcolor="#89b4fa", insertbackground="white")
        self.entry_field.pack(fill=tk.X, side=tk.LEFT, expand=True, ipady=8, padx=(0, 10))
        self.entry_field.bind("<Return>", self.handle_send) 

        send_button = tk.Button(input_frame, text="Send", font=("Arial", 11, "bold"), bg="#89b4fa", fg="#11111b", activebackground="#b4befe", bd=0, cursor="hand2", command=self.handle_send, width=8, height=1)
        send_button.pack(side=tk.RIGHT)

        self.display_message("Bot: Hello! I'm your CodSoft AI companion. How can I assist you today?\n")

    def handle_send(self, event=None):
        user_text = self.entry_field.get().strip()
        
        if not user_text:
            return

        self.entry_field.delete(0, tk.END)
        self.display_message(f"You: {user_text}\n")

        bot_response = get_response(user_text)
        self.root.after(400, lambda: self.display_message(f"Bot: {bot_response}\n\n"))

    def display_message(self, message):
        self.chat_display.config(state=tk.NORMAL)
        self.chat_display.insert(tk.END, message)
        self.chat_display.config(state=tk.DISABLED)
        self.chat_display.see(tk.END) 

if __name__ == "__main__":
    root = tk.Tk()
    app = ChatbotGUI(root)
    root.mainloop()