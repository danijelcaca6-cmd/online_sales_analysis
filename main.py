from product import Product
from product_manager import ProductManager

manager = ProductManager()

product1 = Product("Laptop", 800, 5)
product2 = Product("Mouse", 25, 20)
product3 = Product("Keyboard", 50, 10)

manager.add_product(product1)
manager.add_product(product2)
manager.add_product(product3)

print("Available Products:")
manager.display_products()

print("Total Inventory Value:", manager.total_value())