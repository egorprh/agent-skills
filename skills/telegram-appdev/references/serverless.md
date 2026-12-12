# Telegram Serverless

Use this guide if the project already contains `tgcloud/` or the project owner chooses Telegram Serverless. Verify the bot configuration, CLI version, and target environment. A Mini App can keep using its existing custom API.

- Use `tgcloud/handlers/` for Bot API updates, `tgcloud/endpoints/` for Mini App calls, and `tgcloud/tasks/` for background work. JavaScript modules run in V8 with Telegram's `sdk/api`, `sdk/db`, `sdk/fetch`, and `sdk/tasks`. Check the supported APIs, limits, and dependency compatibility before moving Node.js code.
- In the frontend, use the official bridge to call `Telegram.WebApp.Serverless.call(name, input, callback)`. Handle errors and clients without the method. Telegram verifies `initData` before invoking the endpoint. Use `ctx.initData.user` for identity. Validate `input` and authorize the user for every protected resource the endpoint reads or modifies. Choose a launch mode that provides `initData` for protected endpoints.
- Use the platform's secret storage. Keep `.tgcloud/credentials` out of Git and browser builds. Define the SQLite schema in `schema.js` and access it through `sdk/db`. Build the frontend into the directory specified in the hosting configuration. Telegram hosting reserves `/api/`.
- `tgcloud run` executes a selected local function on the platform with the supplied context. Use a separate test bot and test data, especially for writes. Preview schema changes with `tgcloud migrate --dry-run --local`. A full release mirrors the local project, including deletions, and migrations are applied separately. Review the deployment and migration plans. Before applying a production migration, verify that both the current release and the rollback version can run against the proposed schema. After an approved release, verify deployment state, logs, and that the live schema matches the approved migration. Follow the [production changes rule](../SKILL.md#production-changes) before changing a live project.

## Background tasks and schedules

Use `tasks.enqueue(name, input, { delay })` for work that should run after an endpoint or handler responds. Specify `delay` in seconds. Define recurring work in the `schedules` block of `tgcloud.jsonc`. Schedules use cron in UTC. Schedule changes take effect after a full project release. Review removed schedules before release.

This example records the last schedule run in `kv`.

```js
// tgcloud/tasks/checkSchedule.js
import { kv } from 'sdk';

export default async function (_input, ctx) {
  const scheduledAt = ctx.task?.schedule?.time;
  const timestamp = scheduledAt ?? Math.floor(Date.now() / 1000);
  await kv.set('ops:lastScheduleRun', timestamp);
}
```

Add the block to the project's existing configuration.

```json
{
  "schedules": {
    "daily-check": { "task": "checkSchedule", "cron": "0 6 * * *" }
  }
}
```

Test the task on a test bot with `npx tgcloud run tasks/checkSchedule '{}'`. It runs immediately and uses the selected bot's real storage and Bot API. After deploying, use `npx tgcloud tasks` to check the queue and schedule, then verify the result after the next run. Tasks have no automatic retries. If you retry explicitly, cap attempts and prevent duplicate side effects. Pass a verified user or chat ID in the input when the task needs one.

## Choose a data store

- Use `cache` for data you can recompute or fetch again. Account for expiry and eviction when space runs out.
- Use `kv` for durable settings and state you look up by key. Handle writes that fail when storage fills up. Use atomic operations such as `incr` or `compareAndSwap` to coordinate concurrent updates.
- Use SQLite for orders, payments, and other records that require filtering, relationships, or transactional updates. Manage the schema and migrations separately from application code.

[Background tasks and schedules](https://core.telegram.org/bots/serverless/#background-tasks) · [cache and kv](https://core.telegram.org/bots/serverless/#cache-and-key-value-storage)

See the [Telegram Serverless documentation](https://core.telegram.org/bots/serverless/) for commands and current limits.
