import os
from django.core.asgi import get_asgi_application
from channels.routing import ProtocolTypeRouter, URLRouter
from channels.auth import AuthMiddlewareStack
from django.urls import path
from questions_app.consumers import QuestionConsumer

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'liveproject.settings')

# Define the WebSocket URL patterns here or in a separate routing.py
websocket_urlpatterns = [
    path('ws/questions/', QuestionConsumer.as_asgi()),
]

application = ProtocolTypeRouter({
    "http": get_asgi_application(),
    "websocket": AuthMiddlewareStack(
        URLRouter(websocket_urlpatterns)
    ),
})