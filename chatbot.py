"""
Rule-Based Chatbot
A simple chatbot that uses pattern matching (regex) and if-else logic
to respond to user queries like greetings, help requests, and small talk.
"""

import re
import random
from datetime import datetime

class RuleBasedChatbot:
    def __init__(self, name="Chatbot"):
        self.name = name
        self.user_name = None

        # Rules: each rule is a (pattern, list_of_possible_responses)
        self.rules = [
            (r'\b(hi|hello|hey|good morning|good evening)\b',
             ["Hello! How can I help you today?",
              "Hi there! What can I do for you?",
              "Hey! Nice to see you."]),

            (r'\bmy name is (\w+)', "NAME_CAPTURE"),

            (r'\bwhat is your name\b|\bwho are you\b',
             [f"I'm {self.name}, your friendly rule-based chatbot!"]),

            (r'\bhow are you\b',
             ["I'm just a program, but I'm doing great! How about you?",
              "Running smoothly! Thanks for asking."]),

            (r'\bhelp\b',
             ["I can chat about greetings, tell you the time/date, "
              "or just talk. Try asking: 'what time is it', "
              "'what can you do', or just say hi!"]),

            (r'\bwhat can you do\b|\byour (features|capabilities)\b',
             ["I can respond to greetings, tell the date/time, "
              "remember your name, and handle basic small talk."]),

            (r'\btime\b',
             "TIME_CAPTURE"),

            (r'\bdate\b',
             "DATE_CAPTURE"),

            (r'\b(bye|goodbye|exit|quit|see you)\b',
             ["Goodbye! Have a great day!",
              "See you soon! Take care."]),

            (r'\bthank(s| you)\b',
             ["You're welcome!", "Happy to help!", "Anytime!"]),

            (r'\b(sad|unhappy|depressed|upset)\b',
             ["I'm sorry to hear that. I hope things get better soon.",
              "That sounds tough. Do you want to talk about it?"]),

            (r'\b(happy|great|good|excellent|awesome)\b',
             ["That's wonderful to hear!",
              "Glad things are going well!"]),
        ]

        # Fallback responses when no rule matches
        self.fallback_responses = [
            "I'm not sure I understand. Could you rephrase that?",
            "Sorry, I didn't get that. Try typing 'help' to see what I can do.",
            "Hmm, I don't have an answer for that yet."
        ]

    def get_response(self, user_input):
        text = user_input.lower().strip()

        for pattern, response in self.rules:
            match = re.search(pattern, text)
            if match:
                # Special dynamic responses
                if response == "NAME_CAPTURE":
                    self.user_name = match.group(1).capitalize()
                    return f"Nice to meet you, {self.user_name}!"

                if response == "TIME_CAPTURE":
                    now = datetime.now().strftime("%I:%M %p")
                    return f"The current time is {now}."

                if response == "DATE_CAPTURE":
                    today = datetime.now().strftime("%B %d, %Y")
                    return f"Today's date is {today}."

                # Normal rule: pick a random response from the list
                return random.choice(response)

        # No rule matched -> fallback
        return random.choice(self.fallback_responses)

    def start_chat(self):
        print(f"{self.name}: Hi! I'm {self.name}. Type 'bye' to exit.\n")

        while True:
            user_input = input("You: ")

            if not user_input.strip():
                continue

            response = self.get_response(user_input)
            print(f"{self.name}: {response}")

            if re.search(r'\b(bye|goodbye|exit|quit)\b', user_input.lower()):
                break


if __name__ == "__main__":
    bot = RuleBasedChatbot(name="Buddy")
    bot.start_chat()
