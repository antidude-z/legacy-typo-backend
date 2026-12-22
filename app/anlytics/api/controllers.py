from ..application.dashboard_service import DashboardService
from ..application.metric_service import MetricService
from ..domain.dashboards import DashboardCode, DashboardResult
from ..domain.filters import MetricQuery


class AnalyticsController:
    """Контроллер модуля аналитики."""

    def __init__(
        self, dashboard_service: DashboardService, metric_service: MetricService
    ) -> None:
        self.dashboard_service = dashboard_service
        self.metric_service = metric_service

    def get_dashboard(
        self,
        code: DashboardCode,
        query: MetricQuery,
    ) -> DashboardResult:
        """Возвращает дашборд по коду."""

        return self.dashboard_service.get_dashboard(code, query)

    def get_metric(self, query: MetricQuery): ...

    def get_machine_metrics(self, query: MetricQuery): ...

    def get_material_metrics(self, query: MetricQuery): ...
