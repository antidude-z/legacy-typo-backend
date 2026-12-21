
from __future__ import annotations

from abc import ABC, abstractmethod

from ...domain.filters import MetricFilters
from ...domain.periods import ResolvedPeriod

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from ...domain.forecasting.dataset import ForecastDataset


class ForecastDatasetRepository(ABC):
    """Интерфейс получения исторических данных для обучения моделей."""

    @abstractmethod
    def get_history(
        self,
        metric_code: str,
        period: ResolvedPeriod,
        filters: MetricFilters,
    ) -> ForecastDataset:
        """
        Получение исторических данных для конкретного прогноза.

        Формирование признаков выполняется отдельно
        в FeatureBuilder.
        """
        raise NotImplementedError

    @abstractmethod
    def save_dataset(
        self,
        dataset: ForecastDataset,
    ) -> None:
        """Сохранение подготовленного набора данных, если требуется."""
        raise NotImplementedError
