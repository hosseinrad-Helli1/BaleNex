from __future__ import annotations

from dataclasses import dataclass

from .base import TelegramObject


@dataclass
class ForumTopic(TelegramObject):
    message_thread_id: int
    name: str


@dataclass
class ForumTopicCreated(TelegramObject):
    """Service message payload for a newly created forum topic."""
