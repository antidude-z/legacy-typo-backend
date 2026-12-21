
from __future__ import annotations

import math

from dataclasses import dataclass, field
from datetime import date, datetime, timezone
from decimal import Decimal
from typing import Mapping, TypeAlias

from ..periods import Granularity, ResolvedPeriod


NumericValue: TypeAlias = Decimal | int | float


def _validate_numeric(name: str, value: NumericValue) -> None:
    """Проверяет допустимость числового значения."""

    if isinstance(value, bool) or not isinstance(
        value,
        (Decimal, int, float),
    ):
        raise TypeError(f"{name} must be Decimal, int or float")

    if isinstance(value, Decimal) and not value.is_finite():
        raise ValueError(f"{name} must be finite")

    if isinstance(value, float) and not math.isfinite(value):
        raise ValueError(f"{name} must be finite")


def _validate_interval(
    lower_bound: NumericValue | None,
    upper_bound: NumericValue | None,
) -> None:
    """Проверяет границы доверительного интервала."""

    if (lower_bound is None) != (upper_bound is None):
        raise ValueError(
            "lower_bound and upper_bound must be provided together"
        )

    if lower_bound is not None and upper_bound is not None:
        _validate_numeric("lower_bound", lower_bound)
        _validate_numeric("upper_bound", upper_bound)

        if lower_bound > upper_bound:
            raise ValueError(
                "lower_bound must not exceed upper_bound"
            )


@dataclass(frozen=True, slots=True, kw_only=True)
class MetricResult:
    """Базовый результат вычисления аналитической метрики."""

    metric_code: str

    generated_at: datetime = field(
        default_factory=lambda: datetime.now(timezone.utc)
    )

    period: ResolvedPeriod | None = None

    metadata: Mapping[str, object] = field(
        default_factory=dict
    )

    def __post_init__(self) -> None:
        if not isinstance(self.metric_code, str):
            raise TypeError("metric_code must be a string")

        if not self.metric_code.strip():
            raise ValueError("metric_code must not be empty")

        if (
            self.generated_at.tzinfo is None
            or self.generated_at.utcoffset() is None
        ):
            raise ValueError(
                "generated_at must be timezone-aware"
            )

        if self.period is not None and not isinstance(
            self.period, ResolvedPeriod
        ):
            raise TypeError(
                "period must be ResolvedPeriod or None"
            )

        object.__setattr__(
            self,
            "metadata",
            dict(self.metadata),
        )


@dataclass(frozen=True, slots=True, kw_only=True)
class ScalarResult(MetricResult):
    """Результат в виде одного числового значения."""

    value: NumericValue

    unit: str | None = None
    label: str | None = None

    lower_bound: NumericValue | None = None
    upper_bound: NumericValue | None = None

    confidence_level: float | None = None

    def __post_init__(self) -> None:
        MetricResult.__post_init__(self)

        _validate_numeric("value", self.value)

        _validate_interval(
            self.lower_bound,
            self.upper_bound,
        )

        if self.confidence_level is not None:
            if not 0 < self.confidence_level < 1:
                raise ValueError(
                    "confidence_level must be between 0 and 1"
                )


@dataclass(frozen=True, slots=True, kw_only=True)
class TimeSeriesPoint:
    """Одна точка временного ряда."""

    timestamp: date | datetime
    value: NumericValue

    label: str | None = None

    lower_bound: NumericValue | None = None
    upper_bound: NumericValue | None = None

    def __post_init__(self) -> None:
        if not isinstance(self.timestamp, (date, datetime)):
            raise TypeError("timestamp must be date or datetime")

        if (
            isinstance(self.timestamp, datetime)
            and (
                self.timestamp.tzinfo is None
                or self.timestamp.utcoffset() is None
            )
        ):
            raise ValueError(
                "datetime timestamp must be timezone-aware"
            )

        _validate_numeric("value", self.value)

        _validate_interval(
            self.lower_bound,
            self.upper_bound,
        )


@dataclass(frozen=True, slots=True, kw_only=True)
class TimeSeriesResult(MetricResult):
    """Результат в виде временного ряда."""

    points: tuple[TimeSeriesPoint, ...]

    granularity: Granularity

    unit: str | None = None

    def __post_init__(self) -> None:
        MetricResult.__post_init__(self)

        if not isinstance(self.granularity, Granularity):
            object.__setattr__(
                self,
                "granularity",
                Granularity(self.granularity),
            )

        object.__setattr__(
            self,
            "points",
            tuple(self.points),
        )

        if any(
            not isinstance(point, TimeSeriesPoint)
            for point in self.points
        ):
            raise TypeError(
                "points must contain TimeSeriesPoint objects"
            )


@dataclass(frozen=True, slots=True, kw_only=True)
class RankingItem:
    """Один элемент рейтинга."""

    key: str | int
    label: str

    value: NumericValue
    rank: int

    unit: str | None = None

    lower_bound: NumericValue | None = None
    upper_bound: NumericValue | None = None

    metadata: Mapping[str, object] = field(
        default_factory=dict
    )

    def __post_init__(self) -> None:
        if isinstance(self.key, bool) or not isinstance(
            self.key, (str, int)
        ):
            raise TypeError("key must be str or int")

        if not self.label.strip():
            raise ValueError("label must not be empty")

        if self.rank <= 0:
            raise ValueError("rank must be positive")

        _validate_numeric("value", self.value)

        _validate_interval(
            self.lower_bound,
            self.upper_bound,
        )

        object.__setattr__(
            self,
            "metadata",
            dict(self.metadata),
        )


