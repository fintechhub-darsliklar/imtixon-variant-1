from django.db import models
from users.models import User
# Create your models here.
class Delivery(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    wallet = models.PositiveIntegerField(default=0)
    orders_count = models.IntegerField(default=0)
    working_status = models.BooleanField(default=True)
    
    def __str__(self):
        return self.user.username
    
    
    
    
class DeliveryWalletLOG(models.Model):
    class Type(models.TextChoices):
        CASH = 'cash', 'Naxd pul'
        CART = 'cart', 'Plastik karta'
        BOTH = 'both', 'both'
    delivery = models.ForeignKey(Delivery, on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    amount_cash = models.IntegerField(default=0)
    amount_card = models.IntegerField(default=0)
    is_take = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    
    