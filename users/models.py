from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.

class User(AbstractUser):
    class Role(models.TextChoices):
        SUPER_ADMIN = 's_admin', "Super Admin"
        ADMIN = 'admin', 'Admin'
        DELIVERY = 'delivery', "Kuriyer"
        MERCHANT = 'merchant', 'Sotuvchi'
        CLIENT = 'client', 'Mijoz'
    
    phone_number = models.CharField(max_length=20, blank=True, null=True)
    role = models.CharField(max_length=20, choices=Role.choices, default=Role.CLIENT)
    address = models.CharField(max_length=255, blank=True, null=True)
    telegram_id = models.CharField(max_length=20,blank=True, null=True)
    step = models.CharField(max_length=20,blank=True, null=True)
    language = models.CharField(max_length=10, default="uz")
    
    def __str__(self):
        return f"{self.first_name} | {self.last_name}"
    
    
    