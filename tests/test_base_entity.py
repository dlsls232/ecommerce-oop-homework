"""Тесты общего базового класса для Category."""

from src.base import BaseEntity
from src.category import Category


def test_category_inherits_base_entity():
    category = Category("Электроника", "Техника", [])

    assert isinstance(category, BaseEntity)
    assert category.name == "Электроника"
    assert category.description == "Техника"
