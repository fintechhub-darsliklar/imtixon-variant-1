from django.db import models
from users.models import User
from seller.models import Product
# Create your models here.

class Tags(models.Model):
    name=models.CharField(max_length=255)
    
    def __str__(self):
        return self.name
    
class LeadStatus(models.Model):
    name=models.CharField(max_length=255)
    status_id=models.CharField(max_length=255)
    def __str__(self):
        return self.name
    
    
class Client(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    order_count=models.CharField(max_length=233)
    returns_products_count=models.CharField(max_length=233)
    tags=models.ManyToManyField(Tags)
    lead_id=models.CharField(max_length=233)
    lead_status=models.ForeignKey(LeadStatus,on_delete=models.CASCADE)
    trek_number=models.CharField(max_length=233)
    costom_number=models.CharField(max_length=233)
    from_where=models.CharField(max_length=233)
    
    def __str__(self):
        return f"{self.user.username} "
    
    

class Favorite(models.Model):
    client = models.ForeignKey(Client, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    
    def __str__(self):
        return self.client.user.username
    
    
class Cart(models.Models):
    client = models.ForeignKey(Client, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.IntegerField(default=0)
    price = models.IntegerField(default=0)
    
    def __str__(self):
        return self.client.user.username
    
    