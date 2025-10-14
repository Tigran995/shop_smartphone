from abc import ABC, abstractmethod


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
        # Input validation
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Category name must be a non-empty string")
        if not isinstance(description, str):
            raise ValueError("Category description must be a string")

        super().__init__(name.strip(), description)
        self.__products = []

        # Add products with validation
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
        if not isinstance(product, Product):
            raise TypeError(f"Expected Product instance, got {type(product).__name__}")

        if product in self.__products:
            raise ValueError(f"Product '{product.name}' is already in category '{self.name}'")

        if product.quantity == 0:
            raise ValueError(f"Cannot add product '{product.name}' with zero quantity")

        self.__products.append(product)
        return f"Product '{product.name}' successfully added to category '{self.name}'"

    def remove_product(self, product):
        """Remove product from category"""
        from product import Product
        if not isinstance(product, Product):
            raise TypeError("Expected Product instance")

        if product not in self.__products:
            raise ValueError(f"Product '{product.name}' not found in category '{self.name}'")

        self.__products.remove(product)
        return f"Product '{product.name}' successfully removed from category '{self.name}'"

    def find_product_by_name(self, name):
        """Find product by name in category"""
        if not isinstance(name, str):
            raise TypeError("Product name must be a string")

        found_products = [p for p in self.__products if p.name.lower() == name.lower().strip()]
        return found_products

    def get_products_by_price_range(self, min_price, max_price):
        """Get products within price range"""
        if not isinstance(min_price, (int, float)) or min_price < 0:
            raise ValueError("Min price must be a non-negative number")
        if not isinstance(max_price, (int, float)) or max_price < 0:
            raise ValueError("Max price must be a non-negative number")
        if min_price > max_price:
            raise ValueError("Min price cannot be greater than max price")

        return [p for p in self.__products if min_price <= p.price <= max_price]

    @property
    def products(self):
        return self.__products.copy()  # Return copy to prevent external modification

    @property
    def category_count(self):
        return 1  # Each category counts as 1

    @property
    def product_count(self):
        return len(self.__products)

    def get_products_count(self):
        return len(self.__products)

    def get_total_value(self):
        """Get total value of all products in category"""
        return sum(product.price * product.quantity for product in self.__products)

    def __iter__(self):
        return CategoryIterator(self.__products)

    def __repr__(self):
        return f"Category('{self.name}', '{self.description}', {self.__products})"


class Order(BaseEntity):
    """Class for representing customer orders"""

    def __init__(self, product, quantity, total_price=None):
        from product import Product
        # Input validation
        if not isinstance(product, Product):
            raise TypeError("Order product must be a Product instance")
        if not isinstance(quantity, int) or quantity <= 0:
            raise ValueError("Quantity must be a positive integer")
        if quantity > product.quantity:
            raise ValueError(f"Cannot order {quantity} items. Only {product.quantity} available.")

        if total_price is not None:
            if not isinstance(total_price, (int, float)) or total_price < 0:
                raise ValueError("Total price must be a non-negative number")

        name = f"Order for {product.name}"
        description = f"Order containing {quantity} of {product.name}"
        super().__init__(name, description)

        self.product = product
        self.quantity = quantity
        self.total_price = total_price if total_price is not None else product.price * quantity
        self.order_id = id(self)  # Simple unique ID

    def __str__(self):
        return f"Заказ #{self.order_id}: {self.product.name}, Количество: {self.quantity}, Итого: {self.total_price} руб."

    def __repr__(self):
        return f"Order({repr(self.product)}, {self.quantity}, {self.total_price})"

    def update_quantity(self, new_quantity):
        """Update order quantity"""
        if not isinstance(new_quantity, int) or new_quantity <= 0:
            raise ValueError("Quantity must be a positive integer")
        if new_quantity > self.product.quantity:
            raise ValueError(f"Cannot update to {new_quantity} items. Only {self.product.quantity} available.")

        self.quantity = new_quantity
        self.total_price = self.product.price * new_quantity

    def apply_discount(self, discount_percent):
        """Apply discount to order"""
        if not isinstance(discount_percent, (int, float)):
            raise TypeError("Discount must be a number")
        if not 0 <= discount_percent <= 100:
            raise ValueError("Discount must be between 0 and 100 percent")

        discount_factor = 1 - (discount_percent / 100)
        self.total_price = self.total_price * discount_factor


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

