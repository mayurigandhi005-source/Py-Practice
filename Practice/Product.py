import time
import threading
import asyncio
class product:
    def __init__ (self,prod_id,name,price):
        self.prod_id = prod_id
        self.name = name
        self.price = price

    def display(self):
        print("product id", self.prod_id)
        print("name",self.name)
        print("price",self.price)

p1=product(101,"powder",230)
p1.display()    

class InvalidProductError(Exception):
    pass

class setprice:
    def __init__(self):
        self.price = 0

    def get_price(self):
        return self.price

    def set_price(self,price):
        if price <0:
            raise InvalidProductError("price cannot be negative")
        self.price=price
p2=setprice()
try:
    p2.set_price(30)
    print("price",p2.get_price())
    p2.set_price(-2)
except InvalidProductError as e:
    print("error",e)  

class Order:
    def __init__(self):
        self.items =[]

    def add_items(self,item):
        self.items.append(item)   

ord=Order()
ord.add_items(p1)
print("items:",len(ord.items))      

def generate_bill():
    print("bill generating started")
    time.sleep(3)
    print("generated")

t=threading.Thread(target=generate_bill)
t.start()
t.join()  

async def notify():
    print("Sending ")
    await asyncio.sleep(2)
    print("sent")
asyncio.run(notify())


         