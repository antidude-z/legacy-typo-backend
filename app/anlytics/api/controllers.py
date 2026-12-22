from ..application.dashboard_service import DashboardService
from ..application.metric_service import MetricService
from ..domain.dashboard_query import DashboardQuery
from ..domain.dashboards import DashboardCode, DashboardResult
from ..domain.filters import MetricQuery
from ..domain.metrics.results import MetricResult


class AnalyticsController:
    """Контроллер модуля аналитики."""

    def __init__(
        self, dashboard_service: DashboardService, metric_service: MetricService
    ) -> None:
        self.dashboard_service = dashboard_service
        self.metric_service = metric_service

    def get_dashboard(
        self, code: DashboardCode, query: DashboardQuery
    ) -> DashboardResult:
        """Возвращает дашборд по коду."""

        return self.dashboard_service.get_dashboard(code, query)

    def get_metric(self, query: MetricQuery) -> MetricResult:
        """Считает метрику по запросу."""

        return self.metric_service.calculate(query)

    def get_machine_metrics(self, query):
        """Считает дескриптивные метрики машин."""

    def get_material_metrics(self, query):
        """Считает дескриптивные метрики материалов."""
