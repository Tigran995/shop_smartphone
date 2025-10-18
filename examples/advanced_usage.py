"""
Advanced usage examples showing complex scenarios.
"""
from product import Product, Smartphone
from category import Category, Order


def demonstrate_product_addition():
    """Demonstrate product addition with type checking"""
    print("=== PRODUCT ADDITION ===")

    phone1 = Smartphone("Phone A", "Desc", 50000.0, 2, 90, "A", 128, "Black")
    phone2 = Smartphone("Phone B", "Desc", 70000.0, 3, 95, "B", 256, "White")

    # Valid addition (same types)
    try:
        total_value = phone1 + phone2
        print(f"Total value of phones: {total_value} руб.")
    except TypeError as e:
        print(f"Error: {e}")

    # Invalid addition (different types)
    regular_product = Product("Product", "Desc", 1000.0, 5)
    try:
        invalid_total = phone1 + regular_product
    except TypeError as e:
        print(f"Expected error: {e}")


def demonstrate_category_operations():
    """Demonstrate category operations"""
    print("\n=== CATEGORY OPERATIONS ===")

    # Create category with multiple products
    phones = [
        Smartphone("Budget Phone", "Affordable", 20000.0, 10, 85, "C", 64, "Black"),
        Smartphone("Flagship Phone", "Premium", 100000.0, 3, 98, "D", 512, "Silver"),
        Smartphone("Mid-range Phone", "Balanced", 50000.0, 7, 92, "E", 256, "Blue")
    ]

    phone_category = Category("Smartphones", "Mobile phones category", phones)

    print(f"Category: {phone_category}")
    print(f"Number of products: {phone_category.get_products_count()}")
    print(f"Total quantity: {sum(p.quantity for p in phone_category.products)}")

    # Demonstrate iteration
    print("\nProducts in category:")
    for i, product in enumerate(phone_category, 1):
        print(f"  {i}. {product}")


def demonstrate_error_handling():
    """Demonstrate proper error handling"""
    print("\n=== ERROR HANDLING ===")

    category = Category("Test Category", "For testing")

    # Try to add non-product object
    try:
        category.add_product("not a product")
    except TypeError as e:
        print(f"Properly caught error: {e}")

    # Try to set invalid price
    product = Product("Test Product", "Desc", 100.0, 5)
    try:
        product.price = -50.0
    except ValueError as e:
        print(f"Properly caught price error: {e}")


if __name__ == "__main__":
    demonstrate_product_addition()
    demonstrate_category_operations()
    demonstrate_error_handling()

