"""Тесты класса Order."""

import pytest

from src.base import BaseEntity
from src.order import Order
from src.product import Product


def test_order_initialization():
    product = Product("Телефон", "Смартфон", 25000, 3)

    order = Order(product, 2)

    assert isinstance(order, BaseEntity)
    assert order.name == "Заказ"
    assert order.product is product
    assert order.quantity == 2
    assert order.total_price == 50000
    assert order.description == "2 шт. товара «Телефон»"


def test_order_string_representation():
    product = Product("Телефон", "Смартфон", 25000, 3)
    order = Order(product, 2)

    assert str(order) == (
        "Заказ: Телефон — 2 шт., итого 50000 руб."
    )


def test_order_rejects_non_product():
    with pytest.raises(TypeError):
        Order("Не товар", 2)


@pytest.mark.parametrize("quantity", [0, -1])
def test_order_rejects_non_positive_quantity(quantity):
    product = Product("Телефон", "Смартфон", 25000, 3)

    with pytest.raises(ValueError):
        Order(product, quantity)


@pytest.mark.parametrize("quantity", [1.5, "2", True])
def test_order_rejects_non_integer_quantity(quantity):
    product = Product("Телефон", "Смартфон", 25000, 3)

    with pytest.raises(TypeError):
        Order(product, quantity)
