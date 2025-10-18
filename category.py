from abc import ABC, abstractmethod
from product import ZeroQuantityError


class BaseEntity(ABC):
    """Abstract base class for Category and Order"""

    @abstractmethod
    def __init__(self, name, description):
        pass

    @abstractmethod
    def __str__(self):
        pass


class Category(BaseEntity):
    def __init__(self, name, description, products=None):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Category name must be a non-empty string")
        if not isinstance(description, str):
            raise ValueError("Category description must be a string")

        super().__init__(name.strip(), description)
        self.__products = []

        if products:
            if not isinstance(products, list):
                raise TypeError("Products must be a list")
            for product in products:
                self.add_product(product)

    def __str__(self):
        total_quantity = sum(product.quantity for product in self.__products)
        return f"{self.name}, количество продуктов: {total_quantity} шт."

    def add_product(self, product):
        from product import Product
        try:
            if not isinstance(product, Product):
                raise TypeError(f"Expected Product instance, got {type(product).__name__}")

            if product in self.__products:
                raise ValueError(f"Product '{product.name}' is already in category '{self.name}'")

            if product.quantity == 0:
                raise ZeroQuantityError(f"Товар '{product.name}' с нулевым количеством не может быть добавлен")

            self.__products.append(product)
            print(f"✅ Товар '{product.name}' успешно добавлен в категорию '{self.name}'")

        except (TypeError, ValueError, ZeroQuantityError) as e:
            print(f"❌ Ошибка при добавлении товара: {e}")
            raise
        finally:
            print(f"🔄 Обработка добавления товара завершена")

    def middle_price(self):
        """Calculate average price of products in category"""
        try:
            if not self.__products:
                return 0

            total_price = sum(product.price for product in self.__products)
            average_price = total_price / len(self.__products)
            return average_price

        except ZeroDivisionError:
            return 0

    @property
    def products(self):
        return self.__products.copy()

    @property
    def category_count(self):
        return 1

    @property
    def product_count(self):
        return len(self.__products)

    def __iter__(self):
        return CategoryIterator(self.__products)

    def __repr__(self):
        return f"Category('{self.name}', '{self.description}', {self.__products})"


class Order(BaseEntity):
    def __init__(self, product, quantity, total_price=None):
        from product import Product
        if not isinstance(product, Product):
            raise TypeError("Order product must be a Product instance")
        if not isinstance(quantity, int) or quantity <= 0:
            raise ValueError("Quantity must be a positive integer")
        if quantity > product.quantity:
            raise ValueError(f"Cannot order {quantity} items. Only {product.quantity} available.")

        name = f"Order for {product.name}"
        description = f"Order containing {quantity} of {product.name}"
        super().__init__(name, description)

        self.product = product
        self.quantity = quantity
        self.total_price = total_price if total_price is not None else product.price * quantity

    def __str__(self):
        return f"Заказ: {self.product.name}, Количество: {self.quantity}, Итого: {self.total_price} руб."

    def __repr__(self):
        return f"Order({repr(self.product)}, {self.quantity}, {self.total_price})"


class CategoryIterator:
    def __init__(self, products):
        self._products = products
        self._index = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self._index < len(self._products):
            product = self._products[self._index]
            self._index += 1
            return product
        raise StopIteration


