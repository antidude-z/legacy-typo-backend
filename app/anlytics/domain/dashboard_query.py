from __future__ import annotations

from dataclasses import dataclass, field

from .filters import MetricFilters
from .periods import PeriodSpec


@dataclass(frozen=True, slots=True)
class DashboardQuery:
    """
    Запрос на формирование дашборда.

    period может быть None для моментальных показателей,
    например количества заказов в работе на текущий момент.
    """

    period: PeriodSpec | None = None

    filters: MetricFilters = field(default_factory=MetricFilters)

    def __post_init__(self) -> None:
        if self.period is not None and not isinstance(self.period, PeriodSpec):
            raise TypeError("period must be PeriodSpec or None")

        if not isinstance(self.filters, MetricFilters):
            raise TypeError("filters must be MetricFilters")
