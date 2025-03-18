from django.urls import path
from .views import auction_list, send_websocket_update  # ✅ Ensure correct import

urlpatterns = [
    path("", auction_list, name="auction_list"),
    path("send_update/", send_websocket_update, name="send_update"),
]
