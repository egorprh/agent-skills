# Chat selection and sharing

Offer each native action when the client supports the required WebApp API version and method. Open dialogs in response to user actions. Account for cancellation, expired prepared data, and a usable browser fallback.

## Select a chat with requestChat

1. Verify the user's identity on the server and call [`savePreparedKeyboardButton`](https://core.telegram.org/bots/api#savepreparedkeyboardbutton) with their Telegram `user_id`. Supply a `request_chat` button with the required chat-selection constraints.
2. Return the prepared button's `id` to the frontend. On WebApp API 9.6+, call `tg.requestChat(id, callback)`. A result of `false` means that sending the selection was not confirmed. The callback does not include the chat ID.
3. Handle `message.chat_shared` in the Bot API update. Match its `request_id` and the user to the stored request. Check the bot's and user's permissions before acting on the returned `chat_id`. If this API is unavailable, offer a reply-keyboard flow in a private chat with the bot.

[Chat request and ChatShared response](https://core.telegram.org/bots/api#keyboardbuttonrequestchat) · [WebApp API](https://core.telegram.org/bots/webapps#initializing-mini-apps)

## Share a message

1. On the server, check that the user can share the selected resource and build an `InlineQueryResult`. Call [`savePreparedInlineMessage`](https://core.telegram.org/bots/api#savepreparedinlinemessage) for the verified Telegram `user_id`, specify the allowed chat types, and return the `id` and `expiration_date`.
2. On WebApp API 8.0+, pass the ID to `tg.shareMessage(id, callback)`. The user chooses where to send it. Refresh the prepared result if it expires. Show confirmation after a successful callback or the corresponding success event.
3. On unsupported clients, offer to copy a link or return to inline mode if the bot supports it. To respond to a particular launch that supplied `query_id`, use the separate [`answerWebAppQuery` flow](payments.md#answerwebappquery-inline-button-mode).

## Stories and emoji status

- To share to Stories on WebApp API 7.8+, call `tg.shareToStory(mediaUrl, { text })` with an accessible HTTPS URL for media the user may share. Telegram opens the story editor. Premium users can include a `widget_link`. Support sharing without the link.
- For emoji status on WebApp API 8.0+, use `setEmojiStatus` to let the user confirm a specific status. If the app needs to change it later, ask for permission with `requestEmojiStatusAccess` and use the server-side [`setUserEmojiStatus`](https://core.telegram.org/bots/api#setuseremojistatus). Keep the primary flow usable when the user declines.

[Official Stories and emoji status API](https://core.telegram.org/bots/webapps#initializing-mini-apps)
