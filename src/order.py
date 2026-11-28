"""Модуль с классом заказа."""

from src.base import BaseEntity
from src.product import Product


class Order(BaseEntity):
    """Заказ, содержащий один товар и его количество."""

    def __init__(self, product: Product, quantity: int) -> None:
        if not isinstance(product, Product):
            raise TypeError("В заказ можно добавить только товар Product")
        if isinstance(quantity, bool) or not isinstance(quantity, int):
            raise TypeError("Количество товара должно быть целым числом")
        if quantity <= 0:
            raise ValueError("Количество товара должно быть больше нуля")

        self.product = product
        self.quantity = quantity
        self.total_price = product.price * quantity

        description = f"{quantity} шт. товара «{product.name}»"
        super().__init__("Заказ", description)

    def __str__(self) -> str:
        """Возвращает строковое представление заказа."""
        return (
            f"{self.name}: {self.product.name} — "
            f"{self.quantity} шт., итого {self.total_price} руб."
        )
