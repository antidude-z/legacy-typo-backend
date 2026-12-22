from collections.abc import Hashable, Iterable

from ..domain.filters import MetricQuery
from ..domain.metrics.context import MetricContext
from ..domain.metrics.registry import MetricRegistry
from ..domain.metrics.results import MetricResult
from ..domain.periods import PeriodResolver, PeriodSpec, ResolvedPeriod
from ..infrastructure.cache.analytics_cache import AnalyticsCache
from .metric_repositories import MetricRepositories


class MetricService:
    """Класс сервиса метрик."""

    def __init__(
        self,
        registry: MetricRegistry,
        period_resolver: PeriodResolver,
        cache: AnalyticsCache,
        repositories: MetricRepositories,
    ) -> None:
        self.registry = registry
        self.period_resolver = period_resolver
        self.cache = cache
        self.repositories = repositories

    def calculate(self, query: MetricQuery) -> MetricResult:
        """Считает метрику по запросу."""

        self.validate_query(query)
        cache_key = self._cache_key(query)
        cached = self.cache.get(cache_key)
        if cached is not None:
            if not isinstance(cached, MetricResult):
                raise TypeError("Analytics cache contains an invalid result")
            return cached

        resolved_period = self.resolve_period(query.period)
        context = MetricContext(
            period=resolved_period,
            filters=query.filters,
            orders=self.repositories.orders,
            finance=self.repositories.finance,
            machines=self.repositories.machines,
            materials=self.repositories.materials,
            counterparties=self.repositories.counterparties,
            forecasting=self.repositories.forecasting,
        )
        calculator = self.registry.get(query.metric_code)
        result = calculator.calculate(query, context)
        if not isinstance(result, MetricResult):
            raise TypeError("Metric calculator must return MetricResult")

        self.cache.set(cache_key, result, ttl=300)
        return result

    def calculate_many(
        self,
        queries: Iterable[MetricQuery],
    ) -> list[MetricResult]:
        """Считает метрики для набора запросов."""

        return [self.calculate(query) for query in queries]

    def validate_query(self, query: MetricQuery) -> None:
        """
        Валидирует запрос.

        Бросает исключение, если запрос невалиден.
        """

        if not isinstance(query, MetricQuery):
            raise TypeError("query must be MetricQuery")

        # Проверка наличия метрики с кодом metric_code в регистре
        self.registry.get(query.metric_code)

    def resolve_period(
        self,
        period: PeriodSpec | None,
    ) -> ResolvedPeriod | None:
        """Преобразует пользовательский период в интервал домена."""

        if period is None:
            return None
        return self.period_resolver.resolve(period)

    @staticmethod
    def _cache_key(query: MetricQuery) -> Hashable:
        """Формирует ключ кэша из всех параметров запроса."""

        period = query.period
        period_key = (
            None
            if period is None
            else (
                period.period_type,
                period.start_date,
                period.end_date,
                period.reference_date,
                period.timezone,
                period.granularity,
            )
        )
        filters = query.filters
        filters_key = (
            filters.customer_ids,
            filters.customer_group_ids,
            filters.machine_ids,
            filters.material_ids,
            filters.paper_type_ids,
            filters.order_types,
            filters.order_status_ids,
            filters.currency,
            filters.include_deleted,
        )
        parameters_key = MetricService._freeze(query.parameters)
        return (
            "metric",
            query.metric_code,
            period_key,
            filters_key,
            parameters_key,
            query.limit,
            query.sort_by,
        )

    @staticmethod
    def _freeze(value: object) -> object:
        """Преобразует вложенные параметры в хешируемое представление."""

        if isinstance(value, dict):
            return tuple(
                sorted(
                    (
                        (
                            MetricService._freeze(key),
                            MetricService._freeze(item),
                        )
                        for key, item in value.items()
                    ),
                    key=repr,
                )
            )

        if isinstance(value, (list, tuple)):
            return tuple(MetricService._freeze(item) for item in value)

        if isinstance(value, set):
            return frozenset(MetricService._freeze(item) for item in value)

        try:
            hash(value)
        except TypeError:
            return repr(value)
        return value
