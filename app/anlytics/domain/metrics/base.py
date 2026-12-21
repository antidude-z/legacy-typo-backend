
from __future__ import annotations

from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

from ..filters import MetricQuery
from .codes import MetricKind

if TYPE_CHECKING:
    from .context import MetricContext
    from .results import MetricResult


class MetricCalculator(ABC):
    """Общий абстрактный класс аналитической метрики."""

    @property
    @abstractmethod
    def code(self) -> str:
        """Уникальный идентификатор метрики."""
        raise NotImplementedError

    @property
    @abstractmethod
    def kind(self) -> MetricKind:
        """Тип метрики: descriptive или predictive."""
        raise NotImplementedError

    @abstractmethod
    def calculate(
        self,
        query: MetricQuery,
        context: MetricContext,
    ) -> MetricResult:
        """Выполняет вычисление метрики."""
        raise NotImplementedError


class DescriptiveMetric(MetricCalculator, ABC):
    """Базовый класс описательных метрик."""

    @property
    def kind(self) -> MetricKind:
        return MetricKind.DESCRIPTIVE


class PredictiveMetric(MetricCalculator, ABC):
    """Базовый класс предиктивных метрик."""

    @property
    def kind(self) -> MetricKind:
        return MetricKind.PREDICTIVE
