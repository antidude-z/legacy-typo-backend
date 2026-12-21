
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Mapping

from .periods import PeriodSpec


@dataclass(frozen=True, slots=True)
class MetricFilters:
    """Общие фильтры описательной и предиктивной аналитики."""

    customer_ids: tuple[int, ...] = ()
    customer_group_ids: tuple[int, ...] = ()

    machine_ids: tuple[int, ...] = ()
    material_ids: tuple[int, ...] = ()
    paper_type_ids: tuple[int, ...] = ()

    order_types: tuple[str, ...] = ()
    order_status_ids: tuple[int, ...] = ()

    currency: str | None = None
    include_deleted: bool = False

    def __post_init__(self) -> None:
        id_fields = (
            "customer_ids",
            "customer_group_ids",
            "machine_ids",
            "material_ids",
            "paper_type_ids",
            "order_status_ids",
        )

        for field_name in id_fields:
            values = tuple(dict.fromkeys(getattr(self, field_name)))

            if any(
                not isinstance(value, int)
                or isinstance(value, bool)
                or value <= 0
                for value in values
            ):
                raise ValueError(
                    f"{field_name} must contain positive integers"
                )

            object.__setattr__(self, field_name, values)

        order_types = tuple(
            dict.fromkeys(self.order_types)
        )

        if any(
            not isinstance(value, str) or not value.strip()
            for value in order_types
        ):
            raise ValueError(
                "order_types must contain non-empty strings"
            )

        object.__setattr__(
            self,
            "order_types",
            tuple(value.strip() for value in order_types),
        )

        if self.currency is not None:
            currency = self.currency.strip().upper()

            if len(currency) != 3 or not currency.isalpha():
                raise ValueError(
                    "currency must be a three-letter currency code"
                )

            object.__setattr__(self, "currency", currency)


@dataclass(frozen=True, slots=True)
class MetricQuery:
    """
    Универсальный запрос на вычисление метрики.

    period может быть None для моментальных показателей,
    например количества заказов в работе на текущий момент.
    """

    metric_code: str

    period: PeriodSpec | None = None

    filters: MetricFilters = field(
        default_factory=MetricFilters
    )

    parameters: Mapping[str, Any] = field(
        default_factory=dict
    )

    limit: int | None = None
    sort_by: str | None = None

    def __post_init__(self) -> None:
        if not isinstance(self.metric_code, str):
            raise TypeError("metric_code must be a string")

        metric_code = self.metric_code.strip()

        if not metric_code:
            raise ValueError("metric_code must not be empty")

        object.__setattr__(self, "metric_code", metric_code)

        if self.period is not None and not isinstance(
            self.period, PeriodSpec
        ):
            raise TypeError("period must be PeriodSpec or None")

        if not isinstance(self.filters, MetricFilters):
            raise TypeError("filters must be MetricFilters")

        if self.limit is not None:
            if (
                not isinstance(self.limit, int)
                or isinstance(self.limit, bool)
                or self.limit <= 0
            ):
                raise ValueError(
                    "limit must be a positive integer"
                )

        if self.sort_by is not None:
            sort_by = self.sort_by.strip()

            if not sort_by:
                raise ValueError("sort_by must not be empty")

            object.__setattr__(self, "sort_by", sort_by)

        object.__setattr__(
            self,
            "parameters",
            dict(self.parameters),
        )
