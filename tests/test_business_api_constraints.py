import httpx
import pytest

from balenex import BaleClient, InputFile
from balenex.types import Message


def make_client():
    http = httpx.AsyncClient(
        transport=httpx.MockTransport(
            lambda request: httpx.Response(200, json={
                "ok": True,
                "result": {
                    "message_id": 1,
                    "date": 1700000000,
                    "chat": {"id": 123, "type": "private"},
                    "text": "Hello",
                },
            })
        )
    )
    return BaleClient("test-token", http_client=http), http


@pytest.mark.asyncio
async def test_business_api_rejects_unsupported_methods():
    client, http = make_client()
    try:
        with pytest.raises(ValueError, match="not supported"):
            await client.get_updates(business=True)
    finally:
        await http.aclose()


@pytest.mark.asyncio
async def test_business_api_rejects_multipart_uploads():
    client, http = make_client()
    try:
        with pytest.raises(ValueError, match="file_id only"):
            await client.send_photo(
                chat_id=123,
                photo=InputFile(b"image", filename="photo.jpg"),
                business=True,
            )
    finally:
        await http.aclose()


@pytest.mark.asyncio
async def test_business_api_rejects_url_based_file_sending():
    client, http = make_client()
    try:
        with pytest.raises(ValueError, match="URL-based"):
            await client.send_document(
                chat_id=123,
                document="https://example.com/file.pdf",
                business=True,
            )
    finally:
        await http.aclose()


@pytest.mark.asyncio
async def test_business_api_allows_documented_methods():
    client, http = make_client()
    try:
        result = await client.send_message(
            chat_id=123,
            text="Hello",
            business=True,
        )
        assert isinstance(result, Message)
        assert result.text == "Hello"
    finally:
        await http.aclose()
