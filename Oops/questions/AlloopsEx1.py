from abc import ABC, abstractmethod


class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    @property
    def price(self):
        return self.__price

    @price.setter
    def price(self, value):
        if value <= 0:
            raise ValueError("Price must be greater than zero")
        self.__price = value

    def __str__(self):
        return f"{self.name} - ₹{self.price}"


class User(ABC):
    def __init__(self, username, password):
        self.username = username
        self.__password = password

    @abstractmethod
    def get_role(self):
        pass



class Seller(User):
    def get_role(self):
        return "Seller"

    def add_product(self, name, price):
        return Product(name, price)


class Cart:
    def __init__(self):
        self.__products = []

    def __add__(self, product):
        self.__products.append(product)
        return self

    def __sub__(self, product):
        if product in self.__products:
            self.__products.remove(product)
        return self

    def total(self):
        return sum(product.price for product in self.__products)

    def show(self):
        for product in self.__products:
            print(product)


class Buyer(User):
    def __init__(self, username, password):
        super().__init__(username, password)
        self.cart = Cart()  # Composition

    def get_role(self):
        return "Buyer"

    def checkout(self):
        print(f"{self.username} is checking out.")
        print("Total amount: ₹", self.cart.total())


class Order:
    def __init__(self, buyer):
        self.buyer = buyer

    def place_order(self):
        self.buyer.checkout()


# Create seller and products
seller = Seller("seller1", "secret123")
product1 = seller.add_product("Laptop", 50000)
product2 = seller.add_product("Mouse", 1000)
# # Create buyer and cart
buyer = Buyer("buyer1", "pass123")

# Operator overloading: + adds, - removes
buyer.cart = buyer.cart + product1
buyer.cart = buyer.cart + product2
buyer.cart = buyer.cart - product2
buyer.cart = buyer.cart + product2

# Display products
buyer.cart.show()
#
# # Order and polymorphism
order = Order(buyer)
order.place_order()
#
print(seller.get_role())
print(buyer.get_role())