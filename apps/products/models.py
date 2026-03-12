from django.db import models

# Create your models here.

from django.db import models


class Product(models.Model):

    name = models.CharField(max_length=255)
    cost = models.DecimalField(max_digits=10, decimal_places=2)
    current_price = models.DecimalField(max_digits=10, decimal_places=2)
    min_margin_percent = models.FloatField()
    created_at = models.DateTimeField(auto_now_add=True)