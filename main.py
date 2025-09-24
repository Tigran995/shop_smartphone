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
    print("Созданные товары:")
    print(f"- {smartphone1.show_info()}")
    print(f"- {smartphone2.show_info()}")
    print(f"- {lawn_grass1.show_info()}")
    print(f"- {lawn_grass2.show_info()}")
    print()

    # Тестируем сложение товаров
    print("2. СЛОЖЕНИЕ ТОВАРОВ:")

    # Правильное сложение
    smartphones_total = smartphone1.add_smartphone(smartphone2)
    print(f"Общая стоимость смартфонов: {smartphones_total} руб.")

    lawn_grass_total = lawn_grass1.add_lawn_grass(lawn_grass2)
    print(f"Общая стоимость газонной травы: {lawn_grass_total} руб.")

    # Неправильное сложение
    error_result = smartphone1.add_smartphone(lawn_grass1)
    print(f"Попытка сложить смартфон и траву: {error_result}")
    print()

    # Работа с категориями
    print("3. РАБОТА С КАТЕГОРИЯМИ:")

    # Создаем категории
    smartphones_category = Category("Смартфоны", "Мобильные телефоны и гаджеты")
    lawn_grass_category = Category("Газонная трава", "Семена для сада и огорода")

    # Добавляем товары в категории
    print(smartphones_category.add_product(smartphone1))
    print(smartphones_category.add_product(smartphone2))

    print(lawn_grass_category.add_product(lawn_grass1))
    print(lawn_grass_category.add_product(lawn_grass2))
    print()

    # Показываем товары в категориях
    print(smartphones_category.show_products())
    print(lawn_grass_category.show_products())

    # Тестируем ошибки
    print("4. ТЕСТИРОВАНИЕ ОШИБОК:")

    # Попытка добавить не товар в категорию
    error_add = smartphones_category.add_product("Это не товар")
    print(error_add)

    # Попытка добавить товар другого типа
    error_add2 = smartphones_category.add_product(lawn_grass1)
    print(error_add2)
    print()

    # Итоговая информация
    print("5. ИТОГИ:")
    print(f"Всего смартфонов: {smartphones_category.get_products_count()}")
    print(f"Всего видов травы: {lawn_grass_category.get_products_count()}")
    print(f"Общая стоимость всех смартфонов: {smartphones_total} руб.")
    print(f"Общая стоимость всей травы: {lawn_grass_total} руб.")


if __name__ == "__main__":
    main()

