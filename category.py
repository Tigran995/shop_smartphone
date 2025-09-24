class Category:
    def __init__(self, name, description):
        self.name = name
        self.description = description
        self.products = []

    def add_product(self, product):
        # Импортируем здесь, чтобы избежать циклических импортов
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
            result += f"- {product.show_info()}\n"
        return result

    def get_products_count(self):
        return len(self.products)

