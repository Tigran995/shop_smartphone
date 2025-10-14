import pytest
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from product import Product, Smartphone, LawnGrass
from category import Category


class TestProduct:
    def test_product_creation(self):
        product = Product("Test Product", "Test Description", 100.0, 5)
        assert product.name == "Test Product"
        assert product.description == "Test Description"
        assert product.price == 100.0
        assert product.quantity == 5

    def test_product_addition_same_type(self):
        product1 = Product("Product1", "Desc1", 100.0, 2)
        product2 = Product("Product2", "Desc2", 200.0, 3)
        result = product1 + product2
        assert result == 800


class TestCategory:
    def test_category_creation(self):
        category = Category("Electronics", "Electronic devices")
        assert category.name == "Electronics"
        assert category.description == "Electronic devices"
        assert category.products == []


# Запуск всех тестов
if __name__ == "__main__":
    pytest.main([__file__, "-v"])

