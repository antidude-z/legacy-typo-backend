from app.anlytics.application.dashboard_service import DashboardService
from app.anlytics.application.metric_service import MetricService
from app.anlytics.domain.dashboards import DashboardCode, DashboardResult
from app.anlytics.domain.filters import MetricQuery


class AnalyticsController:
    """Контроллер модуля аналитики."""

    def __init__(
        self, dashboard_service: DashboardService, metric_service: MetricService
    ) -> None:
        self.dashboard_service = dashboard_service
        self.metric_service = metric_service

    def get_dashboard(code: DashboardCode, query) -> DashboardResult:
        """Возвращает дашборд по коду."""

    def get_metric(query: MetricQuery): ...

    def get_machine_metrics(query: MetricQuery): ...

    def get_material_metrics(query: MetricQuery): ...
