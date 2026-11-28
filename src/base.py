"""Общий абстрактный базовый класс сущностей магазина."""

from abc import ABC, abstractmethod


class BaseEntity(ABC):
    """Общие свойства сущностей интернет-магазина."""

    def __init__(self, name: str, description: str) -> None:
        self.name = name
        self.description = description

    @abstractmethod
    def __str__(self) -> str:
        """Возвращает строковое представление сущности."""
        raise NotImplementedError
