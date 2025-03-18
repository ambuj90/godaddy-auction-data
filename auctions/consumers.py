# import json
# from channels.generic.websocket import AsyncWebsocketConsumer
# from channels.layers import get_channel_layer

# class AuctionConsumer(AsyncWebsocketConsumer):
#     async def connect(self):
#         """Handles a new WebSocket connection."""
#         await self.accept()
#         self.room_name = "auction_updates"
#         await self.channel_layer.group_add(self.room_name, self.channel_name)
#         print("✅ WebSocket Connected!")

#     async def disconnect(self, close_code):
#         """Handles WebSocket disconnection."""
#         await self.channel_layer.group_discard(self.room_name, self.channel_name)
#         print(f"⚠️ WebSocket Disconnected! Code: {close_code}")

#     async def receive(self, text_data):
#         """Handles incoming WebSocket messages."""
#         data = json.loads(text_data)
#         message = data.get("message", "No message received")

#         # ✅ Broadcast message to all clients
#         await self.channel_layer.group_send(
#             self.room_name,
#             {"type": "send_auction_data", "message": message}
#         )

#     async def send_auction_data(self, event):
#         """Send auction data to frontend."""
#         message = event["message"]
#         await self.send(text_data=json.dumps({"response": message}))


# # ✅ Utility Function for Sending WebSocket Updates (Use in Views or Shell)
# async def send_test_update():
#     """Send a test WebSocket message manually."""
#     channel_layer = get_channel_layer()
#     await channel_layer.group_send(
#         "auction_updates",
#         {"type": "send_auction_data", "message": "🚀 Live auction data update!"}
#     )


import json
from channels.generic.websocket import AsyncWebsocketConsumer

class AuctionConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        """Handles a new WebSocket connection."""
        await self.accept()
        self.room_name = "auction_updates"
        await self.channel_layer.group_add(self.room_name, self.channel_name)
        print("✅ WebSocket Connected!")

    async def disconnect(self, close_code):
        """Handles WebSocket disconnection."""
        await self.channel_layer.group_discard(self.room_name, self.channel_name)
        print(f"⚠️ WebSocket Disconnected! Code: {close_code}")

    async def receive(self, text_data):
        """Handles incoming WebSocket messages."""
        data = json.loads(text_data)
        message = data.get("message", "No message received")

        # ✅ Broadcast message to all clients
        await self.channel_layer.group_send(
            self.room_name,
            {"type": "send_auction_data", "message": message}
        )

    async def send_auction_data(self, event):
        """Send auction data to frontend."""
        message = event["message"]
        print(f"🔄 Sending Message to WebSocket Clients: {message}")  # Debugging
        await self.send(text_data=json.dumps({"response": message}))

