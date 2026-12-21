from ..application.dashboard_registry import DashboardRegistry
from ..application.metric_service import MetricService
from ..domain.dashboards import (
    DashboardCode,
    DashboardDefinition,
    DashboardResult,
    WidgetDefinition,
    WidgetResult,
)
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

    def get_dashboard(self, code: DashboardCode, query) -> DashboardResult:
        """Возвращает сформированный дашборд по коду."""

    def get_widget(
        self, dashboard: DashboardResult, widget: WidgetDefinition, query
    ) -> WidgetResult:
        """Возвращает сформированный виджет."""

    def get_dashboard_definitions(self) -> tuple[DashboardDefinition, ...]:
        """Возвращает описания дашбордов."""
        return self.registry.get_all()
