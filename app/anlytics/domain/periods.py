
from __future__ import annotations

from dataclasses import dataclass
from datetime import date, datetime, time, timedelta
from enum import StrEnum
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError


class PeriodType(StrEnum):
    """Тип периода, выбираемого пользователем."""

    MONTH = "month"
    QUARTER = "quarter"
    HALF_YEAR = "half_year"
    YEAR = "year"
    CUSTOM = "custom"


class Granularity(StrEnum):
    """Детализация временного ряда."""

    DAY = "day"
    WEEK = "week"
    MONTH = "month"
    QUARTER = "quarter"
    YEAR = "year"


@dataclass(frozen=True, slots=True)
class PeriodSpec:
    """
    Пользовательское описание периода.

    Для CUSTOM:
        start_date — включительная начальная дата;
        end_date — включительная конечная дата.

    Для календарных периодов используется reference_date.
    Если она не передана, используется текущая дата.
    """

    period_type: PeriodType
    start_date: date | None = None
    end_date: date | None = None
    reference_date: date | None = None
    timezone: str = "UTC"
    granularity: Granularity | None = None

    def __post_init__(self) -> None:
        if not isinstance(self.period_type, PeriodType):
            object.__setattr__(
                self,
                "period_type",
                PeriodType(self.period_type),
            )

        if self.granularity is not None and not isinstance(
            self.granularity, Granularity
        ):
            object.__setattr__(
                self,
                "granularity",
                Granularity(self.granularity),
            )

        for field_name in ("start_date", "end_date", "reference_date"):
            value = getattr(self, field_name)

            if value is not None and (
                not isinstance(value, date)
                or isinstance(value, datetime)
            ):
                raise TypeError(f"{field_name} must be a date")

        try:
            ZoneInfo(self.timezone)
        except (ZoneInfoNotFoundError, TypeError) as exc:
            raise ValueError(
                f"Unknown timezone: {self.timezone}"
            ) from exc

        if self.period_type == PeriodType.CUSTOM:
            if self.start_date is None or self.end_date is None:
                raise ValueError(
                    "CUSTOM period requires start_date and end_date"
                )

            if self.start_date > self.end_date:
                raise ValueError(
                    "start_date must not be greater than end_date"
                )

        elif self.start_date is not None or self.end_date is not None:
            raise ValueError(
                "start_date and end_date are allowed only for CUSTOM"
            )


@dataclass(frozen=True, slots=True)
class ResolvedPeriod:
    """
    Разрешённый временной интервал.

    start_at включается в выборку.
    end_at не включается в выборку.

    Используется полуоткрытый интервал [start_at, end_at).
    """

    start_at: datetime
    end_at: datetime
    granularity: Granularity
    timezone: str = "UTC"

    def __post_init__(self) -> None:
        for field_name in ("start_at", "end_at"):
            value = getattr(self, field_name)

            if value.tzinfo is None or value.utcoffset() is None:
                raise ValueError(
                    f"{field_name} must be timezone-aware"
                )

        if self.start_at >= self.end_at:
            raise ValueError(
                "start_at must be earlier than end_at"
            )

        if not isinstance(self.granularity, Granularity):
            raise TypeError("granularity must be Granularity")

        try:
            ZoneInfo(self.timezone)
        except (ZoneInfoNotFoundError, TypeError) as exc:
            raise ValueError(
                f"Unknown timezone: {self.timezone}"
            ) from exc

    @property
    def duration_days(self) -> int:
        """Продолжительность интервала в календарных днях."""

        return (self.end_at.date() - self.start_at.date()).days


class PeriodResolver:
    """
    Преобразует пользовательский период в конкретный интервал.

    Компонент не зависит от БД и может использоваться
    всеми описательными и предиктивными метриками.
    """

    def resolve(self, spec: PeriodSpec) -> ResolvedPeriod:
        if not isinstance(spec, PeriodSpec):
            raise TypeError("spec must be PeriodSpec")

        timezone = ZoneInfo(spec.timezone)

        reference_date = (
            spec.reference_date
            if spec.reference_date is not None
            else datetime.now(timezone).date()
        )

        start_date: date
        end_date: date

        if spec.period_type == PeriodType.MONTH:
            start_date = reference_date.replace(day=1)
            end_date = self._add_months(start_date, 1)

        elif spec.period_type == PeriodType.QUARTER:
            start_month = (
                ((reference_date.month - 1) // 3) * 3
            ) + 1

            start_date = date(
                reference_date.year,
                start_month,
                1,
            )
            end_date = self._add_months(start_date, 3)

        elif spec.period_type == PeriodType.HALF_YEAR:
            start_month = 1 if reference_date.month <= 6 else 7

            start_date = date(
                reference_date.year,
                start_month,
                1,
            )
            end_date = self._add_months(start_date, 6)

        elif spec.period_type == PeriodType.YEAR:
            start_date = date(reference_date.year, 1, 1)
            end_date = date(reference_date.year + 1, 1, 1)

        elif spec.period_type == PeriodType.CUSTOM:
            if spec.start_date is None or spec.end_date is None:
                raise ValueError("CUSTOM period requires both dates")

            start_date = spec.start_date

            try:
                # Конечная дата пользователя включительна.
                end_date = spec.end_date + timedelta(days=1)
            except OverflowError as exc:
                raise ValueError(
                    "Custom end_date is out of supported range"
                ) from exc

        else:
            raise ValueError(
                f"Unsupported period type: {spec.period_type}"
            )

        granularity = (
            spec.granularity
            if spec.granularity is not None
            else self._default_granularity(
                spec.period_type,
                start_date,
                end_date,
            )
        )

        return ResolvedPeriod(
            start_at=datetime.combine(
                start_date,
                time.min,
                tzinfo=timezone,
            ),
            end_at=datetime.combine(
                end_date,
                time.min,
                tzinfo=timezone,
            ),
            granularity=granularity,
            timezone=spec.timezone,
        )

    @staticmethod
    def _add_months(value: date, months: int) -> date:
        """Добавляет календарные месяцы к первому числу месяца."""

        total_months = (
            value.year * 12 + value.month - 1 + months
        )

        year = total_months // 12
        month = total_months % 12 + 1

        return date(year, month, 1)

    @staticmethod
    def _default_granularity(
        period_type: PeriodType,
        start_date: date,
        end_date: date,
    ) -> Granularity:

        if period_type == PeriodType.MONTH:
            return Granularity.DAY

        if period_type in (
            PeriodType.QUARTER,
            PeriodType.HALF_YEAR,
        ):
            return Granularity.WEEK

        if period_type == PeriodType.YEAR:
            return Granularity.MONTH

        duration = (end_date - start_date).days

        if duration <= 45:
            return Granularity.DAY

        if duration <= 210:
            return Granularity.WEEK

        return Granularity.MONTH
