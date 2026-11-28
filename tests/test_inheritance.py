"""Тесты наследников класса Product."""

import pytest

from src.category import Category
from src.product import LawnGrass, Product, Smartphone


def test_smartphone_initialization():
    phone = Smartphone(
        "iPhone 15",
        "Смартфон Apple",
        100000,
        3,
        95.5,
        "15 Pro",
        256,
        "Титан",
    )

    assert isinstance(phone, Product)
    assert phone.name == "iPhone 15"
    assert phone.description == "Смартфон Apple"
    assert phone.price == 100000
    assert phone.quantity == 3
    assert phone.efficiency == 95.5
    assert phone.model == "15 Pro"
    assert phone.memory == 256
    assert phone.color == "Титан"


def test_lawn_grass_initialization():
    grass = LawnGrass(
        "Газонная трава",
        "Устойчивая смесь",
        500,
        10,
        "Россия",
        14,
        "Зелёный",
    )

    assert isinstance(grass, Product)
    assert grass.name == "Газонная трава"
    assert grass.description == "Устойчивая смесь"
    assert grass.price == 500
    assert grass.quantity == 10
    assert grass.country == "Россия"
    assert grass.germination_period == 14
    assert grass.color == "Зелёный"


def test_add_same_subclass_products():
    first_phone = Smartphone(
        "Телефон 1", "Описание", 100, 2, 90, "Модель", 128, "Чёрный"
    )
    second_phone = Smartphone(
        "Телефон 2", "Описание", 200, 3, 95, "Модель", 256, "Белый"
    )

    assert first_phone + second_phone == 800


def test_add_different_subclasses_raises_type_error():
    phone = Smartphone(
        "Телефон", "Описание", 100, 2, 90, "Модель", 128, "Чёрный"
    )
    grass = LawnGrass(
        "Трава", "Описание", 10, 5, "Россия", 14, "Зелёный"
    )

    with pytest.raises(TypeError):
        phone + grass


def test_add_base_product_and_subclass_raises_type_error():
    product = Product("Товар", "Описание", 100, 2)
    phone = Smartphone(
        "Телефон", "Описание", 100, 2, 90, "Модель", 128, "Чёрный"
    )

    with pytest.raises(TypeError):
        product + phone


def test_category_accepts_product_subclasses():
    category = Category("Техника", "Описание", [])
    phone = Smartphone(
        "Телефон", "Описание", 100, 2, 90, "Модель", 128, "Чёрный"
    )
    grass = LawnGrass(
        "Трава", "Описание", 10, 5, "Россия", 14, "Зелёный"
    )

    category.add_product(phone)
    category.add_product(grass)

    assert category._Category__products == [phone, grass]


def test_category_rejects_non_product():
    category = Category("Техника", "Описание", [])
    initial_count = Category.product_count

    with pytest.raises(TypeError):
        category.add_product("Не товар")

    assert category._Category__products == []
    assert Category.product_count == initial_count


def test_category_constructor_rejects_non_product():
    initial_count = Category.product_count

    with pytest.raises(TypeError):
        Category("Техника", "Описание", ["Не товар"])

    assert Category.product_count == initial_count
