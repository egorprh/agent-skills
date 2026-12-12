# Telegram AppDev

An agent skill for building and reviewing Telegram Mini Apps. It helps you choose a launch mode, connect the frontend to a bot and API, and test the app in Telegram and the browser.

## Use the skill

Install it from the root of your project:

```bash
npx skills add egorprh/agent-skills --skill telegram-appdev -a codex
```

You can also copy the entire `telegram-appdev` folder into your project's `.agents/skills/` directory. Start a new Codex session and invoke `$telegram-appdev`, or read [SKILL.md](SKILL.md) directly.

Example prompt: “`$telegram-appdev` Review the bot menu launch, server-side `initData` validation, and native Back behavior on nested screens.”

## What's included

- [Launch modes and release](references/lifecycle.md), [bot setup](references/bot-setup.md), and [Telegram Serverless](references/serverless.md).
- [Expanded, Fullscreen, and safe areas](references/advanced-apis.md), [native navigation](references/navigation.md), browser mode, and [starter HTML](assets/miniapp-boilerplate.html).
- [Chat selection and sharing](references/native-sharing.md), [server-side `initData` validation](references/backend-validation.md) in Python, JavaScript, and Go, and [Stars payments, subscriptions, and refunds](references/payments.md).

## License and credits

The package is [MIT-licensed](LICENSE). It retains or adapts some references, templates, and scripts from [Yaniv Golan's Telegram Web Apps Skill](https://github.com/yaniv-golan/telegram-webapps-skill). Joy consolidated the development and review workflows, added guidance for display modes, navigation, and theming, refined the `initData` examples, and added a Telegram Serverless guide. See [provenance.json](provenance.json) for the pinned upstream revision, sources, and checksums.
