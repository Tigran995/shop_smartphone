import pytest
from shop_smartphone.main import Product, Category


class TestProduct:
    """Тесты для класса Product"""

    def test_product_creation(self):
        """Тест создания товара с корректными данными"""
        product = Product("Test Product", "Test Description", 1000.0, 10)

        assert product.name == "Test Product"
        assert product.description == "Test Description"
        assert product.price == 1000.0  # Используем геттер
        assert product.quantity == 10

    def test_price_getter(self):
        """Тест геттера цены"""
        product = Product("Test", "Test", 1500.0, 5)
        assert product.price == 1500.0

    def test_price_setter_positive(self):
        """Тест установки корректной цены через сеттер"""
        product = Product("Test", "Test", 1000.0, 10)
        product.price = 1500.0  # Используем сеттер

        assert product.price == 1500.0

    def test_price_setter_negative(self, capsys):
        """Тест установки отрицательной цены"""
        product = Product("Test", "Test", 1000.0, 10)
        product.price = -100.0

        # Проверяем что цена не изменилась
        assert product.price == 1000.0

        # Проверяем вывод сообщения об ошибке
        captured = capsys.readouterr()
        assert "Цена не должна быть нулевая или отрицательная" in captured.out

    def test_price_setter_zero(self, capsys):
        """Тест установки нулевой цены"""
        product = Product("Test", "Test", 1000.0, 10)
        product.price = 0

        # Проверяем что цена не изменилась
        assert product.price == 1000.0

        # Проверяем вывод сообщения об ошибке
        captured = capsys.readouterr()
        assert "Цена не должна быть нулевая или отрицательная" in captured.out

    def test_new_product_class_method(self):
        """Тест класс-метода создания товара"""
        product_data = {
            "name": "New Product",
            "description": "New Description",
            "price": 2000.0,
            "quantity": 5
        }
        product = Product.new_product(product_data)

        assert isinstance(product, Product)
        assert product.name == "New Product"
        assert product.description == "New Description"
        assert product.price == 2000.0
        assert product.quantity == 5

    def test_str_representation(self):
        """Тест строкового представления товара"""
        product = Product("Test Product", "Test Description", 1000.0, 10)
        expected = "Test Product, 1000.0 руб. Остаток: 10 шт."
        assert str(product) == expected


class TestCategory:
    """Тесты для класса Category"""

    def test_category_creation(self):
        """Тест создания категории с товарами"""
        product = Product("Test Product", "Test Description", 1000.0, 10)
        category = Category("Test Category", "Test Description", [product])

        assert category.name == "Test Category"
        assert category.description == "Test Description"
        assert category.product_count == 1

    def test_private_products_attribute(self):
        """Тест что атрибут products приватный"""
        product = Product("Test", "Test", 1000.0, 10)
        category = Category("Test Category", "Test Description", [product])

        # Проверяем что нельзя напрямую получить доступ к __products
        with pytest.raises(AttributeError):
            _ = category.__products

    def test_add_product(self):
        """Тест добавления товара в категорию"""
        product1 = Product("Product 1", "Desc 1", 1000.0, 10)
        product2 = Product("Product 2", "Desc 2", 2000.0, 5)

        category = Category("Test Category", "Test Description", [product1])
        initial_count = category.product_count
        initial_total = Category.total_unique_products

        category.add_product(product2)

        assert category.product_count == initial_count + 1
        assert Category.total_unique_products == initial_total + 1

    def test_products_getter_format(self):
        """Тест форматированного вывода товаров через геттер"""
        product = Product("Test Product", "Test Description", 1000.0, 10)
        category = Category("Test Category", "Test Description", [product])

        products_string = category.products

        assert "Test Product" in products_string
        assert "1000.0" in products_string
        assert "10" in products_string
        assert "руб." in products_string
        assert "Остаток:" in products_string

    def test_product_count(self):
        """Тест геттера количества товаров"""
        product1 = Product("Product 1", "Desc 1", 1000.0, 10)
        product2 = Product("Product 2", "Desc 2", 2000.0, 5)

        category = Category("Test Category", "Test Description", [product1, product2])

        assert category.product_count == 2

    def test_total_counters(self):
        """Тест счетчиков категорий и товаров"""
        # Сохраняем初始值
        initial_categories = Category.total_categories
        initial_products = Category.total_unique_products

        product1 = Product("Product 1", "Desc 1", 1000.0, 10)
        product2 = Product("Product 2", "Desc 2", 2000.0, 5)

        category = Category("Test Category", "Test Description", [product1, product2])

        assert Category.total_categories == initial_categories + 1
        assert Category.total_unique_products == initial_products + 2

    def test_str_representation(self):
        """Тест строкового представления категории"""
        product = Product("Test Product", "Test Description", 1000.0, 10)
        category = Category("Test Category", "Test Description", [product])

        expected = "Test Category, количество продуктов: 1"
        assert str(category) == expected


def test_integration():
    """Интеграционный тест работы классов вместе"""
    # Создаем товары
    product1 = Product("Phone", "Smartphone", 50000.0, 3)
    product2 = Product("Tablet", "Tablet PC", 30000.0, 5)

    # Создаем категорию
    category = Category("Electronics", "Electronic devices", [product1])

    # Проверяем начальное состояние
    assert category.product_count == 1
    assert "Phone" in category.products
    assert "50000.0" in category.products

    # Добавляем второй товар
    category.add_product(product2)
    assert category.product_count == 2
    assert "Tablet" in category.products
    assert "30000.0" in category.products

    # Меняем цену товара
    product1.price = 45000.0
    assert product1.price == 45000.0

    # Пытаемся установить невалидную цену
    product2.price = -100
    assert product2.price == 30000.0  # Цена не должна измениться

