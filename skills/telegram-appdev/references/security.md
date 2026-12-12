# Telegram Mini App security

## Trust and sessions

- [Validate initData on the server](backend-validation.md). A verified Telegram ID establishes identity. The API checks that user's permissions for every resource separately. Handle public browsing, missing `initData`, and signed-in sessions explicitly. An empty string alone does not establish whether the client is authentic.
- Exchange fresh `initData` for a short-lived session. For cookies, check `HttpOnly`, `Secure`, `SameSite`, and CSRF protection in the target Telegram WebViews. For bearer tokens, consider XSS when choosing storage and avoid persisting sensitive data by default.
- For one-time actions, bind a single-use server identifier to the user, operation, and expiry. Record its use atomically. Duplicate payment events or requests with the same identifier should return the recorded result without repeating fulfillment. `auth_date` limits freshness and does not prevent replay on its own.

## Browser and services

- Prefer one origin for the frontend and API. For separate origins, allow known origins, methods, and headers through CORS. Enforce API authorization separately. Start with a restrictive CSP, allow the SDK source, and test the policy on target clients, including Telegram Web where the product supports it.
- Rate-limit requests by network signals before verification and by verified Telegram ID after sign-in. Use a shared rate-limit store across processes. Monitor errors and anomalies without logging tokens, complete `initData`, or unnecessary user data.
- Verify the configured Telegram webhook secret header. If a bot token leaks, revoke it through BotFather, update the secret store, bot, and dependent services, recheck the webhook and affected sessions, and check logs and publication history for remaining copies.
- For third-party verification, use the [official Ed25519 procedure](https://core.telegram.org/bots/webapps#validating-data-for-third-party-use) and the public key for the relevant environment. Keep the bot token with its owner.
