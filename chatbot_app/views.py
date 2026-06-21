from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .company_data import company_info
import json


def index(request):
    return render(request, "index.html")


def chatbot_response(message):
    message = message.lower().strip()

    greetings = {
        "hi": "Hi! Welcome to Servotech. How can I help you today?",
        "hello": "Hello! How can I assist you?",
        "hey": "Hey! Nice to meet you.",
        "how are you": "I'm doing great! Thanks for asking.",
        "thanks": "You're welcome!",
        "thank you": "Happy to help!",
        "bye": "Goodbye! Have a nice day."
    }

    for key, value in greetings.items():
        if key in message:
            return value

    for key, value in company_info.items():
        if key in message:
            return value

    return "Sorry, I don't understand that."


@csrf_exempt
def chat(request):
    if request.method == "POST":
        data = json.loads(request.body)
        message = data.get("message", "")
        response = chatbot_response(message)
        return JsonResponse({"response": response})

    return JsonResponse({"response": "Invalid request"})