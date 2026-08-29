# Task 1: Rule-Based Chatbot

## 📌 Overview
This project is part of my AI Internship tasks. It's a **rule-based chatbot**
built in Python that uses pattern matching (regular expressions) and conditional
logic to respond to user input — without any machine learning involved.
It also integrates two free live APIs to fetch real-time weather and location data.

## 🎯 Objective
- Build a chatbot using predefined rules
- Use if-else / pattern matching to detect user intent
- Handle common queries: greetings, help, small talk
- Extend the bot with live data: current date, time, weather, and location
- Add a custom festival calendar lookup feature
- Run a simple console-based conversation loop

## 🛠️ Tech Stack
- Python 3
- `re` module — regex pattern matching
- `datetime` module — current date & time
- `requests` module — API calls for live weather & location
- **Open-Meteo API** — free, no-key weather data
- **ipinfo.io** — free IP-based location lookup

## ⚙️ How It Works
1. The chatbot stores a list of **rules** — each rule is a regex pattern
   paired with a response (static or dynamic).
2. User input is converted to lowercase and checked against each pattern
   using `re.search()`.
3. If a pattern matches:
   - Static rules return a random response from a predefined list.
   - Dynamic rules trigger a function call, e.g.:
     - `TIME_CAPTURE` → returns current system time
     - `DATE_CAPTURE` → returns current system date
     - `WEATHER_CAPTURE` → calls Open-Meteo API for Guntur's live weather
     - `LOCATION_CAPTURE` → calls ipinfo.io to detect approximate location
     - `FESTIVAL_CAPTURE` → looks up a date in a festival dictionary
4. If no rule matches, a fallback response is shown.
5. The conversation loop continues until the user types "bye", "exit", or "quit".

## 📦 Requirements
Install the one external library needed before running:
```bash
pip install requests
```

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

You: date
Buddy: Today's date is August 28, 2026.

You: weather
Buddy: The current weather in Guntur is 32.0°C with wind speed of 9.1 km/h.

You: my location
Buddy: Based on your network, you seem to be near Guntur, Andhra Pradesh, IN.

You: festival on 14 september
Buddy: On 14 September, we celebrate Ganesh Chaturthi!

You: what festival on 5-sep
Buddy: On 05 September, we celebrate Teachers' Day!

You: bye
Buddy: Goodbye! Have a great day!
