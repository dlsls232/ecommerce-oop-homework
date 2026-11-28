"""Тесты исключений и средней цены категории."""

import pytest

from src.category import Category
from src.exceptions import ProductQuantityError
from src.order import Order
from src.product import Product


def test_product_rejects_zero_quantity():
    with pytest.raises(
        ValueError,
        match="Товар с нулевым количеством не может быть добавлен",
    ):
        Product("Товар", "Описание", 100, 0)


def test_average_price_uses_prices_not_stock_quantity():
    products = [
        Product("Телефон", "Описание", 100, 10),
        Product("Ноутбук", "Описание", 300, 2),
    ]
    category = Category("Техника", "Описание", products)

    assert category.middle_price() == 200
    assert category.average_price() == 200


def test_average_price_for_empty_category_is_zero():
    category = Category("Пустая", "Описание", [])

    assert category.middle_price() == 0
    assert category.average_price() == 0


def test_category_rejects_zero_quantity_product(capsys):
    category = Category("Техника", "Описание", [])
    product = Product("Товар", "Описание", 100, 1)
    product.quantity = 0

    with pytest.raises(ProductQuantityError):
        category.add_product(product)

    output = capsys.readouterr().out
    assert "Товар с нулевым количеством не может быть добавлен" in output
    assert "Обработка добавления товара завершена" in output
    assert category._Category__products == []


def test_category_success_messages(capsys):
    category = Category("Техника", "Описание", [])
    product = Product("Товар", "Описание", 100, 1)

    category.add_product(product)

    output = capsys.readouterr().out
    assert "Товар Товар добавлен в категорию Техника" in output
    assert "Обработка добавления товара завершена" in output
    assert category._Category__products == [product]


def test_order_rejects_product_with_zero_stock(capsys):
    product = Product("Товар", "Описание", 100, 1)
    product.quantity = 0

    with pytest.raises(ProductQuantityError):
        Order(product, 1)

    output = capsys.readouterr().out
    assert "Товар с нулевым количеством не может быть добавлен" in output
    assert "Обработка добавления товара завершена" in output


def test_order_success_messages(capsys):
    product = Product("Товар", "Описание", 100, 2)

    order = Order(product, 1)

    output = capsys.readouterr().out
    assert order.total_price == 100
    assert "Товар Товар добавлен в заказ" in output
    assert "Обработка добавления товара завершена" in output
