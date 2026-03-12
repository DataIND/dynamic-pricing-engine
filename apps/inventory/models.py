from django.db import models

# Create your models here.
from django.db import models
from apps.products.models import Product


class Inventory(models.Model):

    product = models.OneToOneField(Product, on_delete=models.CASCADE)
    stock_quantity = models.IntegerField()
    reserved_quantity = models.IntegerField(default=0)
    updated_at = models.DateTimeField(auto_now=True)