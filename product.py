class Product:
    def __init__(self, name, description, price, quantity):
        self.name = name
        self.description = description
        self.price = price
        self.quantity = quantity

    def get_total_price(self):
        return self.price * self.quantity

    def show_info(self):
        return f"{self.name} - {self.price} руб. (осталось: {self.quantity})"


class Smartphone(Product):
    def __init__(self, name, description, price, quantity, efficiency, model, memory, color):
        super().__init__(name, description, price, quantity)
        self.efficiency = efficiency
        self.model = model
        self.memory = memory
        self.color = color

    def add_smartphone(self, other):
        if not isinstance(other, Smartphone):
            return "Ошибка: можно складывать только смартфоны"
        return self.get_total_price() + other.get_total_price()


class LawnGrass(Product):
    def __init__(self, name, description, price, quantity, country, germination_period, color):
        super().__init__(name, description, price, quantity)
        self.country = country
        self.germination_period = germination_period
        self.color = color

    def add_lawn_grass(self, other):
        if not isinstance(other, LawnGrass):
            return "Ошибка: можно складывать только газонную траву"
        return self.get_total_price() + other.get_total_price()
