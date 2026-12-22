from dataclasses import dataclass

from ..ports.forecasting import ForecastingPort
from ..ports.repositories.counterparties import (
    CounterpartyAnalyticsRepository,
)
from ..ports.repositories.finance import FinanceAnalyticsRepository
from ..ports.repositories.machines import MachineAnalyticsRepository
from ..ports.repositories.materials import MaterialAnalyticsRepository
from ..ports.repositories.orders import OrderAnalyticsRepository


@dataclass(frozen=True, slots=True)
class MetricRepositories:
    """Набор портов, доступных калькуляторам метрик."""

    orders: OrderAnalyticsRepository
    finance: FinanceAnalyticsRepository
    machines: MachineAnalyticsRepository
    materials: MaterialAnalyticsRepository
    counterparties: CounterpartyAnalyticsRepository
    forecasting: ForecastingPort
