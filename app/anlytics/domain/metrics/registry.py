
from __future__ import annotations

from collections.abc import Iterable

from .base import MetricCalculator
from .codes import MetricKind


class MetricRegistryError(Exception):
    """Базовая ошибка реестра метрик."""


class DuplicateMetricError(MetricRegistryError):
    """Метрика с таким кодом уже зарегистрирована."""


class MetricNotFoundError(MetricRegistryError):
    """Метрика с указанным кодом не найдена."""


class MetricRegistry:
    """
    Реестр описательных и предиктивных метрик.

    Регистрация обычно выполняется при запуске приложения.
    """

    def __init__(
        self,
        metrics: Iterable[MetricCalculator] = (),
    ) -> None:
        self._metrics: dict[str, MetricCalculator] = {}

        self.register_many(metrics)

    @staticmethod
    def _normalize_code(code: str) -> str:
        normalized = str(code).strip()

        if not normalized:
            raise ValueError("Metric code must not be empty")

        return normalized

    def register(self, metric: MetricCalculator) -> None:
        """Регистрирует одну метрику."""

        if not isinstance(metric, MetricCalculator):
            raise TypeError(
                "metric must inherit from MetricCalculator"
            )

        code = self._normalize_code(metric.code)

        if code in self._metrics:
            raise DuplicateMetricError(
                f"Metric '{code}' is already registered"
            )

        if not isinstance(metric.kind, MetricKind):
            raise TypeError(
                f"Metric '{code}' has invalid metric kind"
            )

        self._metrics[code] = metric

    def register_many(
        self,
        metrics: Iterable[MetricCalculator],
    ) -> None:
        """Регистрирует несколько метрик атомарно."""

        prepared: dict[str, MetricCalculator] = {}

        for metric in metrics:
            if not isinstance(metric, MetricCalculator):
                raise TypeError(
                    "All metrics must inherit from MetricCalculator"
                )

            code = self._normalize_code(metric.code)

            if not isinstance(metric.kind, MetricKind):
                raise TypeError(
                    f"Metric '{code}' has invalid metric kind"
                )

            if code in self._metrics or code in prepared:
                raise DuplicateMetricError(
                    f"Metric '{code}' is already registered"
                )

            prepared[code] = metric

        self._metrics.update(prepared)

    def get(self, code: str) -> MetricCalculator:
        """Возвращает метрику по её коду."""

        normalized = self._normalize_code(code)

        try:
            return self._metrics[normalized]
        except KeyError as exc:
            raise MetricNotFoundError(
                f"Metric '{normalized}' was not found"
            ) from exc

    def get_all(
        self,
        kind: MetricKind | None = None,
    ) -> tuple[MetricCalculator, ...]:
        """Возвращает все метрики или метрики определённого типа."""

        if kind is not None and not isinstance(kind, MetricKind):
            kind = MetricKind(kind)

        metrics = self._metrics.values()

        if kind is not None:
            metrics = (
                metric
                for metric in metrics
                if metric.kind == kind
            )

        return tuple(metrics)

    def exists(self, code: str) -> bool:
        """Проверяет наличие метрики."""

        return self._normalize_code(code) in self._metrics

    def __len__(self) -> int:
        return len(self._metrics)
