
from __future__ import annotations

from abc import ABC, abstractmethod

from ...domain.filters import MetricFilters
from ...domain.periods import ResolvedPeriod
from ...domain.metrics.results import RankingItem

from .types import AggregationMeasure, MaterialConsumption


class MaterialAnalyticsRepository(ABC):
    """Интерфейс чтения аналитических данных материалов."""

    @abstractmethod
    def get_material_consumption(
        self,
        period: ResolvedPeriod,
        filters: MetricFilters,
    ) -> tuple[MaterialConsumption, ...]:
        """Потребление каждого материала за период."""
        raise NotImplementedError

    @abstractmethod
    def get_consumption_by_machine(
        self,
        period: ResolvedPeriod,
        machine_id: int,
        filters: MetricFilters,
    ) -> tuple[MaterialConsumption, ...]:
        """Потребление материалов конкретной машиной."""
        raise NotImplementedError

    @abstractmethod
    def aggregate_materials(
        self,
        period: ResolvedPeriod,
        measure: AggregationMeasure,
        filters: MetricFilters,
        limit: int = 5,
    ) -> tuple[RankingItem, ...]:
        """
        Рейтинг материалов.

        Для MATERIAL_QUANTITY нельзя суммировать разные
        единицы измерения в одну величину.
        """
        raise NotImplementedError

    @abstractmethod
    def aggregate_paper_types(
        self,
        period: ResolvedPeriod,
        measure: AggregationMeasure,
        filters: MetricFilters,
        limit: int = 5,
    ) -> tuple[RankingItem, ...]:
        """Рейтинг типов бумаги."""
        raise NotImplementedError
