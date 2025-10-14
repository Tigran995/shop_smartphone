import pytest
from category import Category, CategoryIterator
from product import Product, Smartphone, LawnGrass


class TestCategory:
    def test_category_creation(self):
        """Тест создания категории"""
        category = Category("Electronics", "Electronic devices")
        assert category.name == "Electronics"
        assert category.description == "Electronic devices"
        assert category.products == []

    def test_category_creation_with_products(self):
        """Тест создания категории с продуктами"""
        products = [
            Product("Product1", "Desc1", 100.0, 2),
            Product("Product2", "Desc2", 200.0, 3)
        ]
        category = Category("Test Category", "Description", products)
        assert category.name == "Test Category"
        assert len(category.products) == 2

    def test_category_str(self):
        """Тест строкового представления категории"""
        products = [
            Product("Product1", "Desc1", 100.0, 2),
            Product("Product2", "Desc2", 200.0, 3)
        ]
        category = Category("Test Category", "Description", products)
        expected = "Test Category, количество продуктов: 5 шт."
        assert str(category) == expected

    def test_category_str_empty(self):
        """Тест строкового представления пустой категории"""
        category = Category("Empty Category", "No products")
        expected = "Empty Category, количество продуктов: 0 шт."
        assert str(category) == expected

    def test_add_product(self):
        """Тест добавления продукта в категорию"""
        category = Category("Test Category", "Description")
        product = Product("Test Product", "Desc", 100.0, 5)

        result = category.add_product(product)
        assert result == "Товар Test Product добавлен в категорию Test Category"
        assert len(category.products) == 1
        assert category.products[0] == product

    def test_add_duplicate_product(self):
        """Тест добавления дублирующегося продукта"""
        category = Category("Test Category", "Description")
        product = Product("Test Product", "Desc", 100.0, 5)

        category.add_product(product)
        result = category.add_product(product)

        assert result == "Товар уже есть в категории"
        assert len(category.products) == 1

    def test_add_invalid_product(self):
        """Тест добавления невалидного объекта в категорию"""
        category = Category("Test Category", "Description")
        result = category.add_product("not a product")

        assert result == "Ошибка: можно добавлять только товары"
        assert len(category.products) == 0

    def test_show_products(self):
        """Тест метода show_products"""
        products = [
            Product("Product1", "Desc1", 100.0, 2),
            Product("Product2", "Desc2", 200.0, 3)
        ]
        category = Category("Test Category", "Description", products)

        result = category.show_products()
        assert "Товары в категории 'Test Category':" in result
        assert "Product1, 100.0 руб. Остаток: 2 шт." in result
        assert "Product2, 200.0 руб. Остаток: 3 шт." in result

    def test_show_products_empty(self):
        """Тест метода show_products для пустой категории"""
        category = Category("Empty Category", "No products")
        result = category.show_products()
        assert result == "В категории нет товаров"

    def test_get_products_count(self):
        """Тест метода get_products_count"""
        products = [
            Product("Product1", "Desc1", 100.0, 2),
            Product("Product2", "Desc2", 200.0, 3),
            Product("Product3", "Desc3", 300.0, 1)
        ]
        category = Category("Test Category", "Description", products)
        assert category.get_products_count() == 3

    def test_get_products_count_empty(self):
        """Тест метода get_products_count для пустой категории"""
        category = Category("Empty Category", "No products")
        assert category.get_products_count() == 0


class TestCategoryIterator:
    def test_iterator_creation(self):
        """Тест создания итератора"""
        products = [
            Product("Product1", "Desc1", 100.0, 2),
            Product("Product2", "Desc2", 200.0, 3)
        ]
        iterator = CategoryIterator(products)
        assert iterator.products == products
        assert iterator.index == 0

    def test_iterator_iteration(self):
        """Тест итерации по продуктам"""
        products = [
            Product("Product1", "Desc1", 100.0, 2),
            Product("Product2", "Desc2", 200.0, 3)
        ]
        iterator = CategoryIterator(products)

        # Преобразуем итератор в список
        result_products = list(iterator)
        assert len(result_products) == 2
        assert result_products[0].name == "Product1"
        assert result_products[1].name == "Product2"

    def test_iterator_empty(self):
        """Тест итератора с пустым списком"""
        iterator = CategoryIterator([])
        result_products = list(iterator)
        assert len(result_products) == 0

    def test_category_iteration(self):
        """Тест итерации по категории"""
        products = [
            Product("Product1", "Desc1", 100.0, 2),
            Product("Product2", "Desc2", 200.0, 3)
        ]
        category = Category("Test Category", "Description", products)

        # Используем цикл for для категории
        product_names = [product.name for product in category]
        assert product_names == ["Product1", "Product2"]

    def test_multiple_iterations(self):
        """Тест множественных итераций по одной категории"""
        products = [
            Product("Product1", "Desc1", 100.0, 2),
            Product("Product2", "Desc2", 200.0, 3)
        ]
        category = Category("Test Category", "Description", products)

        # Первая итерация
        first_iteration = [product.name for product in category]
        # Вторая итерация (должна работать с начала)
        second_iteration = [product.name for product in category]

        assert first_iteration == ["Product1", "Product2"]
        assert second_iteration == ["Product1", "Product2"]


if __name__ == "__main__":
    pytest.main([__file__, "-v"])

