"""Модуль с классом Category."""

from src.base import BaseEntity
from src.exceptions import ProductQuantityError
from src.product import Product


class Category(BaseEntity):
    """Категория товаров интернет-магазина."""

    category_count = 0
    product_count = 0

    def __init__(
        self,
        name: str,
        description: str,
        products: list[Product],
    ) -> None:
        for product in products:
            if not isinstance(product, Product):
                raise TypeError("В категорию можно добавлять только товары")
            if product.quantity == 0:
                raise ProductQuantityError(
                    "Товар с нулевым количеством не может быть добавлен"
                )

        super().__init__(name, description)
        self.__products = products

        Category.category_count += 1
        Category.product_count += len(products)

    def __str__(self) -> str:
        """Возвращает строковое представление категории."""
        total_quantity = sum(
            product.quantity for product in self.__products
        )
        return (
            f"{self.name}, количество продуктов: "
            f"{total_quantity} шт."
        )

    def add_product(self, product: Product) -> None:
        """Добавляет товар или его наследника в категорию."""
        try:
            if not isinstance(product, Product):
                raise TypeError(
                    "В категорию можно добавлять только товары"
                )
            if product.quantity == 0:
                raise ProductQuantityError(
                    "Товар с нулевым количеством не может быть добавлен"
                )

            self.__products.append(product)
            Category.product_count += 1
        except ProductQuantityError as error:
            print(error)
            raise
        else:
            print(f"Товар {product.name} добавлен в категорию {self.name}")
        finally:
            print("Обработка добавления товара завершена")

    def middle_price(self) -> float:
        """Возвращает среднюю цену товаров категории."""
        try:
            return sum(
                product.price for product in self.__products
            ) / len(self.__products)
        except ZeroDivisionError:
            return 0

    def average_price(self) -> float:
        """Возвращает средний ценник товаров категории."""
        return self.middle_price()

    @property
    def products(self) -> str:
        """Возвращает список товаров в виде строки."""
        return "".join(
            f"{product}\n" for product in self.__products
        )
