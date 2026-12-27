from product import Product
from product_manager import ProductManager

manager = ProductManager()

product1 = Product("Gaming Laptop", 800, 5)
product2 = Product("Wireless Mouse", 25, 20)
product3 = Product("Mechanical Keyboard", 50, 10)

manager.add_product(product1)
manager.add_product(product2)
manager.add_product(product3)

print("Total Inventory Value:", manager.total_value())