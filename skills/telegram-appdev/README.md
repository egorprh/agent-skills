# Telegram AppDev

Навык для разработки и аудита Telegram Mini Apps. Помогает выбрать способ запуска, связать веб-интерфейс с ботом и API и проверить приложение в Telegram и браузере.

## Как использовать

Скопируйте папку `telegram-appdev` целиком в `.agents/skills/` своего проекта. Откройте новую сессию Codex и вызовите `$telegram-appdev`. Без установленного навыка можно открыть [SKILL.md](SKILL.md) вручную.

Пример запроса: «`$telegram-appdev` Проверь, как Mini App открывается из меню бота, как сервер проверяет `initData` и как нативная кнопка Back работает на вложенных экранах».

## Что входит

- [Способы запуска и выпуск](references/lifecycle.md), [настройка бота](references/bot-setup.md) и [Telegram Serverless](references/serverless.md).
- [Expanded, Fullscreen и safe areas](references/advanced-apis.md), [нативная навигация](references/navigation.md), браузерный режим и [стартовый HTML](assets/miniapp-boilerplate.html).
- [Выбор чата и отправка контента](references/native-sharing.md), [серверная проверка `initData`](references/backend-validation.md) с примерами на Python, JavaScript и Go, [платежи, подписки и возвраты Stars](references/payments.md).

## Лицензия и источники

Пакет распространяется по [MIT](LICENSE). Часть справок, шаблонов и скриптов сохранена или адаптирована из [Telegram Web Apps Skill Yaniv Golan](https://github.com/yaniv-golan/telegram-webapps-skill). Joy объединила инструкции по разработке и аудиту, добавила требования к режимам экрана, навигации и теме, уточнила примеры проверки `initData` и добавила руководство по Telegram Serverless. Закреплённая версия исходного навыка, дополнительные источники и контрольные суммы записаны в [provenance.json](provenance.json).
