from __future__ import annotations

from dataclasses import dataclass

from .base import TelegramObject
from ..files import InputFile


@dataclass
class InputProfilePhotoStatic(TelegramObject):
    photo: str | InputFile
    type: str = "static"
