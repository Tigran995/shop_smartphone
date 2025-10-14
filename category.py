class Category:
    def __init__(self, name, description, products=None):
        self.name = name
        self.description = description
        self.products = products if products is not None else []

    def __str__(self):
        total_quantity = sum(product.quantity for product in self.products)
        return f"{self.name}, количество продуктов: {total_quantity} шт."

    def add_product(self, product):
        from product import Product
        if not isinstance(product, Product):
            return "Ошибка: можно добавлять только товары"

        if product not in self.products:
            self.products.append(product)
            return f"Товар {product.name} добавлен в категорию {self.name}"
        else:
            return "Товар уже есть в категории"

    def show_products(self):
        if not self.products:
            return "В категории нет товаров"

        result = f"Товары в категории '{self.name}':\n"
        for product in self.products:
            result += f"- {product}\n"  # Используем __str__ вместо show_info()
        return result

    def get_products_count(self):
        return len(self.products)

    def __iter__(self):
        return CategoryIterator(self.products)


class CategoryIterator:
    def __init__(self, products):
        self.products = products
        self.index = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.index < len(self.products):
            product = self.products[self.index]
            self.index += 1
            return product
        else:
            raise StopIteration

