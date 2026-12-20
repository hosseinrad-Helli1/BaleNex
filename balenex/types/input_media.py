from __future__ import annotations

from dataclasses import dataclass

from .base import TelegramObject
from ..files import InputFile


@dataclass
class InputMediaPhoto(TelegramObject):
    media: str | InputFile
    caption: str | None = None
    type: str = "photo"


@dataclass
class InputMediaVideo(TelegramObject):
    media: str | InputFile
    thumbnail: str | InputFile | None = None
    caption: str | None = None
    width: int | None = None
    height: int | None = None
    duration: int | None = None
    type: str = "video"


@dataclass
class InputMediaAnimation(TelegramObject):
    media: str | InputFile
    thumbnail: str | InputFile | None = None
    caption: str | None = None
    width: int | None = None
    height: int | None = None
    duration: int | None = None
    type: str = "animation"


@dataclass
class InputMediaAudio(TelegramObject):
    media: str | InputFile
    thumbnail: str | InputFile | None = None
    caption: str | None = None
    duration: int | None = None
    title: str | None = None
    type: str = "audio"


@dataclass
class InputMediaDocument(TelegramObject):
    media: str | InputFile
    thumbnail: str | InputFile | None = None
    caption: str | None = None
    type: str = "document"
