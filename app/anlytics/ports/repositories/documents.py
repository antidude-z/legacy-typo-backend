
from __future__ import annotations

from abc import ABC, abstractmethod
from datetime import datetime
from typing import Sequence, TYPE_CHECKING

if TYPE_CHECKING:
    from ...domain.rag.documents import Document


class DocumentSource(ABC):
    """
    Абстрактный источник документов CRM.

    Реализации получают документы из конкретных
    бизнес-модулей и передают их индексатору RAG.
    """

    @property
    @abstractmethod
    def source_code(self) -> str:
        """Уникальный код источника."""
        raise NotImplementedError

    @abstractmethod
    def fetch_document(
        self,
        document_id: str,
    ) -> Document | None:
        """Получение одного документа."""
        raise NotImplementedError

    @abstractmethod
    def fetch_changed(
        self,
        since: datetime,
        limit: int = 100,
    ) -> Sequence[Document]:
        """Получение изменённых документов."""
        raise NotImplementedError

    @abstractmethod
    def fetch_deleted(
        self,
        since: datetime,
        limit: int = 100,
    ) -> Sequence[str]:
        """Получение идентификаторов удалённых документов."""
        raise NotImplementedError
