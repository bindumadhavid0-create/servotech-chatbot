import json
from django.http import JsonResponse
from .services import get_chatbot_response
from .models import ChatHistory


def chat_view(request):

    # Browser test
    if request.method == "GET":
        return JsonResponse({
            "message": "Servotech Chatbot API is running!"
        })

    # Chatbot request
    elif request.method == "POST":
        try:
            data = json.loads(request.body)

            user_message = data.get("message")

            if not user_message:
                return JsonResponse({
                    "error": "Message missing"
                }, status=400)

            bot_response = get_chatbot_response(user_message)

            ChatHistory.objects.create(
                user_message=user_message,
                bot_response=bot_response
            )

            return JsonResponse({
                "response": bot_response
            })

        except Exception as e:
            return JsonResponse({
                "error": str(e)
            }, status=500)

    else:
        return JsonResponse({
            "error": "Method not allowed"
        }, status=405)