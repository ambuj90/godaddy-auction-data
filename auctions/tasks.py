from channels.layers import get_channel_layer
from asgiref.sync import async_to_sync
from background_task import background

@background(schedule=10)  # ✅ Run every 10 seconds
def send_periodic_updates():
    """Send WebSocket updates periodically."""
    channel_layer = get_channel_layer()

    async_to_sync(channel_layer.group_send)(
        "auction_updates",
        {"type": "send_auction_data", "message": "🔥 Scheduled WebSocket update!"}
    )
