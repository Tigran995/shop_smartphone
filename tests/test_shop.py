# ПРОСТЫЕ ТЕСТЫ БЕЗ Pytest - используем обычные assert

from shop_smartphone.product import Product, Smartphone, LawnGrass
from shop_smartphone.category import Category


def test_product_creation():
    """Тест создания обычного товара"""
    print("Тест 1: Создание обычного товара")
    product = Product("Тестовый товар", "Описание товара", 1000, 10)
    assert product.name == "Тестовый товар"
    assert product.price == 1000
    assert product.quantity == 10
    print("✓ Товар создан успешно")


def test_smartphone_creation():
    """Тест создания смартфона"""
    print("Тест 2: Создание смартфона")
    smartphone = Smartphone("Тестовый телефон", "Описание", 50000, 5, 90, "Модель X", 128, "черный")
    assert smartphone.name == "Тестовый телефон"
    assert smartphone.model == "Модель X"
    assert smartphone.memory == 128
    print("✓ Смартфон создан успешно")


def test_lawn_grass_creation():
    """Тест создания газонной травы"""
    print("Тест 3: Создание газонной травы")
    grass = LawnGrass("Тестовая трава", "Описание", 300, 20, "Россия", "7 дней", "зеленый")
    assert grass.name == "Тестовая трава"
    assert grass.country == "Россия"
    assert grass.germination_period == "7 дней"
    print("✓ Газонная трава создана успешно")


def test_correct_addition():
    """Тест правильного сложения товаров"""
    print("Тест 4: Правильное сложение товаров")

    smartphone1 = Smartphone("Phone1", "Desc", 10000, 3, 85, "M1", 64, "black")
    smartphone2 = Smartphone("Phone2", "Desc", 20000, 2, 90, "M2", 128, "white")

    total_phones = smartphone1.add_smartphone(smartphone2)
    expected_total = (10000 * 3) + (20000 * 2)
    assert total_phones == expected_total
    print(f"✓ Сложение смартфонов: {total_phones} руб.")

    grass1 = LawnGrass("Grass1", "Desc", 500, 10, "RU", "7d", "green")
    grass2 = LawnGrass("Grass2", "Desc", 700, 5, "DE", "5d", "dark green")

    total_grass = grass1.add_lawn_grass(grass2)
    expected_grass_total = (500 * 10) + (700 * 5)
    assert total_grass == expected_grass_total
    print(f"✓ Сложение травы: {total_grass} руб.")


def test_wrong_addition():
    """Тест неправильного сложения товаров"""
    print("Тест 5: Неправильное сложение товаров")

    smartphone = Smartphone("Phone", "Desc", 10000, 2, 85, "M1", 64, "black")
    grass = LawnGrass("Grass", "Desc", 500, 5, "RU", "7d", "green")

    result = smartphone.add_smartphone(grass)
    assert "Ошибка" in result
    print("✓ Ошибка при сложении разных товаров обработана правильно")


def test_category_operations():
    """Тест работы с категориями"""
    print("Тест 6: Работа с категориями")

    category = Category("Тестовая категория", "Описание категории")
    product = Product("Тестовый товар", "Описание", 1000, 5)

    # Добавление товара
    result = category.add_product(product)
    assert "добавлен" in result
    assert category.get_products_count() == 1
    print("✓ Товар добавлен в категорию")

    # Попытка добавить не товар
    error_result = category.add_product("не товар")
    assert "Ошибка" in error_result
    assert category.get_products_count() == 1
    print("✓ Ошибка при добавлении не товара обработана правильно")


def test_product_info():
    """Тест отображения информации о товарах"""
    print("Тест 7: Отображение информации о товарах")

    product = Product("Тестовый товар", "Описание", 1500, 8)
    info = product.show_info()
    assert "Тестовый товар" in info
    assert "1500" in info
    assert "8" in info
    print("✓ Информация о товаре отображается правильно")


def run_all_tests():
    """Запуск всех тестов"""
    print("ЗАПУСК ВСЕХ ТЕСТОВ")
    print("=" * 50)

    try:
        test_product_creation()
        test_smartphone_creation()
        test_lawn_grass_creation()
        test_correct_addition()
        test_wrong_addition()
        test_category_operations()
        test_product_info()

        print("=" * 50)
        print("ВСЕ ТЕСТЫ ПРОЙДЕНЫ УСПЕШНО! ✅")

    except Exception as e:
        print(f"Ошибка в тестах: {e}")
        print("ТЕСТЫ ПРОВАЛЕНЫ! ❌")


if __name__ == "__main__":
    run_all_tests()

