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
