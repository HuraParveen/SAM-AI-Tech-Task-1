# Task 1: Rule-Based Chatbot

## 📌 Overview
This project is part of my AI Internship tasks. It's a simple **rule-based chatbot**
built in Python that uses pattern matching (regular expressions) and conditional
logic to respond to user input — without any machine learning involved.

## 🎯 Objective
- Build a chatbot using predefined rules
- Use if-else / pattern matching to detect user intent
- Handle common queries: greetings, help, small talk, date & time
- Run a simple console-based conversation loop

## 🛠️ Tech Stack
- Python 3
- `re` module (regex pattern matching)
- `datetime` module (for time/date responses)

## ⚙️ How It Works
1. The chatbot stores a list of **rules** — each rule is a regex pattern
   paired with one or more possible responses.
2. When the user types a message, it's converted to lowercase and checked
   against each pattern using `re.search()`.
3. If a pattern matches, a response is selected (some responses are dynamic,
   like fetching the current time/date or remembering the user's name).
4. If no rule matches, a fallback response is shown.
5. The conversation loop continues until the user types "bye", "exit", or "quit".

## ▶️ How to Run
```bash
python chatbot.py
```

## 💬 Sample Conversation

Buddy: Hi! I'm Buddy. Type 'bye' to exit.

You: hello
Buddy: Hi there! What can I do for you?

You: my name is Alex
Buddy: Nice to meet you, Alex!

You: what time is it
Buddy: The current time is 03:45 PM.

You: help
Buddy: I can chat about greetings, tell you the time/date, or just talk...

You: bye
Buddy: Goodbye! Have a great day!
