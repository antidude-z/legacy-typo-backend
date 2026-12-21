
from __future__ import annotations

from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from ..domain.forecasting.request import ForecastRequest
    from ..domain.metrics.results import ForecastResult


class ForecastingPort(ABC):
    """
    Контракт получения прогнозов.

    Описательные метрики не зависят от этого интерфейса.
    Прогнозные метрики и другие потребители могут
    использовать его без знания реализации ML-моделей.
    """

    @abstractmethod
    def predict(
        self,
        request: ForecastRequest,
    ) -> ForecastResult:
        """Выполнение прогноза по заданным параметрам."""
        raise NotImplementedError
