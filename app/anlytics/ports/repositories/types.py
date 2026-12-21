
from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal
from enum import StrEnum
from typing import Generic, TypeVar


T = TypeVar("T")


class AggregationMeasure(StrEnum):
    """Допустимые показатели для группировки."""

    ORDER_AMOUNT = "order_amount"
    ORDER_COUNT = "order_count"
    PRINT_RUN = "print_run"
    MATERIAL_QUANTITY = "material_quantity"


@dataclass(frozen=True, slots=True)
class Page(Generic[T]):
    """Результат постраничной выборки."""

    items: tuple[T, ...]
    total: int
    page: int
    page_size: int

    def __post_init__(self) -> None:
        if self.total < 0:
            raise ValueError("total cannot be negative")

        if self.page < 1 or self.page_size < 1:
            raise ValueError("Invalid pagination")

        if len(self.items) > self.page_size:
            raise ValueError(
                "items count cannot exceed page_size"
            )


@dataclass(frozen=True, slots=True)
class RepeatOrderStats:
    """Агрегированная статистика повторных заказов."""

    total_orders: int
    repeat_orders: int

    unique_customers: int
    returning_customers: int

    def __post_init__(self) -> None:
        if self.total_orders < 0 or self.repeat_orders < 0:
            raise ValueError("Order counts cannot be negative")

        if self.repeat_orders > self.total_orders:
            raise ValueError(
                "repeat_orders cannot exceed total_orders"
            )

        if self.unique_customers < 0:
            raise ValueError("unique_customers cannot be negative")

        if self.returning_customers > self.unique_customers:
            raise ValueError(
                "returning_customers cannot exceed unique_customers"
            )


@dataclass(frozen=True, slots=True)
class CounterpartyOrderStats:
    """Статистика заказов отдельного контрагента."""

    customer_id: int
    customer_name: str

    total_orders: int
    repeat_orders: int

    customer_group_id: int | None = None

    def __post_init__(self) -> None:
        if self.customer_id <= 0:
            raise ValueError("customer_id must be positive")

        if self.total_orders < 0 or self.repeat_orders < 0:
            raise ValueError("Order counts cannot be negative")

        if self.repeat_orders > self.total_orders:
            raise ValueError(
                "repeat_orders cannot exceed total_orders"
            )


@dataclass(frozen=True, slots=True)
class CounterpartyGroup:
    """Группа контрагентов."""

    id: int
    name: str

    def __post_init__(self) -> None:
        if self.id <= 0:
            raise ValueError("Group id must be positive")

        if not self.name.strip():
            raise ValueError("Group name must not be empty")


@dataclass(frozen=True, slots=True)
class MaterialConsumption:
    """Количество потреблённого материала."""

    material_id: int
    material_name: str

    quantity: Decimal
    unit: str

    def __post_init__(self) -> None:
        if self.material_id <= 0:
            raise ValueError("material_id must be positive")

        if not self.material_name.strip():
            raise ValueError("material_name must not be empty")

        if not self.quantity.is_finite() or self.quantity < 0:
            raise ValueError(
                "quantity must be finite and non-negative"
            )

        if not self.unit.strip():
            raise ValueError("unit must not be empty")
