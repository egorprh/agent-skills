# Validate initData on your own server

1. Receive the raw `Telegram.WebApp.initData` string over HTTPS. Protected operations need another verified sign-in method when `initData` is empty.
2. For HMAC, parse the string as URL query parameters, reject duplicate keys, and set `hash` aside. Sort the remaining `key=value` pairs and join them with LF. If `signature` is present, keep it in the HMAC input. Derive the HMAC secret with `WebAppData` as the key and the bot token as the message. Compare the computed and received HMAC in constant time.
3. Check `auth_date` as Unix time in seconds. The examples reject future timestamps. If you need clock-skew tolerance, set a small explicit allowance and test its boundary. Use a short validity window when exchanging `initData` for a session. For third-party validation, use Telegram's Ed25519 procedure with the `bot_id` and the environment's public key. Exclude both `hash` and `signature` and put `<bot_id>:WebAppData` on the first line before the pairs.
4. Require a valid `user.id` for sign-in and authorize each requested action separately. Use idempotency and validate business data for fulfillment, payments, and other operations that can repeat. Keep the raw string only as long as needed for the session exchange and exclude it from logs.

[Official validation procedures and public keys](https://core.telegram.org/bots/webapps#validating-data-received-via-the-mini-app)

## Examples

- [Python with FastAPI and Flask dependencies](../scripts/validate_init_data.py)
- [Node.js and Express middleware in CommonJS](../scripts/validate-init-data.js)
- [Go and net/http middleware](../scripts/validate_init_data.go)
- [Synthetic test data generator](../scripts/generate_test_init_data.py)
- [Smoke test for your endpoint](../scripts/smoke_test_endpoint.sh)

In a Node.js project with `"type": "module"`, copy `validate-init-data.js` as `validate-init-data.cjs`. Import it as the default export and extract the functions you need.

```js
import telegramAuth from './validate-init-data.cjs';

const { validateInitData, requireTelegramAuth } = telegramAuth;
```

Use a test token, test database, and staging environment. Test successful sign-in, invalid signatures, mismatched environments, expired and future timestamps, missing identity, and denied access to another user's resource. For `answerWebAppQuery`, take `query_id` from verified `initData` and build the result from a server-authorized action.

Use a supported library for your stack or adapt an example. The scripts demonstrate HMAC and freshness checks. Implement session creation, authorization, and business safeguards in your application.
