# Roblox: player data

- **Recording:** `AnalyticsService:LogEconomyEvent` for currency sources and sinks, `LogCustomEvent` for the rest; server side, published games only ([economy events](https://create.roblox.com/docs/en-us/production/analytics/economy-events.md), [custom events](https://create.roblox.com/docs/en-us/production/analytics/custom-events.md)). Load `rbx-instrument-analytics`.
- **Reading:** the Creator Dashboard analytics pages, or `open_cloud_invoke` following the [analytics query API](https://create.roblox.com/docs/en-us/cloud/guides/analytics.md) (needs the analytics read permission; this call is a `POST` that only reads, the one exception to Forge's `GET` rule).
- No published game, or no players yet, means no data.
