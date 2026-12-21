from abc import ABC, abstractmethod
from collections.abc import Hashable
from typing import Any


class AnalyticsCache(ABC):
    """Базовый класс кэша аналитики."""

    @abstractmethod
    def get(self, key: Hashable) -> Any:
        """Возвращает значение по ключу."""
        raise NotImplementedError

    @abstractmethod
    def set(self, key: Hashable, value: Any, ttl: int) -> None:
        """Сохраняет значение по ключу на заданный TTL."""
        raise NotImplementedError

    @abstractmethod
    def invalidate(self, key: Hashable) -> None:
        """Отмечает кэш по ключу как устаревший."""
        raise NotImplementedError

    @abstractmethod
    def invalidate_by_event(self, event) -> None:
        """Отмечает кэш как устаревший в соответствии с событием."""
        raise NotImplementedError
