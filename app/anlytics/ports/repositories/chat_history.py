
from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Sequence, TYPE_CHECKING

if TYPE_CHECKING:
    from ...domain.rag.chat import ChatSession, ChatMessage


class ChatHistoryRepository(ABC):
    """Интерфейс хранения истории RAG-чата."""

    @abstractmethod
    def create_session(
        self,
        user_id: int,
    ) -> ChatSession:
        """Создание новой сессии."""
        raise NotImplementedError

    @abstractmethod
    def get_session(
        self,
        session_id: str,
        user_id: int,
    ) -> ChatSession | None:
        """Получение сессии с проверкой владельца."""
        raise NotImplementedError

    @abstractmethod
    def save_message(
        self,
        message: ChatMessage,
    ) -> None:
        """Сохранение сообщения."""
        raise NotImplementedError

    @abstractmethod
    def get_messages(
        self,
        session_id: str,
        user_id: int,
        limit: int = 50,
    ) -> Sequence[ChatMessage]:
        """Получение сообщений сессии с проверкой владельца."""
        raise NotImplementedError

    @abstractmethod
    def delete_session(
        self,
        session_id: str,
        user_id: int,
    ) -> bool:
        """Удаление сессии её владельцем."""
        raise NotImplementedError
