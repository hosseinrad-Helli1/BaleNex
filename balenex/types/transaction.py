from __future__ import annotations

from dataclasses import dataclass
from typing import ClassVar

from .base import TelegramObject


@dataclass
class Transaction(TelegramObject):
    __api_field_map__: ClassVar[dict[str, str]] = {
        "user_id": "userID",
        "created_at": "createdAt",
    }

    id: str
    status: str
    user_id: int
    amount: int
    created_at: int
