from product import Product, ZeroQuantityError
from category import Category


if __name__ == '__main__':
    # Тестирование создания товара с нулевым количеством
    try:
        product_invalid = Product("Бракованный товар", "Неверное количество", 1000.0, 0)
    except ZeroQuantityError as e:
        print("✅ Возникла ошибка ValueError прерывающая работу программы при попытке добавить продукт с нулевым количеством")
        print(f"Сообщение ошибки: {e}")
    else:
        print("❌ Не возникла ошибка ValueError при попытке добавить продукт с нулевым количеством")

    print()

    # Создание нормальных товаров
    product1 = Product("Samsung Galaxy S23 Ultra", "256GB, Серый цвет, 200MP камера", 180000.0, 5)
    product2 = Product("Iphone 15", "512GB, Gray space", 210000.0, 8)
    product3 = Product("Xiaomi Redmi Note 11", "1024GB, Синий", 31000.0, 14)

    # Создание категории с товарами
    category1 = Category("Смартфоны", "Категория смартфонов", [product1, product2, product3])

    # Тестирование метода middle_price
    average_price = category1.middle_price()
    print(f"Средняя цена товаров в категории '{category1.name}': {average_price:.2f} руб.")

    # Тестирование пустой категории
    category_empty = Category("Пустая категория", "Категория без продуктов", [])
    empty_average = category_empty.middle_price()
    print(f"Средняя цена товаров в пустой категории: {empty_average} руб.")

