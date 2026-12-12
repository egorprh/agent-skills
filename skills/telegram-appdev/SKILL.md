---
name: telegram-appdev
description: Build, improve, and review Telegram Mini Apps. Use for Telegram launch flows, bot and frontend integration, initData validation, native controls, fullscreen, Telegram Stars, custom backends, and Telegram Serverless.
license: MIT
metadata:
  author: Joy
  version: "1.4.2"
---

# Telegram Mini Apps

1. Determine whether the task calls for a new Mini App, an integration, a targeted fix, or a review. For an existing app, identify its launch paths, bot, frontend, API, SDK, and UI kit. Keep the existing stack when the task allows. When extending Telegram support, check for missing modes in the shared app shell, including signed-out states. Connect native Back to the existing navigation and history.
2. Choose or verify the entry points using the [launch and release guide](references/lifecycle.md). The launch mode determines whether you get `initData`, chat context, and a way to send a response. Capture launch parameters before initializing the router. Validate allowed deep-link values and access rights on the server.
3. Load the official JS bridge or the project's existing wrapper. Call `ready()` when the essential UI is available. Use [Telegram Expanded by default and support a responsive browser mode](references/advanced-apis.md#8-fullscreen-mode). A fullscreen toggle is optional for a simple form or other short, single-screen flow. For a multi-screen Mini App or a larger platform, add an accessible fullscreen toggle on clients that support it. Use Telegram's native API and display the confirmed state. Keep Expanded working on unsupported Telegram clients. Map [Telegram's header, bottom bar, and background colors](references/advanced-apis.md#10-header-and-chrome-colors) to the app theme. Check system UI contrast, keyboard behavior, and both safe areas. Show native `BackButton` on nested routes when supported. Hide it on the root route and remove listeners on navigation or unmount. Keep navigation and primary actions usable in a regular browser. If the UI shows an avatar, use the available profile photo and fall back to initials when the photo is missing or fails to load.
4. On a custom API, verify the signature and freshness of the raw `initData` on the server. Use the verified Telegram ID to sign the user in, then authorize access to data and actions separately. Use `initDataUnsafe` for UI hints only. Restrict mocks to browser development and tests. On Telegram Serverless, use the verified `ctx.initData` in the endpoint and check permissions for the requested resource.
5. Test the chosen flows in a browser and the target Telegram clients. In a review, list issues by priority and give a code reference or reproduction steps plus the smallest fix. Change code when the task calls for implementation. Report which clients and launch methods you actually tested.

## Production changes

Prepare and verify releases by default. Execute production deployments, apply production migrations, and change live bot or hosting settings only when the user explicitly requests that production action. This includes pushing to a branch that automatically deploys to production. Verify the target environment, project, and bot before applying a change. Use the project’s existing release workflow or hand off the change to its operator.

## References

- **Launch, backend, and release.** [Lifecycle and launch modes](references/lifecycle.md), [BotFather and bot setup](references/bot-setup.md), [development and staging](references/developer-setup.md), and [Telegram Serverless](references/serverless.md).
- **UI and platform features.** [Navigation](references/navigation.md), [JS API](references/js-api.md), [UX patterns](references/ux-patterns.md), and [device features, permissions, and storage](references/advanced-apis.md). New apps can use `assets/miniapp-boilerplate.html`, the bundled CSS, the browser mock, and the examples in `assets/bot-handlers/`.
- **Native actions.** [Chat selection, message sharing, Stories, and emoji status](references/native-sharing.md).
- **Identity and payments.** [initData validation and test scripts](references/backend-validation.md), [sessions and security](references/security.md), and [Stars, subscriptions, and refunds](references/payments.md). Use Stars for digital goods sold inside Telegram. Fulfill purchases after a verified server event and handle duplicate delivery.

Confirm API contracts in the official [Telegram Mini Apps](https://core.telegram.org/bots/webapps), [Bot API](https://core.telegram.org/bots/api), [Telegram Stars](https://core.telegram.org/bots/payments-stars), and [Telegram Serverless](https://core.telegram.org/bots/serverless/) docs. Check the API version, method availability, and behavior on the target device.
