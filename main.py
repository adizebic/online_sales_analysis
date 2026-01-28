from product import Product
from product_manager import ProductManager

manager = ProductManager()

p1 = Product("Laptop", 1200, 7)
p2 = Product("Telefon", 800, 11)
p3 = Product("Miš", 25, 57)

manager.add_product(p1)
manager.add_product(p2)
manager.add_product(p3)

