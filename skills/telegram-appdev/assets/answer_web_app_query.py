"""Server-only helper for answerWebAppQuery after an inline or menu button launch.

Validate the original initData and use its verified query_id. Build the result
from an authorized application action before calling this helper.
"""

import os
import httpx


def _get_bot_token() -> str:
    token = os.environ.get("BOT_TOKEN")
    if not token:
        raise RuntimeError("BOT_TOKEN environment variable is not set")
    return token


async def call_answer_web_app_query(query_id: str, result: dict) -> dict:
    """
    Call Bot API answerWebAppQuery.

    result must be a valid InlineQueryResult dict, e.g.:
      {
        "type": "article",
        "id": "unique-id",
        "title": "My Result",
        "input_message_content": {"message_text": "Selected: My Result"},
      }

    Raises httpx.HTTPStatusError on failure.
    """
    bot_token = _get_bot_token()
    url = f"https://api.telegram.org/bot{bot_token}/answerWebAppQuery"

    async with httpx.AsyncClient() as client:
        resp = await client.post(
            url,
            json={"web_app_query_id": query_id, "result": result},
        )
        resp.raise_for_status()
        return resp.json()


# ── Example result types ──────────────────────────────────────────────────────

EXAMPLE_ARTICLE = {
    "type": "article",
    "id": "result-1",
    "title": "My Article",
    "input_message_content": {
        "message_text": "The user selected: My Article",
        "parse_mode": "HTML",
    },
    "description": "Subtitle shown in inline results",
}

EXAMPLE_PHOTO = {
    "type": "photo",
    "id": "result-1",
    "photo_url": "https://example.com/photo.jpg",
    "thumbnail_url": "https://example.com/thumb.jpg",
    "photo_width": 800,
    "photo_height": 600,
    "caption": "Photo caption",
}