@dataclass(frozen=True, slots=True, kw_only=True)
class RankingResult(MetricResult):
    """Результат группировки и ранжирования."""

    items: tuple[RankingItem, ...]

    dimension: str
    measure: str

    limit: int

    def __post_init__(self) -> None:
        MetricResult.__post_init__(self)

        object.__setattr__(
            self,
            "items",
            tuple(self.items),
        )

        if any(
            not isinstance(item, RankingItem)
            for item in self.items
        ):
            raise TypeError(
                "items must contain RankingItem objects"
            )

        if not self.dimension.strip():
            raise ValueError("dimension must not be empty")

        if not self.measure.strip():
            raise ValueError("measure must not be empty")

        if self.limit <= 0:
            raise ValueError("limit must be positive")

        if len(self.items) > self.limit:
            raise ValueError(
                "items count cannot exceed limit"
            )


@dataclass(frozen=True, slots=True, kw_only=True)
class MatrixResult(MetricResult):
    """Результат в виде сводной таблицы."""

    columns: tuple[str, ...]

    rows: tuple[tuple[object, ...], ...]

    row_labels: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        MetricResult.__post_init__(self)

        object.__setattr__(
            self,
            "columns",
            tuple(self.columns),
        )

        object.__setattr__(
            self,
            "rows",
            tuple(tuple(row) for row in self.rows),
        )

        object.__setattr__(
            self,
            "row_labels",
            tuple(self.row_labels),
        )

        if any(
            len(row) != len(self.columns)
            for row in self.rows
        ):
            raise ValueError(
                "Every row must match the number of columns"
            )

        if self.row_labels and (
            len(self.row_labels) != len(self.rows)
        ):
            raise ValueError(
                "row_labels count must match rows count"
            )


@dataclass(frozen=True, slots=True, kw_only=True)
class QueueItem:
    """Заказ в очереди производственной машины."""

    order_id: int
    title: str
    status: str
    position: int

    customer_name: str | None = None
    queued_at: datetime | None = None
    estimated_completion_at: datetime | None = None

    def __post_init__(self) -> None:
        if self.order_id <= 0:
            raise ValueError("order_id must be positive")

        if self.position <= 0:
            raise ValueError("position must be positive")

        if not self.title.strip() or not self.status.strip():
            raise ValueError(
                "title and status must not be empty"
            )

        for field_name in (
            "queued_at",
            "estimated_completion_at",
        ):
            value = getattr(self, field_name)

            if value is not None and (
                value.tzinfo is None
                or value.utcoffset() is None
            ):
                raise ValueError(
                    f"{field_name} must be timezone-aware"
                )


@dataclass(frozen=True, slots=True, kw_only=True)
class QueueResult(MetricResult):
    """Результат получения производственной очереди."""

    items: tuple[QueueItem, ...]

    total: int
    page: int
    page_size: int

    def __post_init__(self) -> None:
        MetricResult.__post_init__(self)

        object.__setattr__(
            self,
            "items",
            tuple(self.items),
        )

        if any(
            not isinstance(item, QueueItem)
            for item in self.items
        ):
            raise TypeError(
                "items must contain QueueItem objects"
            )

        if self.total < 0:
            raise ValueError("total cannot be negative")

        if self.page < 1 or self.page_size < 1:
            raise ValueError(
                "page and page_size must be positive"
            )

        if len(self.items) > self.page_size:
            raise ValueError(
                "items count cannot exceed page_size"
            )


ForecastPrediction: TypeAlias = (
    ScalarResult
    | TimeSeriesResult
    | RankingResult
    | MatrixResult
)


@dataclass(frozen=True, slots=True, kw_only=True)
class ForecastResult(MetricResult):
    """
    Универсальный результат прогнозирования.

    prediction может содержать:
        ScalarResult     — прогноз числа;
        TimeSeriesResult — прогноз временного ряда;
        RankingResult    — прогноз топ-N;
        MatrixResult     — прогноз сводной таблицы.

    Доверительные интервалы задаются внутри соответствующих
    результатов, если модель их рассчитывает.
    """

    prediction: ForecastPrediction

    model_code: str
    model_version: str

    confidence_level: float | None = None

    def __post_init__(self) -> None:
        MetricResult.__post_init__(self)

        if not isinstance(
            self.prediction,
            (
                ScalarResult,
                TimeSeriesResult,
                RankingResult,
                MatrixResult,
            ),
        ):
            raise TypeError(
                "Unsupported forecast prediction type"
            )

        if self.prediction.metric_code != self.metric_code:
            raise ValueError(
                "Prediction metric_code must match ForecastResult"
            )

        if not self.model_code.strip():
            raise ValueError("model_code must not be empty")

        if not self.model_version.strip():
            raise ValueError("model_version must not be empty")

        if self.confidence_level is not None:
            if not 0 < self.confidence_level < 1:
                raise ValueError(
                    "confidence_level must be between 0 and 1"
                )
