"""Модуль с абстрактным базовым классом и классами товаров."""

from abc import ABC, abstractmethod

from src.base import BaseEntity


class BaseProduct(BaseEntity, ABC):
    """Абстрактный базовый класс для всех товаров."""

    def __init__(
        self,
        name: str,
        description: str,
        price: float,
        quantity: int,
    ) -> None:
        if quantity == 0:
            raise ValueError(
                "Товар с нулевым количеством не может быть добавлен"
            )
        super().__init__(name, description)
        self.__price = price
        self.quantity = quantity

    @abstractmethod
    def __str__(self) -> str:
        """Возвращает строковое представление товара."""
        raise NotImplementedError

    @property
    def price(self) -> float:
        """Возвращает цену товара."""
        return self.__price

    @price.setter
    def price(self, new_price: float) -> None:
        """Изменяет цену, если она больше нуля."""
        if new_price > 0:
            self.__price = new_price
        else:
            print("Цена не должна быть нулевая или отрицательная")


class PrintInfoMixin:
    """Выводит представление объекта после его инициализации."""

    def __init__(self, *args, **kwargs) -> None:
        super().__init__(*args, **kwargs)
        print(repr(self))


class Product(PrintInfoMixin, BaseProduct):
    """Товар интернет-магазина."""

    def __str__(self) -> str:
        """Возвращает строковое представление товара."""
        return (
            f"{self.name}, {self.price} руб. "
            f"Остаток: {self.quantity} шт."
        )

    def __repr__(self) -> str:
        """Возвращает представление объекта с параметрами конструктора."""
        return (
            f"{self.__class__.__name__}("
            f"{self.name!r}, {self.description!r}, "
            f"{self.price!r}, {self.quantity!r})"
        )

    def __add__(self, other: "Product") -> float:
        """Возвращает общую стоимость товаров одного класса."""
        if type(self) is not type(other):
            raise TypeError("Можно складывать только товары одного класса")

        return self.price * self.quantity + other.price * other.quantity

    @classmethod
    def new_product(cls, product_data: dict) -> "Product":
        """Создаёт товар из словаря."""
        return cls(
            product_data["name"],
            product_data["description"],
            product_data["price"],
            product_data["quantity"],
        )


class Smartphone(Product):
    """Смартфон с дополнительными характеристиками."""

    def __init__(
        self,
        name: str,
        description: str,
        price: float,
        quantity: int,
        efficiency: float,
        model: str,
        memory: int,
        color: str,
    ) -> None:
        self.efficiency = efficiency
        self.model = model
        self.memory = memory
        self.color = color
        super().__init__(name, description, price, quantity)

    def __repr__(self) -> str:
        """Возвращает представление смартфона со всеми параметрами."""
        return (
            f"Smartphone({self.name!r}, {self.description!r}, "
            f"{self.price!r}, {self.quantity!r}, {self.efficiency!r}, "
            f"{self.model!r}, {self.memory!r}, {self.color!r})"
        )


class LawnGrass(Product):
    """Газонная трава с дополнительными характеристиками."""

    def __init__(
        self,
        name: str,
        description: str,
        price: float,
        quantity: int,
        country: str,
        germination_period: int,
        color: str,
    ) -> None:
        self.country = country
        self.germination_period = germination_period
        self.color = color
        super().__init__(name, description, price, quantity)

    def __repr__(self) -> str:
        """Возвращает представление газонной травы со всеми параметрами."""
        return (
            f"LawnGrass({self.name!r}, {self.description!r}, "
            f"{self.price!r}, {self.quantity!r}, {self.country!r}, "
            f"{self.germination_period!r}, {self.color!r})"
        )
