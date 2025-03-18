from django.db import models
from django.contrib.auth.models import User

class Auction(models.Model):
    domain = models.CharField(max_length=255, unique=True)
    bids = models.IntegerField(default=0)
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    traffic = models.IntegerField(default=0)
    age = models.IntegerField(default=0)
    estimated_value = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)

    def __str__(self):
        return self.domain

class Bid(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    auction = models.ForeignKey(Auction, on_delete=models.CASCADE)
    bid_amount = models.DecimalField(max_digits=10, decimal_places=2)
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.bid_amount} on {self.auction.domain}"

class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    godaddy_customer_id = models.CharField(max_length=50, unique=True)
    
    def __str__(self):
        return self.user.username
