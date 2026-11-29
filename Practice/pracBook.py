import discount
from datetime import date
import time
import threading
class InvalidPriceError(Exception):
    pass
class Book:     
    def __init__(self,book_id,title):
        self.book_id = book_id
        self.title = title

    def display(self):
        print("book id",self.book_id)
        print("title",self.title)

b1=Book(1,'python')
b1.display()

class setprice:
    def __init__ (self):
        self.price = 0
    def get_price(self):
        return self.price
    def set_price (self,price):
        if price <0:
            raise InvalidPriceError("price cannot be nigative")
        self.price=price

    def calculate_discount(self):
        return discount.get_discount(self.price)

s2=setprice()
try:
    s2.set_price(600)
    print("price",s2.get_price())
    print("discount",s2.calculate_discount())
    s2.set_price(300)
except InvalidPriceError as e:
    print("error",e)        

class library:
    def __init__(self):
        self.books=[]
    def add_books(self,book):
        self.books.append(book)

lib = library()
lib.add_books(b1)
print("discount",len(lib.books))         

issue_date = date.today()
print("issue date",issue_date)

class bdiscount:
    def get_discount(self,price):
        return discount.get_discount(price)
class mdiscount(bdiscount):
    def get_discount(self, price):
          if price > 1000:
              return price-(price*0.20)
          return discount.get_discount(price)

md=mdiscount()
mg=("price",md.get_discount(1200))

def slip():
    print("sleep in process")
    time.sleep(3)
    print("sleep ready")

t=threading.Thread(target=slip)
t.start()
t.join()