import os
from channels.routing import ProtocolTypeRouter, URLRouter
from django.core.asgi import get_asgi_application
from django.urls import path

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'chat_project.settings')

# Loads Django apps; must run before importing anything that uses models.
django_asgi_app = get_asgi_application()

from chat.consumers import ChatConsumer, PresenceConsumer  # noqa: E402
from chat.middleware import JwtAuthMiddleware  # noqa: E402

application = ProtocolTypeRouter({
    "http": django_asgi_app,
    "websocket": JwtAuthMiddleware(
        URLRouter([
            path("ws/presence/", PresenceConsumer.as_asgi()),
            path("ws/chat/<int:room_id>/", ChatConsumer.as_asgi()),
        ])
    ),
})
