from ..domain.metrics.registry import MetricRegistry
from ..domain.metrics.results import MetricResult
from ..domain.periods import PeriodResolver
from ..infrastructure.cache.analytics_cache import AnalyticsCache


class MetricService:
    """Класс сервиса метрик."""

    def __init__(
        self,
        registry: MetricRegistry,
        period_resolver: PeriodResolver,
        # repositories: MetricRepositories,
        cache: AnalyticsCache,
    ) -> None:
        self.registry = registry
        self.period_resolver = period_resolver
        # self.repositories = repositories
        self.cache = cache

    def calculate(query) -> MetricResult:
        """Считает метрику по запросу."""

    def calculate_many(queries) -> list[MetricResult]:
        """Считает метрики для набора запросов."""

    def validate_query(query) -> None:
        """
        Валидирует запрос.

        Бросает исключения, если запрос невалиден(?)
        """
