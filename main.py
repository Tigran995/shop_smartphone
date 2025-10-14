from product import Product, Smartphone, LawnGrass
from category import Category, Order


def demonstrate_product_operations():
    """Demonstrate various product operations"""
    print("=== PRODUCT OPERATIONS ===")

    # Create products
    try:
        laptop = Product("Gaming Laptop", "High-performance gaming laptop", 75000.0, 3)
        phone = Smartphone("iPhone 15", "Premium smartphone", 100000.0, 5, 95, "15 Pro", 256, "Black")
        grass = LawnGrass("Premium Grass", "Quality lawn seeds", 1500.0, 20, "USA", "14 days", "Green")

        print("✅ Products created successfully")
        print(f"Laptop: {laptop}")
        print(f"Phone: {phone}")
        print(f"Grass: {grass}")

    except (ValueError, TypeError) as e:
        print(f"❌ Error creating products: {e}")
        return

    # Product operations
    print("\n--- Quantity Management ---")
    try:
        laptop.increase_quantity(2)
        print(f"✅ Increased laptop quantity: {laptop.quantity}")

        laptop.decrease_quantity(1)
        print(f"✅ Decreased laptop quantity: {laptop.quantity}")

        # This should fail
        laptop.decrease_quantity(10)
    except ValueError as e:
        print(f"❌ Expected error: {e}")

    print("\n--- Price Operations ---")
    try:
        print(f"Original price: {laptop.price}")
        laptop.apply_discount(10)  # 10% discount
        print(f"Price after 10% discount: {laptop.price}")

        # This should fail
        laptop.apply_discount(150)
    except ValueError as e:
        print(f"❌ Expected error: {e}")

    print("\n--- Product Addition ---")
    try:
        phone2 = Smartphone("Samsung S23", "Flagship", 80000.0, 2, 92, "S23", 128, "White")
        total_value = phone + phone2
        print(f"✅ Total smartphones value: {total_value} руб.")

        # This should fail (different types)
        invalid_total = phone + grass
    except TypeError as e:
        print(f"❌ Expected error: {e}")


def demonstrate_category_operations():
    """Demonstrate category operations with error handling"""
    print("\n=== CATEGORY OPERATIONS ===")

    try:
        # Create products
        products = [
            Smartphone("Budget Phone", "Affordable", 20000.0, 10, 85, "Model A", 64, "Black"),
            Smartphone("Flagship Phone", "Premium", 100000.0, 3, 98, "Model B", 512, "Silver"),
            Smartphone("Mid-range", "Balanced", 50000.0, 7, 92, "Model C", 256, "Blue")
        ]

        # Create category
        electronics = Category("Electronics", "Electronic devices category", products)
        print(f"✅ Category created: {electronics}")

        # Category operations
        print(f"Total products in category: {electronics.get_products_count()}")
        print(f"Total category value: {electronics.get_total_value()} руб.")

        # Find products
        found = electronics.find_product_by_name("flagship phone")
        print(f"Found products: {[p.name for p in found]}")

        # Price range search
        affordable = electronics.get_products_by_price_range(0, 30000)
        print(f"Affordable products: {[p.name for p in affordable]}")

    except (ValueError, TypeError) as e:
        print(f"❌ Error in category operations: {e}")


def demonstrate_error_handling():
    """Comprehensive error handling demonstration"""
    print("\n=== ERROR HANDLING DEMONSTRATION ===")

    # Invalid product creation
    print("--- Invalid Product Creation ---")
    try:
        invalid_product = Product("", "Description", 100.0, 5)  # Empty name
    except ValueError as e:
        print(f"✅ Caught error: {e}")

    try:
        invalid_product = Product("Test", "Desc", -100.0, 5)  # Negative price
    except ValueError as e:
        print(f"✅ Caught error: {e}")

    try:
        invalid_product = Smartphone("Phone", "Desc", 50000.0, 2, 150, "A", 128, "Black")  # Invalid performance
    except ValueError as e:
        print(f"✅ Caught error: {e}")

    # Invalid category operations
    print("\n--- Invalid Category Operations ---")
    try:
        category = Category("", "Description")  # Empty name
    except ValueError as e:
        print(f"✅ Caught error: {e}")

    try:
        category = Category("Test", "Desc")
        category.add_product("not a product")  # Wrong type
    except TypeError as e:
        print(f"✅ Caught error: {e}")

    # Invalid order operations
    print("\n--- Invalid Order Operations ---")
    try:
        product = Product("Test", "Desc", 100.0, 5)
        invalid_order = Order(product, 10)  # Not enough quantity
    except ValueError as e:
        print(f"✅ Caught error: {e}")

    try:
        invalid_order = Order(product, -2)  # Negative quantity
    except ValueError as e:
        print(f"✅ Caught error: {e}")


def demonstrate_order_operations():
    """Demonstrate order operations"""
    print("\n=== ORDER OPERATIONS ===")

    try:
        product = Product("MacBook Pro", "Apple laptop", 150000.0, 5)
        order = Order(product, 2)

        print(f"✅ Order created: {order}")
        print(f"Order total: {order.total_price} руб.")

        # Update order
        order.update_quantity(3)
        print(f"✅ Updated order: {order}")

        # Apply discount
        order.apply_discount(15)  # 15% discount
        print(f"✅ Order with 15% discount: {order}")

    except (ValueError, TypeError) as e:
        print(f"❌ Error in order operations: {e}")


if __name__ == '__main__':
    # Run all demonstrations
    demonstrate_product_operations()
    demonstrate_category_operations()
    demonstrate_error_handling()
    demonstrate_order_operations()

    # Original main.py code (simplified)
    print("\n" + "=" * 50)
    print("ORIGINAL MAIN.PY CODE")
    print("=" * 50)

    try:
        product1 = Product("Samsung Galaxy S23 Ultra", "256GB, Серый цвет, 200MP камера", 180000.0, 5)
        product2 = Product("Iphone 15", "512GB, Gray space", 210000.0, 8)
        product3 = Product("Xiaomi Redmi Note 11", "1024GB, Синий", 31000.0, 14)

        print(product1.name)
        print(product1.description)
        print(product1.price)
        print(product1.quantity)

        category1 = Category("Смартфоны",
                             "Смартфоны, как средство не только коммуникации, но и получения дополнительных функций для удобства жизни",
                             [product1, product2, product3])

        print(category1.name == "Смартфоны")
        print(category1.description)
        print(len(category1.products))
        print(category1.category_count)
        print(category1.product_count)

        product4 = Product("55\" QLED 4K", "Фоновая подсветка", 123000.0, 7)
        category2 = Category("Телевизоры",
                             "Современный телевизор, который позволяет наслаждаться просмотром, станет вашим другом и помощником",
                             [product4])

        print(category2.name)
        print(category2.description)
        print(len(category2.products))
        print(category2.products[0].name)

    except Exception as e:
        print(f"Error in original code: {e}")

        