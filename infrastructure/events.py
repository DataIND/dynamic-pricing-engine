from celery import shared_task
from apps.products.models import Product
from .engine import PricingEngine


@shared_task
def recalculate_price(product_id):

    product = Product.objects.get(id=product_id)
    engine = PricingEngine()
    new_price = engine.calculate(product)
    product.current_price = new_price
    product.save()