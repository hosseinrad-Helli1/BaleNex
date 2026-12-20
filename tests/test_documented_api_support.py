import pytest

from balenex.client import BaleClient
from balenex.files import InputFile
from balenex.types import (
    BotCommand,
    BotDescription,
    BotName,
    BotShortDescription,
    ForumTopic,
    ForumTopicCreated,
    InputMediaPhoto,
    InputProfilePhotoStatic,
    InlineKeyboardButton,
    Message,
    Sticker,
    StickerSet,
    Transaction,
)


def test_bot_profile_and_command_results_are_typed():
    assert isinstance(
        BaleClient._convert_result("getMyName", {"name": "BaleNex"}),
        BotName,
    )
    assert isinstance(
        BaleClient._convert_result(
            "getMyDescription", {"description": "A bot"}
        ),
        BotDescription,
    )
    assert isinstance(
        BaleClient._convert_result(
            "getMyShortDescription", {"short_description": "Short"}
        ),
        BotShortDescription,
    )

    commands = BaleClient._convert_result(
        "getMyCommands",
        [{"command": "start", "description": "Start"}],
    )
    assert commands == [BotCommand(command="start", description="Start")]


def test_forum_topic_and_message_topic_event_models():
    topic = BaleClient._convert_result(
        "createForumTopic",
        {"message_thread_id": 45, "name": "Support"},
    )
    assert topic == ForumTopic(message_thread_id=45, name="Support")

    message = Message.from_dict(
        {
            "message_id": 1,
            "date": 1700000000,
            "chat": {"id": 123, "type": "private"},
            "message_thread_id": 45,
            "forum_topic_created": {},
        }
    )
    assert message.message_thread_id == 45
    assert isinstance(message.forum_topic_created, ForumTopicCreated)
    assert message.to_dict()["message_thread_id"] == 45


def test_transaction_preserves_bale_api_field_names():
    transaction = Transaction.from_dict(
        {
            "id": "tx-1",
            "status": "paid",
            "userID": 123,
            "amount": 50000,
            "createdAt": 1700000000,
        }
    )
    assert transaction.user_id == 123
    assert transaction.created_at == 1700000000
    assert transaction.to_dict()["userID"] == 123
    assert transaction.to_dict()["createdAt"] == 1700000000

    result = BaleClient._convert_result(
        "inquireTransaction",
        {
            "id": "tx-1",
            "status": "paid",
            "userID": 123,
            "amount": 50000,
            "createdAt": 1700000000,
        },
    )
    assert result == transaction


def test_keyboard_styles_and_disabled_button_round_trip():
    button = InlineKeyboardButton(
        text="Delete",
        callback_data="delete",
        style="danger",
        disabled={},
    )
    assert button.to_dict() == {
        "text": "Delete",
        "callback_data": "delete",
        "style": "danger",
        "disabled": {},
    }


def test_input_media_and_profile_photo_models_serialize():
    media = InputMediaPhoto(media="existing-file-id", caption="Photo")
    assert media.to_dict() == {
        "media": "existing-file-id",
        "caption": "Photo",
        "type": "photo",
    }

    profile = InputProfilePhotoStatic(photo=InputFile(b"image", filename="avatar.jpg"))
    assert profile.to_dict()["type"] == "static"
    assert profile.to_dict()["photo"].filename == "avatar.jpg"


def test_sticker_set_model_round_trip():
    sticker = Sticker(
        file_id="file-1",
        file_unique_id="unique-1",
        type="regular",
        width=512,
        height=512,
    )
    sticker_set = StickerSet(
        name="sample_by_bot",
        title="Sample",
        stickers=[sticker],
    )
    assert StickerSet.from_dict(sticker_set.to_dict()) == sticker_set


@pytest.mark.parametrize(
    "method",
    [
        "setMyCommands",
        "deleteMyCommands",
        "setMyShortDescription",
        "editForumTopic",
        "deleteForumTopic",
        "deleteMessage",
        "pinChatMessage",
        "unpinChatMessage",
        "unpinAllChatMessages",
        "setChatTitle",
        "setChatDescription",
        "deleteChatPhoto",
    ],
)
def test_documented_boolean_methods_are_registered(method):
    assert BaleClient._convert_result(method, True) is True
