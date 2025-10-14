"""
Basic usage examples for the online store system.
"""
from product import Product, Smartphone, LawnGrass
from category import Category, Order


def demonstrate_products():
    """Demonstrate product creation and usage"""
    print("=== PRODUCT DEMONSTRATION ===")

    # Create regular product
    laptop = Product("Gaming Laptop", "High-performance gaming laptop", 75000.0, 3)
    print(f"Created: {laptop}")

    # Create smartphone
    smartphone = Smartphone(
        "Samsung Galaxy S24",
        "Flagship smartphone",
        120000.0,
        5,
        98,
        "S24 Ultra",
        512,
        "Black"
    )
    print(f"Created: {smartphone}")

    # Create lawn grass
    grass = LawnGrass(
        "Premium Lawn Grass",
        "High-quality grass seeds",
        1500.0,
        20,
        "USA",
        "14 days",
        "Dark Green"
    )
    print(f"Created: {grass}")

    return laptop, smartphone, grass


def demonstrate_categories():
    """Demonstrate category usage"""
    print("\n=== CATEGORY DEMONSTRATION ===")

    # Create products
    phone1 = Smartphone("Phone A", "Desc", 50000.0, 3, 90, "A", 128, "Black")
    phone2 = Smartphone("Phone B", "Desc", 70000.0, 2, 95, "B", 256, "White")

    # Create category
    electronics = Category("Electronics", "Electronic devices and gadgets")

    # Add products to category
    electronics.add_product(phone1)
    electronics.add_product(phone2)

    print(f"Category: {electronics}")
    print("Products in category:")
    for product in electronics:
        print(f"  - {product}")

    return electronics


def demonstrate_orders():
    """Demonstrate order system"""
    print("\n=== ORDER DEMONSTRATION ===")

    # Create product
    tablet = Product("iPad Pro", "Apple tablet", 80000.0, 4)

    # Create orders
    order1 = Order(tablet, 2)  # Auto-calculated price
    order2 = Order(tablet, 1, 75000.0)  # Custom price (discount)

    print(f"Order 1: {order1}")
    print(f"Order 2: {order2}")

    return order1, order2


def demonstrate_abstraction():
    """Demonstrate abstract class usage"""
    print("\n=== ABSTRACTION DEMONSTRATION ===")

    products = [
        Product("Product A", "Description A", 1000.0, 5),
        Smartphone("Smartphone B", "Description B", 50000.0, 3, 92, "Model X", 256, "Blue"),
        LawnGrass("Grass C", "Description C", 800.0, 10, "Germany", "10 days", "Green")
    ]

    # All products work the same way thanks to BaseProduct
    for product in products:
        print(f"Product: {product.name}, Price: {product.price}, Quantity: {product.quantity}")


if __name__ == "__main__":
    # Run all demonstrations
    products = demonstrate_products()
    category = demonstrate_categories()
    orders = demonstrate_orders()
    demonstrate_abstraction()

    