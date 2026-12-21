
from enum import StrEnum


class MetricKind(StrEnum):
    """Тип аналитической метрики."""

    DESCRIPTIVE = "descriptive"
    PREDICTIVE = "predictive"


class MetricCode(StrEnum):
    """Единый справочник идентификаторов метрик."""

    # Общие данные: описательная аналитика

    NET_PROFIT = "net_profit"
    REVENUE = "revenue"
    PAYMENTS = "payments"
    ORDER_FREQUENCY = "order_frequency"

    REPEAT_ORDER_SHARE = "repeat_order_share"
    REPEAT_ORDER_BY_COUNTERPARTY = (
        "repeat_order_by_counterparty"
    )

    IN_PROGRESS_ORDERS = "in_progress_orders"

    BREAK_EVEN_POINT = "break_even_point"
    FIXED_COST_SHARE = "fixed_cost_share"

    TOP_ORDERS_BY_CATEGORY = "top_orders_by_category"
    TOP_ORDERS_BY_COUNTERPARTY = (
        "top_orders_by_counterparty"
    )
    TOP_ORDERS_BY_COUNTERPARTY_GROUP = (
        "top_orders_by_counterparty_group"
    )

    # Машины: описательная аналитика

    MACHINE_QUEUE = "machine_queue"
    MACHINE_GROSS_MARGIN = "machine_gross_margin"
    MACHINE_AVERAGE_RUN = "machine_average_run"
    MACHINE_RUN_SERIES = "machine_run_series"
    MACHINE_UTILIZATION = "machine_utilization"

    MACHINE_MATERIAL_CONSUMPTION = (
        "machine_material_consumption"
    )

    # Материалы: описательная аналитика

    TOP_MATERIALS = "top_materials"
    TOP_PAPER_TYPES = "top_paper_types"

    # Общие данные: прогнозная аналитика

    NET_PROFIT_FORECAST = "net_profit_forecast"
    REVENUE_FORECAST = "revenue_forecast"
    PAYMENTS_FORECAST = "payments_forecast"

    # Материалы: прогнозная аналитика

    MATERIAL_DEMAND_FORECAST = "material_demand_forecast"
    PAPER_DEMAND_FORECAST = "paper_demand_forecast"

    # Машины: прогнозная аналитика

    MACHINE_LOAD_FORECAST = "machine_load_forecast"
