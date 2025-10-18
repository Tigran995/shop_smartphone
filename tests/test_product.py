import pytest
from product import Product, Smartphone, LawnGrass


class TestProduct:
    def test_product_creation(self):
        """Тест создания продукта"""
        product = Product("Test Product", "Test Description", 100.0, 5)
        assert product.name == "Test Product"
        assert product.description == "Test Description"
        assert product.price == 100.0
        assert product.quantity == 5

    def test_product_str(self):
        """Тест строкового представления продукта"""
        product = Product("Test Product", "Description", 100.0, 5)
        expected = "Test Product, 100.0 руб. Остаток: 5 шт."
        assert str(product) == expected

    def test_product_addition(self):
        """Тест сложения двух продуктов"""
        product1 = Product("Product1", "Desc1", 100.0, 2)  # 100 * 2 = 200
        product2 = Product("Product2", "Desc2", 200.0, 3)  # 200 * 3 = 600
        result = product1 + product2
        assert result == 800

    def test_product_addition_different_types(self):
        """Тест сложения продукта с неправильным типом"""
        product = Product("Product", "Desc", 100.0, 2)
        with pytest.raises(TypeError, match="Можно складывать только объекты Product"):
            product + "not a product"

    def test_price_getter(self):
        """Тест геттера цены"""
        product = Product("Test", "Desc", 150.0, 3)
        assert product.price == 150.0

    def test_price_setter_valid(self):
        """Тест сеттера цены с валидным значением"""
        product = Product("Test", "Desc", 100.0, 3)
        product.price = 200.0
        assert product.price == 200.0

    def test_price_setter_invalid(self):
        """Тест сеттера цены с невалидным значением"""
        product = Product("Test", "Desc", 100.0, 3)
        product.price = -50.0  # Должно игнорироваться
        assert product.price == 100.0  # Цена не изменилась

    def test_show_info(self):
        """Тест метода show_info"""
        product = Product("Test Product", "Description", 150.0, 4)
        expected = "Test Product - 150.0 руб. (Осталось: 4)"
        assert product.show_info() == expected


class TestSmartphone:
    def test_smartphone_creation(self):
        """Тест создания смартфона"""
        smartphone = Smartphone(
            "iPhone 15", "Good phone", 100000.0, 5,
            95, "15 Pro", 256, "Black"
        )
        assert smartphone.name == "iPhone 15"
        assert smartphone.price == 100000.0
        assert smartphone.efficiency == 95
        assert smartphone.model == "15 Pro"
        assert smartphone.memory == 256
        assert smartphone.color == "Black"

    def test_smartphone_str(self):
        """Тест строкового представления смартфона"""
        smartphone = Smartphone(
            "iPhone 15", "Good phone", 100000.0, 3,
            95, "15 Pro", 256, "Black"
        )
        expected = "iPhone 15, 100000.0 руб. Остаток: 3 шт."
        assert str(smartphone) == expected

    def test_smartphone_addition(self):
        """Тест сложения двух смартфонов"""
        phone1 = Smartphone("Phone1", "Desc", 50000.0, 2, 90, "A", 128, "Black")
        phone2 = Smartphone("Phone2", "Desc", 70000.0, 3, 95, "B", 256, "White")
        result = phone1 + phone2
        assert result == (50000.0 * 2) + (70000.0 * 3)

    def test_smartphone_addition_different_types(self):
        """Тест сложения смартфона с другим типом"""
        smartphone = Smartphone("Phone", "Desc", 50000.0, 2, 90, "A", 128, "Black")
        product = Product("Product", "Desc", 100.0, 5)

        with pytest.raises(TypeError, match="Можно складывать только объекты Smartphone"):
            smartphone + product

    def test_smartphone_show_info(self):
        """Тест метода show_info для смартфона"""
        smartphone = Smartphone(
            "iPhone 15", "Good phone", 100000.0, 3,
            95, "15 Pro", 256, "Black"
        )
        info = smartphone.show_info()
        assert "iPhone 15" in info
        assert "100000.0" in info
        assert "15 Pro" in info
        assert "256" in info


class TestLawnGrass:
    def test_lawn_grass_creation(self):
        """Тест создания газонной травы"""
        grass = LawnGrass(
            "Elite Grass", "Good grass", 500.0, 10,
            "Russia", "7 days", "Green"
        )
        assert grass.name == "Elite Grass"
        assert grass.price == 500.0
        assert grass.country == "Russia"
        assert grass.germination_period == "7 days"
        assert grass.color == "Green"

    def test_lawn_grass_str(self):
        """Тест строкового представления газонной травы"""
        grass = LawnGrass(
            "Elite Grass", "Good grass", 500.0, 10,
            "Russia", "7 days", "Green"
        )
        expected = "Elite Grass, 500.0 руб. Остаток: 10 шт."
        assert str(grass) == expected

    def test_lawn_grass_addition(self):
        """Тест сложения двух видов травы"""
        grass1 = LawnGrass("Grass1", "Desc", 300.0, 5, "RU", "7d", "Green")
        grass2 = LawnGrass("Grass2", "Desc", 400.0, 3, "DE", "5d", "Dark Green")
        result = grass1 + grass2
        assert result == (300.0 * 5) + (400.0 * 3)

    def test_lawn_grass_addition_different_types(self):
        """Тест сложения травы с другим типом"""
        grass = LawnGrass("Grass", "Desc", 300.0, 5, "RU", "7d", "Green")
        product = Product("Product", "Desc", 100.0, 5)

        with pytest.raises(TypeError, match="Можно складывать только объекты LawnGrass"):
            grass + product

    def test_lawn_grass_show_info(self):
        """Тест метода show_info для газонной травы"""
        grass = LawnGrass(
            "Elite Grass", "Good grass", 500.0, 10,
            "Russia", "7 days", "Green"
        )
        info = grass.show_info()
        assert "Elite Grass" in info
        assert "500.0" in info
        assert "Russia" in info
        assert "7 days" in info


if __name__ == "__main__":
    pytest.main([__file__, "-v"])

    