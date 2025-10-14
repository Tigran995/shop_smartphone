import pytest
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from product import BaseProduct, Product, Smartphone, LawnGrass
from category import BaseEntity, Category, Order


class TestBaseProduct:
    def test_base_product_is_abstract(self):
        """Test that BaseProduct cannot be instantiated"""
        with pytest.raises(TypeError):
            BaseProduct("Test", "Desc", 100.0, 5)

    def test_product_inherits_from_base_product(self):
        """Test that Product inherits from BaseProduct"""
        product = Product("Test", "Desc", 100.0, 5)
        assert isinstance(product, BaseProduct)

    def test_smartphone_inherits_from_base_product(self):
        """Test that Smartphone inherits from BaseProduct"""
        smartphone = Smartphone("Phone", "Desc", 50000.0, 3, 90, "A", 128, "Black")
        assert isinstance(smartphone, BaseProduct)

    def test_lawn_grass_inherits_from_base_product(self):
        """Test that LawnGrass inherits from BaseProduct"""
        grass = LawnGrass("Grass", "Desc", 500.0, 10, "Russia", "7 days", "Green")
        assert isinstance(grass, BaseProduct)


class TestLoggingMixin:
    def test_logging_on_creation(self, capsys):
        """Test that objects log their creation"""
        product = Product("Test Product", "Description", 100.0, 5)
        captured = capsys.readouterr()
        assert "Created Product object:" in captured.out
        assert "Product('Test Product'" in captured.out


class TestBaseEntity:
    def test_base_entity_is_abstract(self):
        """Test that BaseEntity cannot be instantiated"""
        with pytest.raises(TypeError):
            BaseEntity("Test", "Description")

    def test_category_inherits_from_base_entity(self):
        """Test that Category inherits from BaseEntity"""
        category = Category("Test Category", "Description")
        assert isinstance(category, BaseEntity)

    def test_order_inherits_from_base_entity(self):
        """Test that Order inherits from BaseEntity"""
        product = Product("Test Product", "Desc", 100.0, 5)
        order = Order(product, 2)
        assert isinstance(order, BaseEntity)


class TestOrder:
    def test_order_creation(self):
        """Test Order creation"""
        product = Product("Test Product", "Desc", 100.0, 5)
        order = Order(product, 2)

        assert order.product == product
        assert order.quantity == 2
        assert order.total_price == 200.0

    def test_order_with_custom_price(self):
        """Test Order with custom total price"""
        product = Product("Test Product", "Desc", 100.0, 5)
        order = Order(product, 2, 150.0)  # Custom price

        assert order.total_price == 150.0

    def test_order_str(self):
        """Test Order string representation"""
        product = Product("Test Product", "Desc", 100.0, 5)
        order = Order(product, 2)

        expected = "Заказ: Test Product, Количество: 2, Итого: 200.0 руб."
        assert str(order) == expected

    def test_order_repr(self):
        """Test Order representation"""
        product = Product("Test Product", "Desc", 100.0, 5)
        order = Order(product, 2)

        repr_str = repr(order)
        assert "Order(" in repr_str
        assert "Test Product" in repr_str

