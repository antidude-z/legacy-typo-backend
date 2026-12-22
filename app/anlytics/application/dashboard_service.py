from ..application.dashboard_registry import DashboardRegistry
from ..application.metric_service import MetricService
from ..domain.dashboard_query import DashboardQuery
from ..domain.dashboards import (
    DashboardCode,
    DashboardDefinition,
    DashboardResult,
    WidgetDefinition,
    WidgetResult,
)
from ..domain.filters import MetricQuery
from ..infrastructure.cache.analytics_cache import AnalyticsCache


class DashboardService:
    def __init__(
        self,
        registry: DashboardRegistry,
        metric_service: MetricService,
        cache: AnalyticsCache,
    ) -> None:
        self.registry = registry
        self.metric_service = metric_service
        self.cache = cache

    def get_dashboard(
        self,
        code: DashboardCode,
        query: DashboardQuery,
    ) -> DashboardResult:
        """
        Возвращает сформированный дашборд по коду.

        :param code: Код дашборда
        :param query: Запрос на формирование дашборда
        """

        definition = self.registry.get(code)
        cache_key = self._cache_key(definition.code, query)
        cached = self.cache.get(cache_key)
        if cached is not None:
            if not isinstance(cached, DashboardResult):
                raise TypeError("Analytics cache contains an invalid dashboard")
            return cached

        resolved_period = self.metric_service.resolve_period(query.period)
        dashboard = DashboardResult(
            code=definition.code,
            title=definition.title,
            widgets=(),
            period=resolved_period,
            filters=query.filters,
        )

        widgets = tuple(
            self.get_widget(dashboard, widget, query)
            for widget in definition.widgets
            if widget.enabled
        )

        result = DashboardResult(
            code=definition.code,
            title=definition.title,
            widgets=widgets,
            period=resolved_period,
            filters=query.filters,
        )
        self.cache.set(cache_key, result, ttl=300)
        return result

    def get_widget(
        self,
        dashboard: DashboardResult,
        widget: WidgetDefinition,
        query: DashboardQuery,
    ) -> WidgetResult:
        """
        Возвращает сформированный виджет.

        :param dashboard: Сформированный дашборд
        :param widget: Конфигурация виджета
        :param query: Запрос на формирование дашборда
        """

        if dashboard.period is not None and query.period is None:
            raise ValueError("Dashboard period requires a query period")

        metric_query = MetricQuery(
            metric_code=str(widget.metric_code),
            period=query.period if widget.period_required else None,
            filters=query.filters,
            parameters=widget.parameters,
        )
        result = self.metric_service.calculate(metric_query)

        return WidgetResult(
            code=widget.code,
            title=widget.title,
            metric_code=str(widget.metric_code),
            visualization=widget.visualization,
            position=widget.position,
            result=result,
        )

    @staticmethod
    def _cache_key(
        code: DashboardCode,
        query: DashboardQuery,
    ) -> tuple[object, ...]:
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
        return ("dashboard", str(code), period_key, filters_key)

    def get_dashboard_definitions(self) -> tuple[DashboardDefinition, ...]:
        """Возвращает описания дашбордов."""
        return self.registry.get_all()
