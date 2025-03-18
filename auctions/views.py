# from django.shortcuts import render, redirect
# from django.http import JsonResponse
# import requests
# import os
# from .models import Auction
# from channels.layers import get_channel_layer
# import asyncio
# from asgiref.sync import async_to_sync

# # ✅ Set API credentials (ensure they are in environment variables)
# GODADDY_API_KEY = os.getenv("eo1k7SwVWsNY_4NzonWa2FiAZj9v8Ptqtdp")
# GODADDY_API_SECRET = os.getenv("NXvRmdhUT6SkLWsJQsUmcq")

# def auction_list(request):
#     """Render the auctions page."""
#     auctions = Auction.objects.all()
#     return render(request, "auctions/auction_list.html", {"auctions": auctions})

# def place_bid(request):
#     """Handles bid placement via GoDaddy API."""
#     if request.method == "POST":
#         domain = request.POST.get("domain")
#         bid_amount = float(request.POST.get("bid_amount"))

#         url = "https://api.godaddy.com/v1/customers/aftermarket/listings/bids"
#         headers = {
#             "Authorization": f"sso-key {GODADDY_API_KEY}:{GODADDY_API_SECRET}",
#             "Content-Type": "application/json",
#         }
#         data = {"bid": {"domain": domain, "bidAmount": bid_amount}}

#         response = requests.post(url, headers=headers, json=data)

#         if response.status_code == 200:
#             return JsonResponse({"message": "Bid placed successfully!"}, status=200)
#         else:
#             return JsonResponse({"error": response.json()}, status=response.status_code)

#     return JsonResponse({"error": "Invalid request"}, status=400)

# def send_websocket_update(request):
#     """Trigger a WebSocket message when this view is accessed."""
#     channel_layer = get_channel_layer()

#     async_to_sync(channel_layer.group_send)(
#         "auction_updates",
#         {"type": "send_auction_data", "message": "🔥 Live update from Django view!"}
#     )

#     return JsonResponse({"status": "Message sent via WebSocket"})



from django.shortcuts import render
from django.http import JsonResponse
import requests
import os
from .models import Auction
from channels.layers import get_channel_layer
from asgiref.sync import async_to_sync

def auction_list(request):
    """Render the auctions page."""
    auctions = Auction.objects.all()
    return render(request, "auctions/auction_list.html", {"auctions": auctions})

def send_websocket_update(request):
    """Trigger a WebSocket message when this view is accessed."""
    channel_layer = get_channel_layer()

    async_to_sync(channel_layer.group_send)(
        "auction_updates",
        {"type": "send_auction_data", "message": "🔥 Live update from Django view!"}
    )

    return JsonResponse({"status": "Message sent via WebSocket"})
