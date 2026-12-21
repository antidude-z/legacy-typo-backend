
from __future__ import annotations

from abc import ABC, abstractmethod
from decimal import Decimal

from ...domain.filters import MetricFilters
from ...domain.periods import ResolvedPeriod, Granularity
from ...domain.metrics.results import TimeSeriesPoint


class FinanceAnalyticsRepository(ABC):
    """Интерфейс чтения аналитических финансовых данных."""

    @abstractmethod
    def get_revenue(
        self,
        period: ResolvedPeriod,
        filters: MetricFilters,
    ) -> Decimal:
        """Выручка за период."""
        raise NotImplementedError

    @abstractmethod
    def get_payments_series(
        self,
        period: ResolvedPeriod,
        granularity: Granularity,
        filters: MetricFilters,
    ) -> tuple[TimeSeriesPoint, ...]:
        """Фактически полученные платежи по временным интервалам."""
        raise NotImplementedError

    @abstractmethod
    def get_expenses(
        self,
        period: ResolvedPeriod,
        filters: MetricFilters,
    ) -> Decimal:
        """Расходы за период без налоговых расходов."""
        raise NotImplementedError

    @abstractmethod
    def get_tax_expenses(
        self,
        period: ResolvedPeriod,
        filters: MetricFilters,
    ) -> Decimal:
        """Налоговые расходы за период."""
        raise NotImplementedError

    @abstractmethod
    def get_fixed_costs(
        self,
        period: ResolvedPeriod,
        filters: MetricFilters,
    ) -> Decimal:
        """Постоянные расходы."""
        raise NotImplementedError

    @abstractmethod
    def get_variable_costs(
        self,
        period: ResolvedPeriod,
        filters: MetricFilters,
    ) -> Decimal:
        """Переменные расходы."""
        raise NotImplementedError

    @abstractmethod
    def get_machine_revenue(
        self,
        period: ResolvedPeriod,
        machine_id: int,
        filters: MetricFilters,
    ) -> Decimal:
        """Выручка, относимая к конкретной машине."""
        raise NotImplementedError

    @abstractmethod
    def get_machine_direct_costs(
        self,
        period: ResolvedPeriod,
        machine_id: int,
        filters: MetricFilters,
    ) -> Decimal:
        """Прямые затраты конкретной машины."""
        raise NotImplementedError
