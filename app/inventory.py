def add_stock(stock, item, qty):
    stock[item] = stock.get(item, 0) + qty
    return stock


def remove_stock(stock, item, qty):
    if stock.get(item, 0) < qty:
        raise ValueError(f"Insufficient stock for {item}")
    stock[item] -= qty
    return stock


def low_stock(stock, threshold):
    return [item for item, qty in stock.items() if qty < threshold]


