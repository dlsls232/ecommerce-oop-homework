"""Тесты абстрактных классов и миксина."""

import pytest

from src.base import BaseEntity
from src.product import BaseProduct, Product, Smartphone


def test_base_entity_is_abstract():
    with pytest.raises(TypeError):
        BaseEntity("Сущность", "Описание")


def test_base_product_is_abstract():
    with pytest.raises(TypeError):
        BaseProduct("Товар", "Описание", 100, 2)


def test_product_inherits_base_product():
    product = Product("Товар", "Описание", 100, 2)

    assert isinstance(product, BaseProduct)
    assert product.name == "Товар"
    assert product.description == "Описание"


def test_smartphone_direct_parent_is_product():
    assert Smartphone.__bases__ == (Product,)


def test_product_repr_and_mixin_output(capsys):
    product = Product("Продукт1", "Описание продукта", 1200, 10)

    expected = "Product('Продукт1', 'Описание продукта', 1200, 10)"
    assert repr(product) == expected
    assert capsys.readouterr().out.strip() == expected


def test_smartphone_mixin_prints_class_name(capsys):
    Smartphone(
        "Телефон", "Описание", 100, 2, 90, "Модель", 128, "Чёрный"
    )

    output = capsys.readouterr().out
    assert output.startswith("Smartphone(")


def test_smartphone_repr_contains_all_creation_parameters(capsys):
    phone = Smartphone(
        "Телефон", "Описание", 100, 2, 90, "Модель", 128, "Чёрный"
    )

    expected = (
        "Smartphone('Телефон', 'Описание', 100, 2, 90, "
        "'Модель', 128, 'Чёрный')"
    )
    assert repr(phone) == expected
    assert capsys.readouterr().out.strip() == expected
