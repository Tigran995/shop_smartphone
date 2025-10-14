import pytest
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from product import Product, Smartphone, LawnGrass
from category import Category, Order


class TestErrorHandling:
    def test_invalid_product_creation(self):
        """Test product creation with invalid inputs"""
        with pytest.raises(ValueError):
            Product("", "Description", 100.0, 5)  # Empty name

        with pytest.raises(ValueError):
            Product("Test", "Desc", -100.0, 5)  # Negative price

        with pytest.raises(ValueError):
            Product("Test", "Desc", 100.0, -2)  # Negative quantity

    def test_invalid_smartphone_creation(self):
        """Test smartphone creation with invalid inputs"""
        with pytest.raises(ValueError):
            Smartphone("Phone", "Desc", 50000.0, 2, 150, "A", 128, "Black")  # Invalid performance

        with pytest.raises(ValueError):
            Smartphone("Phone", "Desc", 50000.0, 2, 90, "", 128, "Black")  # Empty model

    def test_invalid_price_assignment(self):
        """Test invalid price assignment"""
        product = Product("Test", "Desc", 100.0, 5)

        with pytest.raises(ValueError):
            product.price = -50.0

        with pytest.raises(TypeError):
            product.price = "invalid"

    def test_invalid_product_addition(self):
        """Test addition of different product types"""
        phone = Smartphone("Phone", "Desc", 50000.0, 2, 90, "A", 128, "Black")
        grass = LawnGrass("Grass", "Desc", 500.0, 10, "USA", "10 days", "Green")

        with pytest.raises(TypeError):
            phone + grass

    def test_invalid_category_operations(self):
        """Test invalid category operations"""
        with pytest.raises(ValueError):
            Category("", "Description")  # Empty name

        category = Category("Test", "Description")

        with pytest.raises(TypeError):
            category.add_product("not a product")

    def test_invalid_order_creation(self):
        """Test invalid order creation"""
        product = Product("Test", "Desc", 100.0, 5)

        with pytest.raises(ValueError):
            Order(product, 10)  # Not enough quantity

        with pytest.raises(ValueError):
            Order(product, -2)  # Negative quantity


class TestProductOperations:
    def test_quantity_operations(self):
        """Test quantity increase/decrease operations"""
        product = Product("Test", "Desc", 100.0, 5)

        product.increase_quantity(3)
        assert product.quantity == 8

        product.decrease_quantity(2)
        assert product.quantity == 6

        with pytest.raises(ValueError):
            product.decrease_quantity(10)  # Not enough quantity

    def test_discount_operations(self):
        """Test discount operations"""
        product = Product("Test", "Desc", 100.0, 5)

        product.apply_discount(20)  # 20% discount
        assert product.price == 80.0

        with pytest.raises(ValueError):
            product.apply_discount(150)  # Invalid discount

    def test_category_search_operations(self):
        """Test category search operations"""
        products = [
            Product("Product A", "Desc", 100.0, 5),
            Product("Product B", "Desc", 200.0, 3),
            Product("Product C", "Desc", 300.0, 2)
        ]

        category = Category("Test", "Description", products)

        # Find by name
        found = category.find_product_by_name("product b")
        assert len(found) == 1
        assert found[0].name == "Product B"

        # Price range search
        affordable = category.get_products_by_price_range(0, 150)
        assert len(affordable) == 1
        assert affordable[0].name == "Product A"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])

