from django.urls import path
from .consumers import AuctionConsumer

websocket_urlpatterns = [
    path("ws/live_auctions/", AuctionConsumer.as_asgi()),
]
