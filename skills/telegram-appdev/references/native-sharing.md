# Выбор чата и отправка контента

Показывай нативное действие при поддержке нужной версии WebApp API и наличии метода. Запускай диалог по действию пользователя. Предусмотри отмену, устаревшие подготовленные данные и рабочую альтернативу в браузере.

## Выбор чата через requestChat

1. Сервер проверяет личность пользователя и вызывает [`savePreparedKeyboardButton`](https://core.telegram.org/bots/api#savepreparedkeyboardbutton) с его Telegram `user_id`. Передавай кнопку `request_chat` и задай необходимые ограничения на выбор чата.
2. Передай `id` подготовленной кнопки клиенту. На WebApp API 9.6+ вызови `tg.requestChat(id, callback)`. `false` означает, что отправка результата не подтверждена. Из callback идентификатор чата не приходит.
3. Обработай `message.chat_shared` в обновлении Bot API, сверь его `request_id` и пользователя с сохранённым запросом. Полученный `chat_id` сам по себе не даёт прав на действия в чате. Проверь права бота и пользователя перед операцией. Если вызов недоступен, предложи закончить шаг в личном чате с ботом через reply-клавиатуру.

[Запрос чата и ответ ChatShared](https://core.telegram.org/bots/api#keyboardbuttonrequestchat) · [WebApp API](https://core.telegram.org/bots/webapps#initializing-mini-apps)

## Поделиться сообщением

1. Сервер проверяет, можно ли делиться выбранным объектом, и формирует `InlineQueryResult`. Вызови [`savePreparedInlineMessage`](https://core.telegram.org/bots/api#savepreparedinlinemessage) для подтверждённого Telegram `user_id`, укажи допустимые типы чатов и верни клиенту `id` и `expiration_date`.
2. На WebApp API 8.0+ передай этот `id` в `tg.shareMessage(id, callback)`. Пользователь выбирает получателя. Обнови подготовленный результат, если срок действия истёк. Показывай подтверждение отправки только после успешного callback или соответствующего события.
3. При отсутствии поддержки предложи скопировать ссылку или вернуться к inline-режиму, если у бота он настроен. Для ответа на конкретный запуск, который передал `query_id`, применяй отдельный сценарий [`answerWebAppQuery`](payments.md#answerwebappquery-inline-button-mode).

## Stories и emoji status

- Для Stories используй `tg.shareToStory(mediaUrl, { text })` с WebApp API 7.8+. Передавай доступный HTTPS URL медиа, которым пользователь может делиться. Это открывает редактор. Ссылка `widget_link` в Stories доступна пользователям Premium. Предусмотри публикацию без неё.
- Для emoji status с WebApp API 8.0+ используй `setEmojiStatus` для подтверждения конкретного статуса пользователем. Если продукту нужно обновлять статус позже, запроси согласие через `requestEmojiStatusAccess`, затем используй серверный [`setUserEmojiStatus`](https://core.telegram.org/bots/api#setuseremojistatus). Отказ пользователя оставляет основной сценарий рабочим.

[Контракт Stories и emoji status](https://core.telegram.org/bots/webapps#initializing-mini-apps)
