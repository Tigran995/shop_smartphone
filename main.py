from product import Smartphone, LawnGrass
from category import Category

from product import Smartphone, LawnGrass
from category import Category


def main():
    print("=== МАГАЗИН ТОВАРОВ ===\n")

    # Создаем товары
    print("1. СОЗДАЕМ ТОВАРЫ:")

    smartphone1 = Smartphone(
        "Samsung Galaxy S23",
        "Хороший телефон с камерой 50MP",
        80000,
        5,
        95,
        "S23",
        256,
        "черный"
    )

    # Тестируем геттер и сеттер
    print("2. ТЕСТИРУЕМ ГЕТТЕР И СЕТТЕР:")
    print(f"Текущая цена: {smartphone1.price} руб.")  # Используем геттер

    # Меняем цену через сеттер
    smartphone1.price = 75000  # Используем сеттер
    print(f"Новая цена: {smartphone1.price} руб.")

    # Пытаемся установить невалидную цену
    smartphone1.price = -100  # Должно выдать ошибку

    print()

    # Остальной код остается таким же...
    smartphone2 = Smartphone(
        "iPhone 15",
        "Премиальный смартфон",
        120000,
        3,
        98,
        "15",
        512,
        "белый"
    )

    lawn_grass1 = LawnGrass(
        "Трава элитная",
        "Для красивого газона",
        500,
        20,
        "Россия",
        "7 дней",
        "зеленый"
    )

    lawn_grass2 = LawnGrass(
        "Трава спортивная",
        "Для футбольного поля",
        700,
        15,
        "Германия",
        "5 дней",
        "темно-зеленый"
    )

    # Показываем информацию о товарах
    print("3. СОЗДАННЫЕ ТОВАРЫ:")
    print(f"- {smartphone1.show_info()}")
    print(f"- {smartphone2.show_info()}")
    print(f"- {lawn_grass1.show_info()}")
    print(f"- {lawn_grass2.show_info()}")
    print()

    # Тестируем сложение товаров
    print("4. СЛОЖЕНИЕ ТОВАРОВ:")
    smartphones_total = smartphone1.add_smartphone(smartphone2)
    print(f"Общая стоимость смартфонов: {smartphones_total} руб.")

    lawn_grass_total = lawn_grass1.add_lawn_grass(lawn_grass2)
    print(f"Общая стоимость газонной травы: {lawn_grass_total} руб.")

    error_result = smartphone1.add_smartphone(lawn_grass1)
    print(f"Попытка сложить смартфон и траву: {error_result}")
    print()

    # Работа с категориями
    print("5. РАБОТА С КАТЕГОРИЯМИ:")
    smartphones_category = Category("Смартфоны", "Мобильные телефоны и гаджеты")
    lawn_grass_category = Category("Газонная трава", "Семена для сада и огорода")

    print(smartphones_category.add_product(smartphone1))
    print(smartphones_category.add_product(smartphone2))
    print(lawn_grass_category.add_product(lawn_grass1))
    print(lawn_grass_category.add_product(lawn_grass2))
    print()

    print(smartphones_category.show_products())
    print(lawn_grass_category.show_products())

    # Итоговая информация
    print("6. ИТОГИ:")
    print(f"Всего смартфонов: {smartphones_category.get_products_count()}")
    print(f"Всего видов травы: {lawn_grass_category.get_products_count()}")
    print(f"Общая стоимость всех смартфонов: {smartphones_total} руб.")
    print(f"Общая стоимость всей травы: {lawn_grass_total} руб.")


if __name__ == "__main__":
    main()

