from django.db import models
from django.contrib.auth.models import AbstractUser

class CustomUser(AbstractUser):
    phone_number = models.CharField(max_length=11, blank=True, null=True)
    is_employee = models.BooleanField(default=False)
    def __str__(self):
        return self.username

class Product(models.Model):
    name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10,decimal_places=2)
    tozih = models.TextField()
    tedad = models.IntegerField()

    def __str__(self):
        return self.name
    