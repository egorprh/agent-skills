# Launch and release a Telegram Mini App

## Launch modes

| Launch mode | When to use it | What to check |
|---|---|---|
| Main Mini App from the bot profile | The bot's primary product | The URL in BotFather, profile launch, and the `https://t.me/<bot>?startapp=<value>` link. |
| Direct link to a named Mini App | Invitations and links to specific screens | `https://t.me/<bot>/<short_name>?startapp=<value>`. Allow known routes only. `chat_type` and `chat_instance` may provide context. This launch does not let the app read the chat or send into it through `answerWebAppQuery`. |
| Bot menu | Reopening from a private chat with the bot | The URL, sign-in, and restoration of the intended route. This uses the same launch mode as an inline button below a message. |
| Inline button below a message | Make a choice and send a response to a private chat | If `query_id` is available, the bot can respond with `answerWebAppQuery`. Protect the endpoint and bind the response to the original user request. |
| Reply keyboard | Send a short form's result to the bot | `sendData()` sends `web_app_data` and closes the Mini App. `initData` is empty in this mode. |
| Inline mode from the message composer | Prepare a result for the user to send | `initData` is empty. Use `switchInlineQuery` to return to the inline result picker. |
| Attachment menu | Chat-context actions where the integration is available | Check access in BotFather and the official conditions before planning. All bots can use this mode in the test environment. |
| Chat join request | A form or review before joining | The bot is assigned to handle requests, the `chat_join_request` update includes `query_id`, and the Mini App receives `chat_join_request_query_id` in `initData`. |

Check which fields each actual launch mode supplies. URL parameters and `initDataUnsafe` can select an initial screen. The server authorizes access to the underlying resource. [Official launch documentation](https://core.telegram.org/bots/webapps#implementing-mini-apps)

### Chat join requests

1. If Telegram sends `ChatJoinRequest.query_id`, call [`sendChatJoinRequestWebApp`](https://core.telegram.org/bots/api#sendchatjoinrequestwebapp) with an HTTPS URL or respond directly with [`answerChatJoinRequestQuery`](https://core.telegram.org/bots/api#answerchatjoinrequestquery) within 10 seconds. Store the request's association with the chat and applicant.
2. On form submission, verify `initData` on the server. Match the verified `user.id`, chat context, and `chat_join_request_query_id` to the stored request. Apply the state transition once and respond with `answerChatJoinRequestQuery`. Use `approve` or `decline` to resolve the request. Use `queue` to leave the decision to other administrators. The ordinary `WebAppInitData.query_id` serves a different operation.
3. Test duplicate submissions, an already processed request, and opening the form from a regular link without the join request field. Show the current state and a way to return to the standard join flow if the Mini App cannot resolve the request.

## Custom stack

- The frontend integrates Telegram's native controls and calls the API. If `initData` is empty, offer a clear way to open the app in Telegram or keep the public portion accessible. Send the raw string for sign-in and exchange it for a short-lived session. When storing sessions, consider the web context, request origin, and CSRF protection for cookies.
- The API verifies identity, permissions for every resource, and inputs. Use an operation identifier and record its result atomically for operations that can repeat. Keep the bot token, webhook secret, and environment credentials on the server. Exclude complete `initData` and secrets from logs.
- The bot opens the Mini App and receives updates through a webhook or long polling. For a webhook, verify `X-Telegram-Bot-Api-Secret-Token`, acknowledge updates promptly, and deduplicate them, for example by `update_id`. Verify order, amount, and currency for payments. Fulfill against the confirmed transaction. Check permission to send messages before notifying users.

## Testing and release

1. **Browser.** Test narrow and wide layouts, navigation, and primary actions outside Telegram. Include a normal tab where the official SDK creates `Telegram.WebApp` with empty launch data. Test theme changes, empty and error states, loading, and mocked native events. Profile tests should include a valid photo, a missing photo, and a loading failure. On the server, test denied access, duplicate updates and payments, and missing or expired launch data. Use real clients to confirm Telegram behavior.
2. **Test bot and target Telegram clients.** Use iOS, Android, Telegram Desktop, and Telegram Web where applicable. Verify [display modes](advanced-apis.md#8-fullscreen-mode) and starting in Expanded. If the app offers Fullscreen, test entering and exiting with the toggle, exiting through Telegram, failure, and unsupported clients. Check that system controls do not overlap the app header or bottom actions and that the keyboard and native Back preserve the flow. When multiple paths can open the root screen, check that Back is hidden for each. Check the header, background, and bottom bar against the app theme, system UI contrast in each supported mode, and color updates when the app theme changes. Record the client, version, and flow, and identify clients still to be tested.
3. **Release.** Check HTTPS, the correct environment, the configured BotFather URLs, and the availability of the API and update handler. Plan migrations and rollback, verify service health, and smoke-test the live launch. Monitor sign-in and API errors, update latency and duplicate delivery, and mismatches between payments and fulfillment. Prepare support and refunds for Stars payments.
