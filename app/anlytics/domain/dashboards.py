
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import StrEnum
from typing import Mapping

from .filters import MetricFilters
from .metrics.codes import MetricCode
from .metrics.results import MetricResult
from .periods import ResolvedPeriod


class DashboardCode(StrEnum):
    """Идентификаторы дашбордов."""

    GENERAL = "general"
    MACHINES = "machines"
    MATERIALS = "materials"


class VisualizationType(StrEnum):
    """Тип визуализации виджета."""

    NUMBER = "number"
    LINE = "line"
    TABLE = "table"
    MATRIX = "matrix"
    QUEUE = "queue"


@dataclass(frozen=True, slots=True, kw_only=True)
class WidgetDefinition:
    """Конфигурация отдельного виджета."""

    code: str
    title: str

    metric_code: str | MetricCode

    visualization: VisualizationType

    position: int

    parameters: Mapping[str, object] = field(
        default_factory=dict
    )

    period_required: bool = True
    enabled: bool = True

    def __post_init__(self) -> None:
        if not self.code.strip():
            raise ValueError("Widget code must not be empty")

        if not self.title.strip():
            raise ValueError("Widget title must not be empty")

        metric_code = str(self.metric_code).strip()

        if not metric_code:
            raise ValueError(
                "Widget metric_code must not be empty"
            )

        object.__setattr__(
            self,
            "metric_code",
            metric_code,
        )

        if not isinstance(self.visualization, VisualizationType):
            object.__setattr__(
                self,
                "visualization",
                VisualizationType(self.visualization),
            )

        if self.position < 0:
            raise ValueError(
                "Widget position cannot be negative"
            )

        object.__setattr__(
            self,
            "parameters",
            dict(self.parameters),
        )


@dataclass(frozen=True, slots=True, kw_only=True)
class DashboardDefinition:
    """Описание структуры дашборда."""

    code: DashboardCode
    title: str

    widgets: tuple[WidgetDefinition, ...]

    description: str | None = None

    def __post_init__(self) -> None:
        if not isinstance(self.code, DashboardCode):
            object.__setattr__(
                self,
                "code",
                DashboardCode(self.code),
            )

        if not self.title.strip():
            raise ValueError(
                "Dashboard title must not be empty"
            )

        widgets = tuple(self.widgets)

        if any(
            not isinstance(widget, WidgetDefinition)
            for widget in widgets
        ):
            raise TypeError(
                "widgets must contain WidgetDefinition objects"
            )

        codes = [widget.code for widget in widgets]
        positions = [widget.position for widget in widgets]

        if len(codes) != len(set(codes)):
            raise ValueError(
                "Widget codes must be unique within a dashboard"
            )

        if len(positions) != len(set(positions)):
            raise ValueError(
                "Widget positions must be unique within a dashboard"
            )

        # Гарантируем одинаковый порядок отображения виджетов.
        widgets = tuple(
            sorted(widgets, key=lambda widget: widget.position)
        )

        object.__setattr__(self, "widgets", widgets)


@dataclass(frozen=True, slots=True, kw_only=True)
class WidgetResult:
    """Результат расчёта конкретного виджета."""

    code: str
    title: str

    metric_code: str

    visualization: VisualizationType

    position: int

    result: MetricResult

    def __post_init__(self) -> None:
        for field_name in ("code", "title", "metric_code"):
            value = getattr(self, field_name)

            if not isinstance(value, str) or not value.strip():
                raise ValueError(
                    f"{field_name} must be a non-empty string"
                )

        if not isinstance(self.visualization, VisualizationType):
            object.__setattr__(
                self,
                "visualization",
                VisualizationType(self.visualization),
            )

        if not isinstance(self.result, MetricResult):
            raise TypeError(
                "result must inherit from MetricResult"
            )

        if self.result.metric_code != self.metric_code:
            raise ValueError(
                "Widget metric_code must match result metric_code"
            )

        if self.position < 0:
            raise ValueError(
                "Widget position cannot be negative"
            )


@dataclass(frozen=True, slots=True, kw_only=True)
class DashboardResult:
    """Полный результат формирования дашборда."""

    code: DashboardCode

    title: str

    widgets: tuple[WidgetResult, ...]

    period: ResolvedPeriod | None = None

    filters: MetricFilters = field(
        default_factory=MetricFilters
    )

    generated_at: datetime = field(
        default_factory=lambda: datetime.now(timezone.utc)
    )

    def __post_init__(self) -> None:
        if not isinstance(self.code, DashboardCode):
            object.__setattr__(
                self,
                "code",
                DashboardCode(self.code),
            )

        if not self.title.strip():
            raise ValueError(
                "Dashboard title must not be empty"
            )

        widgets = tuple(self.widgets)

        if any(
            not isinstance(widget, WidgetResult)
            for widget in widgets
        ):
            raise TypeError(
                "widgets must contain WidgetResult objects"
            )

        codes = [widget.code for widget in widgets]

        if len(codes) != len(set(codes)):
            raise ValueError(
                "Widget codes must be unique within a dashboard"
            )

        object.__setattr__(
            self,
            "widgets",
            tuple(
                sorted(widgets, key=lambda widget: widget.position)
            ),
        )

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
            self.generated_at.tzinfo is None
            or self.generated_at.utcoffset() is None
        ):
            raise ValueError(
                "generated_at must be timezone-aware"
            )
