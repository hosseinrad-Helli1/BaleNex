from __future__ import annotations

from dataclasses import dataclass

from .base import TelegramObject


@dataclass
class BotCommand(TelegramObject):
    """A command supported by a Bale bot."""

    command: str
    description: str


@dataclass
class BotName(TelegramObject):
    """The current name of a Bale bot."""

    name: str


@dataclass
class BotDescription(TelegramObject):
    """The current description of a Bale bot."""

    description: str


@dataclass
class BotShortDescription(TelegramObject):
    """The current short description of a Bale bot."""

    short_description: str
