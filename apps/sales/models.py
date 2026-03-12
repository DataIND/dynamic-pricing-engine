from django.db import models

# Create your models here.
from django.db import models
from apps.products.models import Product


class Sale(models.Model):

    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.IntegerField()
    sold_at = models.DateTimeField(auto_now_add=True)