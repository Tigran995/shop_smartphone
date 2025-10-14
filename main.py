from product import Smartphone, LawnGrass
from category import Category

from product import Product, Smartphone, LawnGrass
from category import Category

if __name__ == '__main__':
    # Создаем продукты
    product1 = Product("Samsung Galaxy S23 Ultra", "256GB, Серый цвет, 200MP камера", 180000.0, 5)
    product2 = Product("Iphone 15", "512GB, Gray space", 210000.0, 8)
    product3 = Product("Xiaomi Redmi Note 11", "1024GB, Синий", 31000.0, 14)

    # Тестируем __str__ для продуктов
    print("=== ТЕСТИРОВАНИЕ __str__ ДЛЯ ПРОДУКТОВ ===")
    print(str(product1))
    print(str(product2))
    print(str(product3))
    print()

    # Создаем категорию
    category1 = Category(
        "Смартфоны",
        "Смартфоны, как средство не только коммуникации, но и получения дополнительных функций для удобства жизни",
        [product1, product2, product3]
    )

    # Тестируем __str__ для категории
    print("=== ТЕСТИРОВАНИЕ __str__ ДЛЯ КАТЕГОРИИ ===")
    print(str(category1))
    print()

    # Тестируем список продуктов
    print("=== СПИСОК ПРОДУКТОВ В КАТЕГОРИИ ===")
    print(category1.products)
    print()

    # Тестируем __add__ для продуктов
    print("=== ТЕСТИРОВАНИЕ СЛОЖЕНИЯ ПРОДУКТОВ ===")
    try:
        print(f"product1 + product2 = {product1 + product2}")
        print(f"product1 + product3 = {product1 + product3}")
        print(f"product2 + product3 = {product2 + product3}")
    except TypeError as e:
        print(f"Ошибка: {e}")
    print()

    # Тестируем итератор для категории
    print("=== ТЕСТИРОВАНИЕ ИТЕРАТОРА ===")
    print("Продукты в категории (через цикл):")
    for product in category1:
        print(f"- {product}")
    print()

    # Тестируем show_products (оптимизированная версия)
    print("=== ПОКАЗ ТОВАРОВ ЧЕРЕЗ show_products ===")
    print(category1.show_products())

