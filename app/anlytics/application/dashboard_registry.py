from collections.abc import Iterable

from app.anlytics.domain.dashboards import DashboardCode, DashboardDefinition


class DashboardRegistryError(Exception):
    """Базовое исключение реестра дашбордов."""


class DuplicateDashboardError(DashboardRegistryError):
    """Дашборд с таким кодом уже зарегистрирован."""


class DashboardNotFoundError(DashboardRegistryError):
    """Дашборд с указанным кодом не найден."""


class DashboardRegistry:
    """Реестр дашбордов."""

    def __init__(self, definitions: Iterable[DashboardDefinition]) -> None:
        self._definitions: dict[str, DashboardDefinition] = {}
        for definition in definitions:
            self.register(definition)

    @staticmethod
    def _normalize_code(code: str) -> str:
        normalized = str(code).strip()

        if not normalized:
            raise ValueError("Dashboard code must not be empty")
        return normalized

    def register(self, definition: DashboardDefinition) -> None:
        """Регистрирует дашборд."""

        if not isinstance(definition, DashboardDefinition):
            raise TypeError("Definition must inherit from DashboardDefinition")

        code = self._normalize_code(definition.code)
        if code in self._definitions:
            raise DuplicateDashboardError(f"Dashboard '{code}' is already registered")

        self.definitions[code] = definition

    def get(self, code: DashboardCode) -> DashboardDefinition:
        """Возвращает дашборд по коду."""

        normalized = self._normalize_code(code)

        try:
            return self._definitions[normalized]
        except KeyError as exception:
            raise DashboardNotFoundError(
                f"Dashboard '{normalized}' was not found"
            ) from exception

    def get_all(self) -> tuple[DashboardDefinition, ...]:
        """Возвращает все дашборды."""

        definitions = self._definitions.values()
        return tuple(definitions)

    def exists(self, code: str) -> bool:
        """Проверяет наличие дашборда."""

        return self._normalize_code(code) in self._definitions
