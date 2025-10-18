from product import Product, Smartphone, LawnGrass
from category import Category, Order

# Create products (automatically logs creation)
laptop = Product("Gaming Laptop", "High-performance", 75000.0, 3)
phone = Smartphone("iPhone 15", "Premium", 100000.0, 5, 95, "15 Pro", 256, "Black")

# Create category and add products
electronics = Category("Electronics", "Electronic devices")
electronics.add_product(laptop)
electronics.add_product(phone)

# Create orders
order = Order(phone, 2)  # Order 2 phones
print(order)  # Output: Заказ: iPhone 15, Количество: 2, Итого: 200000.0 руб.

# Iterate through category
for product in electronics:
    print(f"Product: {product.name}")


