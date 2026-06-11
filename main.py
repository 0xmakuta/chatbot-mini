# chatbot-mini — Minimal conversational AI framework
import re, collections, time

class ChatBotMini:
    RESPONSES = {
        r"hello|hi|hey": ["Hello! How can I help?", "Hi there!", "Hey!"],
        r"how are you": ["Im doing great!", "All systems running smoothly!"],
        r"what is (.+)": ["Let me look up {0} for you.", "Good question about {0}!"],
        r"help|assist": ["I can assist with questions and info. What do you need?", "Sure! Tell me more."],
        r"bye|goodbye|quit": ["Goodbye! Have a great day!", "See you later!"],
        r"thank|thanks": ["Youre welcome!", "Happy to help!"],
        r"funny|joke": ["Why do programmers prefer dark mode? Light attracts bugs!", "SQL walks into a bar, sees 2 tables, asks: Can I join?"],
    }

    def __init__(self):
        self.context = collections.deque(maxlen=10)

    def respond(self, text):
        self.context.append(text.lower())
        for pattern, replies in self.RESPONSES.items():
            match = re.search(pattern, text.lower())
            if match:
                reply = replies[len(self.context) % len(replies)]
                if match.groups(): reply = reply.replace("{0}", match.group(1))
                return reply
        return f"I heard: {text}. Could you rephrase?"

if __name__ == "__main__":
    bot = ChatBotMini()
    for msg in ["Hello!", "What is machine learning?", "Tell me a joke", "Thanks!", "Bye"]:
        print(f"User: {msg} -> Bot: {bot.respond(msg)}")
