from datetime import timedelta
from django.utils import timezone
from apps.sales.models import Sale


def demand_velocity(product_id):

    week_ago = timezone.now() - timedelta(days=7)
    sales = Sale.objects.filter(
        product_id=product_id,
        sold_at__gte=week_ago
    )
    total = sum([s.quantity for s in sales])
    return total / 7