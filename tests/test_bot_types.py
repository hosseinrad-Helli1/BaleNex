from balenex.types import (
    BotCommand,
    BotDescription,
    BotName,
    BotShortDescription,
    User,
)


def test_user_includes_bale_bot_capability_fields():
    user = User.from_dict(
        {
            "id": 123,
            "is_bot": True,
            "first_name": "TestBot",
            "has_main_web_app": True,
            "has_topics_enabled": True,
            "allows_users_to_create_topics": False,
        }
    )

    assert user.has_main_web_app is True
    assert user.has_topics_enabled is True
    assert user.allows_users_to_create_topics is False
    assert user.to_dict() == {
        "id": 123,
        "is_bot": True,
        "first_name": "TestBot",
        "has_main_web_app": True,
        "has_topics_enabled": True,
        "allows_users_to_create_topics": False,
    }


def test_bot_metadata_models_round_trip():
    cases = [
        (BotCommand(command="start", description="Start the bot"),
         {"command": "start", "description": "Start the bot"}),
        (BotName(name="Example"), {"name": "Example"}),
        (BotDescription(description="A test bot"),
         {"description": "A test bot"}),
        (BotShortDescription(short_description="A short intro"),
         {"short_description": "A short intro"}),
    ]

    for model, expected in cases:
        assert model.to_dict() == expected
        assert type(model).from_dict(expected) == model
