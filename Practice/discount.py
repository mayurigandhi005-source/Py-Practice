def get_discount(price):
    if price >=500:
        return price - (price*0.10)
    return price - (price*0.05)