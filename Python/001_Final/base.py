# Type "pip install sklearn" into the terminal
import json
import random
import joblib
from datetime import datetime
import requests


model = joblib.load("./intents.pkl")

with open("./intents.json") as file:
    data = json.load(file)["intents"]

def get_response(tag):
    response = []
    for intent in data:
        if intent["tag"] == tag:
            responses = intent
            break
        response = random.choice(responses["responses"])
        return response
    print("welcome to the CB bot")

last_tag = None

while True:
    user_input = input("You: ")

    if user_input == "exit":
        print("Goodbye")
        break

predicted_tag = model.predict([user_input])[0]

if predicted_tag == "more":
        predicted_tag = last_tag

    output_responses = get_response(predicted_tag)
    last_tag = predicted_tag

    print("Chatbot: " + output_response)