
from __future__ import annotations

from abc import ABC, abstractmethod
from decimal import Decimal

from ...domain.filters import MetricFilters
from ...domain.periods import ResolvedPeriod, Granularity
from ...domain.metrics.results import QueueItem, TimeSeriesPoint

from .types import Page


class MachineAnalyticsRepository(ABC):
    """Интерфейс чтения аналитических данных машин."""

    @abstractmethod
    def get_machine_queue(
        self,
        machine_id: int,
        page: int,
        page_size: int,
        filters: MetricFilters,
    ) -> Page[QueueItem]:
        """Очередь заказов конкретной машины."""
        raise NotImplementedError

    @abstractmethod
    def get_production_volume(
        self,
        period: ResolvedPeriod,
        machine_id: int,
        filters: MetricFilters,
    ) -> Decimal:
        """Общий тираж машины за период."""
        raise NotImplementedError

    @abstractmethod
    def get_production_volume_series(
        self,
        period: ResolvedPeriod,
        granularity: Granularity,
        machine_id: int,
        filters: MetricFilters,
    ) -> tuple[TimeSeriesPoint, ...]:
        """Тираж машины по временным интервалам."""
        raise NotImplementedError

    @abstractmethod
    def get_average_run_size(
        self,
        period: ResolvedPeriod,
        machine_id: int,
        filters: MetricFilters,
    ) -> Decimal:
        """Средний тираж одного производственного заказа."""
        raise NotImplementedError

    @abstractmethod
    def get_production_time_hours(
        self,
        period: ResolvedPeriod,
        machine_id: int,
        filters: MetricFilters,
    ) -> Decimal:
        """Фактическое время работы машины в часах."""
        raise NotImplementedError

    @abstractmethod
    def get_available_time_hours(
        self,
        period: ResolvedPeriod,
        machine_id: int,
        filters: MetricFilters,
    ) -> Decimal:
        """Доступное рабочее время машины в часах."""
        raise NotImplementedError
