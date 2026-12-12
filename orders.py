"""Total the lines of an order. Prices are in cents."""


def order_total(lines):
    return sum(
        line["price"] * line["quantity"] - line.get("discount_percent", 0)
        for line in lines
    )
