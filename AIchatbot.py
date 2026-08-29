"""
Rule-Based Chatbot (Extended)
A chatbot using pattern matching (regex) and if-else logic to respond to:
- Greetings & basic small talk
- Current time & date
- Live weather (Guntur)
- Current location (auto-detected via IP)
- Upcoming festival dates (India, 2026)
"""

import re
import random
import requests
from datetime import datetime

class RuleBasedChatbot:
    def __init__(self, name="Chatbot", city="Guntur"):
        self.name = name
        self.city = city
        self.user_name = None

        # Festival calendar: format "DD-MM" -> festival name
        self.festivals = {
            "28-08": "Raksha Bandhan",
            "04-09": "Janmashtami",
            "05-09": "Teachers' Day",
            "14-09": "Ganesh Chaturthi",
        }

        # Static rules: (pattern, list_of_possible_responses)
        self.rules = [
            (r'\b(hi|hello|hey|good morning|good evening)\b',
             ["Hello! How can I help you today?",
              "Hi there! What can I do for you?",
              "Hey! Nice to see you."]),

            (r'\bmy name is (\w+)', "NAME_CAPTURE"),

            (r'\bwhat is your name\b|\bwho are you\b',
             [f"I'm {self.name}, your friendly rule-based chatbot!"]),

            (r'\bhow are you\b',
             ["I'm just a program, but I'm doing great! How about you?"]),

            (r'\bhelp\b|\bwhat can you do\b',
             ["I can: greet you, tell the current time/date, "
              "tell the weather in Guntur, tell your current location, "
              "and tell you about upcoming festivals. "
              "Try: 'weather', 'my location', or 'festival on 14-september'."]),

            (r'\btime\b', "TIME_CAPTURE"),

            (r'\bdate\b', "DATE_CAPTURE"),

            (r'\bweather\b', "WEATHER_CAPTURE"),

            (r'\b(my location|where am i|current location)\b', "LOCATION_CAPTURE"),

            (r'\bfestival\b.*?(\d{1,2})[-\s](?:st|nd|rd|th)?\s*'
             r'(jan(?:uary)?|feb(?:ruary)?|mar(?:ch)?|apr(?:il)?|may|jun(?:e)?|'
             r'jul(?:y)?|aug(?:ust)?|sep(?:t|tember)?|oct(?:ober)?|nov(?:ember)?|dec(?:ember)?)',
             "FESTIVAL_CAPTURE"),

            (r'\b(bye|goodbye|exit|quit|see you)\b',
             ["Goodbye! Have a great day!", "See you soon! Take care."]),

            (r'\bthank(s| you)\b',
             ["You're welcome!", "Happy to help!"]),
        ]

        self.fallback_responses = [
            "I'm not sure I understand. Type 'help' to see what I can do.",
            "Sorry, I didn't get that. Try asking about weather, festivals, or your location."
        ]

        # Map month names/abbreviations to month number
        self.month_map = {
            "jan": "01", "january": "01", "feb": "02", "february": "02",
            "mar": "03", "march": "03", "apr": "04", "april": "04",
            "may": "05", "jun": "06", "june": "06", "jul": "07", "july": "07",
            "aug": "08", "august": "08", "sep": "09", "sept": "09", "september": "09",
            "oct": "10", "october": "10", "nov": "11", "november": "11",
            "dec": "12", "december": "12"
        }

    # ---------- Live data helpers ----------

    def get_weather(self):
        """Fetch live weather for Guntur using Open-Meteo (no API key needed)."""
        try:
            # Guntur coordinates
            lat, lon = 16.3067, 80.4365
            url = (f"https://api.open-meteo.com/v1/forecast?"
                   f"latitude={lat}&longitude={lon}&current_weather=true")
            response = requests.get(url, timeout=5)
            data = response.json()
            weather = data["current_weather"]
            temp = weather["temperature"]
            wind = weather["windspeed"]
            return (f"The current weather in {self.city} is {temp}°C "
                    f"with wind speed of {wind} km/h.")
        except Exception:
            return "Sorry, I couldn't fetch the weather right now. Check your internet connection."

    def get_location(self):
        """Fetch approximate current location using IP-based geolocation."""
        try:
            response = requests.get("https://ipinfo.io/json", timeout=5)
            data = response.json()
            city = data.get("city", "Unknown")
            region = data.get("region", "")
            country = data.get("country", "")
            return f"Based on your network, you seem to be near {city}, {region}, {country}."
        except Exception:
            return "Sorry, I couldn't detect your location right now."

    def get_festival(self, day, month_text):
        month_num = self.month_map.get(month_text.lower())
        if not month_num:
            return "I couldn't understand that month. Try like '14 september'."
        key = f"{int(day):02d}-{month_num}"
        if key in self.festivals:
            return f"On {day} {month_text.capitalize()}, we celebrate {self.festivals[key]}!"
        return f"I don't have a festival listed for {day} {month_text.capitalize()} in my calendar."

    # ---------- Main response logic ----------

    def get_response(self, user_input):
        text = user_input.lower().strip()

        for pattern, response in self.rules:
            match = re.search(pattern, text)
            if match:
                if response == "NAME_CAPTURE":
                    self.user_name = match.group(1).capitalize()
                    return f"Nice to meet you, {self.user_name}!"

                if response == "TIME_CAPTURE":
                    now = datetime.now().strftime("%I:%M %p")
                    return f"The current time is {now}."

                if response == "DATE_CAPTURE":
                    today = datetime.now().strftime("%B %d, %Y")
                    return f"Today's date is {today}."

                if response == "WEATHER_CAPTURE":
                    return self.get_weather()

                if response == "LOCATION_CAPTURE":
                    return self.get_location()

                if response == "FESTIVAL_CAPTURE":
                    day, month_text = match.group(1), match.group(2)
                    return self.get_festival(day, month_text)

                return random.choice(response)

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
    bot = RuleBasedChatbot(name="Buddy", city="Guntur")
    bot.start_chat()
