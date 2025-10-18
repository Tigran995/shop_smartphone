from abc import ABC, abstractmethod


class ZeroQuantityError(ValueError):
    """Custom exception for zero quantity products"""
    pass


class LoggingMixin:
    """Mixin class for logging object creation"""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        print(f"Created {self.__class__.__name__} object: {repr(self)}")


class BaseProduct(ABC):
    """Abstract base class for all products"""

    @abstractmethod
    def __init__(self, name, description, price, quantity):
        pass

    @property
    @abstractmethod
    def price(self):
        pass

    @price.setter
    @abstractmethod
    def price(self, value):
        pass

    @abstractmethod
    def __str__(self):
        pass

    @abstractmethod
    def __add__(self, other):
        pass


class Product(BaseProduct, LoggingMixin):
    def __init__(self, name, description, price, quantity):
        # Input validation
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Product name must be a non-empty string")
        if not isinstance(description, str):
            raise ValueError("Product description must be a string")
        if not isinstance(price, (int, float)) or price <= 0:
            raise ValueError("Price must be a positive number")
        if not isinstance(quantity, int) or quantity < 0:
            raise ValueError("Quantity must be a non-negative integer")
        if quantity == 0:
            raise ZeroQuantityError("Товар с нулевым количеством не может быть добавлен")

        self.name = name.strip()
        self.description = description
        self.__price = float(price)
        self.quantity = quantity

        LoggingMixin.__init__(self)

    @property
    def price(self):
        return self.__price

    @price.setter
    def price(self, new_price):
        if not isinstance(new_price, (int, float)):
            raise TypeError("Price must be a number")
        if new_price <= 0:
            raise ValueError("Price must be greater than 0")
        self.__price = float(new_price)

    def __str__(self):
        return f"{self.name}, {self.price} руб. Остаток: {self.quantity} шт."

    def __add__(self, other):
        if type(self) is not type(other):
            raise TypeError(f"Cannot add {type(self).__name__} and {type(other).__name__}")
        return (self.price * self.quantity) + (other.price * other.quantity)

    def __repr__(self):
        return f"Product('{self.name}', '{self.description}', {self.price}, {self.quantity})"


class Smartphone(Product):
    def __init__(self, name, description, price, quantity, performance, model, memory, color):
        if not isinstance(performance, (int, float)) or not 0 <= performance <= 100:
            raise ValueError("Performance must be a number between 0 and 100")
        if not isinstance(model, str) or not model.strip():
            raise ValueError("Model must be a non-empty string")
        if not isinstance(memory, int) or memory <= 0:
            raise ValueError("Memory must be a positive integer")
        if not isinstance(color, str) or not color.strip():
            raise ValueError("Color must be a non-empty string")

        super().__init__(name, description, price, quantity)
        self.performance = performance
        self.model = model.strip()
        self.memory = memory
        self.color = color.strip()

    def __repr__(self):
        return (f"Smartphone('{self.name}', '{self.description}', {self.price}, {self.quantity}, "
                f"{self.performance}, '{self.model}', {self.memory}, '{self.color}')")


class LawnGrass(Product):
    def __init__(self, name, description, price, quantity, country, germination_period, color):
        if not isinstance(country, str) or not country.strip():
            raise ValueError("Country must be a non-empty string")
        if not isinstance(germination_period, str) or not germination_period.strip():
            raise ValueError("Germination period must be a non-empty string")
        if not isinstance(color, str) or not color.strip():
            raise ValueError("Color must be a non-empty string")

        super().__init__(name, description, price, quantity)
        self.country = country.strip()
        self.germination_period = germination_period.strip()
        self.color = color.strip()

    def __repr__(self):
        return (f"LawnGrass('{self.name}', '{self.description}', {self.price}, {self.quantity}, "
                f"'{self.country}', '{self.germination_period}', '{self.color}')")

