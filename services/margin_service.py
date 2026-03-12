def enforce_margin(product, price):

    minimum_price = product.cost + (
        product.cost * product.min_margin_percent / 100
    )

    return max(price, minimum_price)