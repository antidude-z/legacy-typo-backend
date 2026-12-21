
from __future__ import annotations

from abc import ABC, abstractmethod

from ...domain.filters import MetricFilters
from ...domain.periods import ResolvedPeriod, Granularity
from ...domain.metrics.results import RankingItem, TimeSeriesPoint

from .types import AggregationMeasure, RepeatOrderStats


class OrderAnalyticsRepository(ABC):
    """Интерфейс чтения аналитических данных заказов."""

    @abstractmethod
    def count_orders(
        self,
        period: ResolvedPeriod,
        filters: MetricFilters,
    ) -> int:
        """Количество заказов за период."""
        raise NotImplementedError

    @abstractmethod
    def get_order_frequency(
        self,
        period: ResolvedPeriod,
        granularity: Granularity,
        filters: MetricFilters,
    ) -> tuple[TimeSeriesPoint, ...]:
        """Количество заказов по временным интервалам."""
        raise NotImplementedError

    @abstractmethod
    def get_repeat_order_stats(
        self,
        period: ResolvedPeriod,
        filters: MetricFilters,
    ) -> RepeatOrderStats:
        """Статистика повторных заказов."""
        raise NotImplementedError

    @abstractmethod
    def count_in_progress(
        self,
        filters: MetricFilters,
    ) -> int:
        """Количество заказов в работе на текущий момент."""
        raise NotImplementedError

    @abstractmethod
    def aggregate_orders_by_category(
        self,
        period: ResolvedPeriod,
        measure: AggregationMeasure,
        filters: MetricFilters,
        limit: int = 5,
    ) -> tuple[RankingItem, ...]:
        """Группировка заказов по категории и ранжирование."""
        raise NotImplementedError
