from django.db import models

# Create your models here.
from django.db import models
from apps.products.models import Product


class CompetitorPrice(models.Model):

    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    competitor_name = models.CharField(max_length=200)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    fetched_at = models.DateTimeField(auto_now_add=True)