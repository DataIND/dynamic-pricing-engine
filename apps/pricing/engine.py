from services.demand_service import demand_velocity
from services.margin_service import enforce_margin
from apps.inventory.models import Inventory
from apps.competitor.models import CompetitorPrice


class PricingEngine:

    def calculate(self, product):

        price = product.current_price

        velocity = demand_velocity(product.id)

        inventory = Inventory.objects.get(product=product)

        competitor = CompetitorPrice.objects.filter(
            product=product
        ).order_by("price").first()

        # Demand rule
        if velocity > 15:
            price *= 1.05

        if velocity < 5:
            price *= 0.92

        # Inventory rule
        if inventory.stock_quantity < 10:
            price *= 1.05

        if inventory.stock_quantity > 500:
            price *= 0.92

        # Competitor rule
        if competitor and competitor.price < price:
            price = competitor.price * 0.99

        # Margin protection
        price = enforce_margin(product, price)

        return round(price, 2)