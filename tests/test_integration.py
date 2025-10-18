import pytest
from product import Product, Smartphone, LawnGrass
from category import Category


class TestIntegration:
    def test_product_category_integration(self):
        """Интеграционный тест продуктов и категорий"""
        # Создаем продукты
        phone1 = Smartphone("iPhone 15", "Good phone", 100000.0, 3, 95, "15 Pro", 256, "Black")
        phone2 = Smartphone("Samsung S23", "Good phone", 80000.0, 5, 92, "S23 Ultra", 512, "White")
        grass = LawnGrass("Elite Grass", "Good grass", 500.0, 10, "Russia", "7 days", "Green")

        # Создаем категории
        phones_category = Category("Smartphones", "Mobile phones")
        garden_category = Category("Garden", "Garden products")

        # Добавляем продукты в категории
        phones_category.add_product(phone1)
        phones_category.add_product(phone2)
        garden_category.add_product(grass)

        # Проверяем категории
        assert str(phones_category) == "Smartphones, количество продуктов: 8 шт."
        assert str(garden_category) == "Garden, количество продуктов: 10 шт."

        # Проверяем сложение продуктов
        phones_total = phone1 + phone2
        assert phones_total == (100000.0 * 3) + (80000.0 * 5)

        # Проверяем итерацию
        phone_names = [product.name for product in phones_category]
        assert phone_names == ["iPhone 15", "Samsung S23"]

    def test_mixed_operations(self):
        """Тест смешанных операций"""
        product1 = Product("Product1", "Desc", 100.0, 2)
        product2 = Product("Product2", "Desc", 200.0, 3)

        category = Category("Test Category", "Description", [product1, product2])

        # Проверяем строковое представление
        assert str(product1) == "Product1, 100.0 руб. Остаток: 2 шт."
        assert str(category) == "Test Category, количество продуктов: 5 шт."

        # Проверяем сложение
        total_value = product1 + product2
        assert total_value == (100.0 * 2) + (200.0 * 3)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])

