# BaleNex

An async-first Python library for the Bale Bot API.

BaleNex 0.2.0 extends the 0.1.0 foundation with additional API response handling, bot profile methods, and improvements to the async client.

The library provides generic access to Bale Bot API methods, long polling, file uploads, and Business API support.

## Requirements

- Python 3.10+
- `httpx`

## Installation

Install BaleNex from PyPI:

```bash
python -m pip install balenex
```

For local development, install the project in editable mode:

```bash
python -m pip install -e ".[dev]"
```

## Official Documentation

Bale Bot API documentation:

https://docs.bale.ai/

BaleNex's implemented features are based on the official Bale Bot API documentation. The current implementation status is listed below.

## First request

```python
import asyncio
from balenex import BaleClient


async def main():
    async with BaleClient("YOUR_BALE_TOKEN") as bot:
        me = await bot.get_me()
        print(me)

        message = await bot.send_message(
            chat_id=123456789,
            text="سلام از BaleNex",
        )
        print(message)


asyncio.run(main())
```

API method names can be called in snake_case (`get_me`) or the documented camelCase (`getMe`). The client also supports generic method access:

```python
await bot.call("methodName", {...})
```

## Polling

```python
import asyncio
from balenex import BaleClient, polling


async def main():
    async with BaleClient("YOUR_BALE_TOKEN") as bot:
        async for update in polling(bot, timeout=30):
            print(update)


asyncio.run(main())
```

The polling generator advances the offset after the consumer resumes from each yielded update. The consumer should finish processing an update before requesting the next one.

## Uploading a file

```python
from balenex import BaleClient, InputFile

# Inside an async function:
async with BaleClient("YOUR_BALE_TOKEN") as bot:
    await bot.send_document(
        chat_id=123456789,
        document=InputFile("report.pdf"),
        caption="گزارش",
    )
```

A string passed as `photo`, `document`, or another file parameter is sent as a Bale `file_id` or URL. Use `InputFile` to upload a local file.

## Business API

The official documentation describes a separate base path for Business API methods. Use the `business=True` option. BaleNex also enforces the documented seven-method allowlist and rejects URL-based or multipart file transfers on this route, because Business API file methods accept `file_id` only:

```python
await bot.call(
    "sendMessage",
    {"chat_id": 123, "text": "سلام"},
    business=True,
)
```

## Webhook

The low-level webhook API methods are available:

```python
await bot.set_webhook(url="https://example.com/bale")
await bot.get_webhook_info()
await bot.delete_webhook()
```

BaleNex does not run an HTTP server for webhook delivery yet. Your application must provide the HTTPS endpoint and pass received update JSON to its own handlers.

## Recently added Bale Bot API methods

The development branch expands typed support for the official Bale Bot API:

- Bot profile and commands: typed results for `getMyName`, `getMyDescription`, `getMyShortDescription`, and `getMyCommands`; boolean validation for their setter/deletion methods.
- Forum topics: `ForumTopic`, `ForumTopicCreated`, `message_thread_id`, and typed create/edit/delete topic results.
- Message and chat administration: typed boolean results for delete, pin/unpin, chat title/description, and chat photo methods.
- Payments: `inquireTransaction` and the `Transaction` model, including Bale's `userID` and `createdAt` API field names.
- Media and profile uploads: typed `InputMedia*` models for media groups and `InputProfilePhotoStatic` for bot profile photos.
- Stickers and keyboards: `StickerSet`, button `style` and `disabled` fields, and all documented reply-markup variants on messages.
- `User` includes Bale's `has_main_web_app`, `has_topics_enabled`, and `allows_users_to_create_topics` fields, alongside `can_join_groups`.

All methods remain accessible through snake_case, camelCase, or `call()`. BaleNex intentionally does not invent schemas for undocumented response objects such as invite-link results or the undocumented `InputSticker` structure; those can still be passed as raw dictionaries and returned raw where no official response schema is given. The sticker/TGS flow still requires end-to-end verification against Bale's live API.

## Current implementation status

- [x] Async HTTP client, GET/POST, JSON and multipart upload foundation
- [x] API error and network error mapping
- [x] Generic method access in snake_case and camelCase
- [x] File download foundation
- [x] Long polling primitive
- [x] Business API base path support
- [x] Typed models for documented bot profile, forum topic, transaction, input media, profile photo, and sticker-set objects
- [ ] Handler/dispatcher and filters
- [ ] Dedicated typed wrappers and validation for every documented method
- [ ] Webhook server integration examples and integration tests against Bale
- [x] Basic response handling for the newly announced sticker and bot-profile methods
- [ ] Full typed wrappers and parameter validation for the new bot settings/profile methods
- [ ] End-to-end verification of animated TGS sticker uploads
- [x] Typed input-media models for media groups and typed transaction result handling

## Scope

BaleNex targets the Bale Bot HTTP API. Its current release focuses on the async client and foundational API access described in the implementation status above. Support for additional API features, including more complete typed models and helpers for stickers, media groups and payments, may be added in future releases.

The Mini App browser-side JavaScript SDK is a separate frontend SDK. BaleNex may model bot-side Mini App objects and data, but it does not reimplement the browser JavaScript runtime in Python.
