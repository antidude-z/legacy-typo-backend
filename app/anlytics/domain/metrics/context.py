
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import TYPE_CHECKING

from ..filters import MetricFilters
from ..periods import ResolvedPeriod

if TYPE_CHECKING:
    from ...ports.forecasting import ForecastingPort

    from ...ports.repositories.orders import (
        OrderAnalyticsRepository,
    )
    from ...ports.repositories.finance import (
        FinanceAnalyticsRepository,
    )
    from ...ports.repositories.machines import (
        MachineAnalyticsRepository,
    )
    from ...ports.repositories.materials import (
        MaterialAnalyticsRepository,
    )
    from ...ports.repositories.counterparties import (
        CounterpartyAnalyticsRepository,
    )


@dataclass(frozen=True, slots=True)
class MetricContext:
    """
    Контекст выполнения аналитической метрики.

    Все зависимости внедряются извне через Dependency Injection.

    Класс не создает подключения к БД и не содержит
    бизнес-логику расчёта показателей.
    """

    period: ResolvedPeriod | None

    filters: MetricFilters

    orders: OrderAnalyticsRepository

    finance: FinanceAnalyticsRepository

    machines: MachineAnalyticsRepository

    materials: MaterialAnalyticsRepository

    counterparties: CounterpartyAnalyticsRepository

    forecasting: ForecastingPort

    as_of: datetime = field(
        default_factory=lambda: datetime.now(timezone.utc)
    )

    def __post_init__(self) -> None:
        if self.period is not None and not isinstance(
            self.period,
            ResolvedPeriod,
        ):
            raise TypeError(
                "period must be ResolvedPeriod or None"
            )

        if not isinstance(self.filters, MetricFilters):
            raise TypeError(
                "filters must be MetricFilters"
            )

        if (
            self.as_of.tzinfo is None
            or self.as_of.utcoffset() is None
        ):
            raise ValueError(
                "as_of must be timezone-aware"
            )
