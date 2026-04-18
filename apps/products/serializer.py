from rest_framework import serializers
from .models import Product


class ProductSerializer(serializers.ModelSerializer):

    class Meta:
        model = Product
        fields = [
            "id",
            "name",
            "cost",
            "current_price",
            "min_margin_percent",
            "created_at",
        ]