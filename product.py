class Product:
    def __init__(self, name, description, price, quantity):
        self.name = name
        self.description = description
        self.__price = price  # Приватный атрибут
        self.quantity = quantity

    # Геттер для price
    @property
    def price(self):
        return self.__price

    # Сеттер для price
    @price.setter
    def price(self, new_price):
        if new_price > 0:
            self.__price = new_price
        else:
            print("Ошибка: цена должна быть больше нуля")

    def show_info(self):
        return f"{self.name} - {self.__price} руб. (Осталось: {self.quantity})"

    def __str__(self):
        return self.name


class Smartphone(Product):
    def __init__(self, name, description, price, quantity, efficiency, model, memory, color):
        super().__init__(name, description, price, quantity)
        self.efficiency = efficiency
        self.model = model
        self.memory = memory
        self.color = color

    def show_info(self):
        base_info = super().show_info()
        return f"{base_info}, Модель: {self.model}, Память: {self.memory}GB, Цвет: {self.color}"

    def add_smartphone(self, other):
        if isinstance(other, Smartphone):
            return self.price + other.price  # Используем геттер
        else:
            return "Ошибка: можно складывать только смартфоны"


class LawnGrass(Product):
    def __init__(self, name, description, price, quantity, country, germination_period, color):
        super().__init__(name, description, price, quantity)
        self.country = country
        self.germination_period = germination_period
        self.color = color

    def show_info(self):
        base_info = super().show_info()
        return f"{base_info}, Страна: {self.country}, Всхожесть: {self.germination_period}, Цвет: {self.color}"

    def add_lawn_grass(self, other):
        if isinstance(other, LawnGrass):
            return self.price + other.price  # Используем геттер
        else:
            return "Ошибка: можно складывать только газонную траву"

