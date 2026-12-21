
from __future__ import annotations

from abc import ABC, abstractmethod

from ...domain.filters import MetricFilters
from ...domain.periods import ResolvedPeriod
from ...domain.metrics.results import RankingItem

from .types import (
    AggregationMeasure,
    CounterpartyGroup,
    CounterpartyOrderStats,
)


class CounterpartyAnalyticsRepository(ABC):
    """Интерфейс чтения аналитических данных контрагентов."""

    @abstractmethod
    def get_counterparty_groups(
        self,
    ) -> tuple[CounterpartyGroup, ...]:
        """Получение групп контрагентов."""
        raise NotImplementedError

    @abstractmethod
    def get_repeat_order_stats_by_counterparty(
        self,
        period: ResolvedPeriod,
        filters: MetricFilters,
    ) -> tuple[CounterpartyOrderStats, ...]:
        """Статистика повторных заказов по контрагентам."""
        raise NotImplementedError

    @abstractmethod
    def aggregate_orders_by_counterparty(
        self,
        period: ResolvedPeriod,
        measure: AggregationMeasure,
        filters: MetricFilters,
        limit: int = 5,
    ) -> tuple[RankingItem, ...]:
        """Рейтинг контрагентов по заказам."""
        raise NotImplementedError

    @abstractmethod
    def aggregate_orders_by_group(
        self,
        period: ResolvedPeriod,
        measure: AggregationMeasure,
        filters: MetricFilters,
        limit: int = 5,
    ) -> tuple[RankingItem, ...]:
        """Рейтинг групп контрагентов по заказам."""
        raise NotImplementedError
