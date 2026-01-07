from django.db import models
from users.models import User

# Create your models here.

class Seller(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=50)
    address = models.CharField(max_length=255)
    longitude = models.CharField(max_length=255, blank=True, null=True)
    latitude = models.CharField(max_length=255, blank=True, null=True)
    wallet = models.PositiveIntegerField(default=0)
    total_get_products_count = models.PositiveIntegerField(default=0)
    stock = models.PositiveIntegerField(default=0)
    
    def __str__(self):
        return f"{self.name}, | {self.user.username}"
    
    
class SellerWalletLog(models.Model):
    seller = models.ForeignKey(Seller, on_delete=models.SET_NULL, null=True)
    amount = models.IntegerField(default=0)
    is_take = models.BooleanField(default=False)
    
    def __str__(self):
        return f"{self.seller.name} | {self.amount}"


class Category(models.Model):
    parent = models.ForeignKey("self", on_delete=models.CASCADE)
    name = models.CharField(max_length=255)
    is_active = models.BooleanField(default=True)
    image = models.ImageField(upload_to='category/', blank=True, null=True)
    
    def __str__(self):
        return f"{self.name}"


class Product(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    seller = models.ForeignKey(Seller, on_delete=models.CASCADE)
    name = models.CharField(max_length=255)
    stock_in_warehouse = models.IntegerField(default=0)
    selling_price = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    input_price = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    is_combo = models.BooleanField(default=False)
    
    def __str__(self):
        return f"{self.name}"
    

class ComboProducts(models.Model):
    parent_combo = models.ForeignKey("self", on_delete=models.CASCADE)
    product = models.ManyToManyField(Product, blank=True)
    amount =models.SmallIntegerField(default=0)

    def __str__(self):
        return f"{self.product.name}"
    




