# Roblox: release

The user publishes; Forge prepares. Sources:
[publish](https://create.roblox.com/docs/en-us/production/publishing/publish-games-and-places.md),
[content ratings](https://create.roblox.com/docs/en-us/production/promotion/content-ratings.md),
[icons](https://create.roblox.com/docs/en-us/production/publishing/experience-icons.md),
[thumbnails](https://create.roblox.com/docs/en-us/production/publishing/thumbnails.md),
[paid random items](https://create.roblox.com/docs/en-us/production/monetization/paid-random-items.md).
Rules change often: open these again before stating requirements.

| Item | Requirement |
|---|---|
| icon | square, at least 512×512 |
| thumbnails | 16:9, ideally 1920×1080, up to 10 |
| content rating | questionnaire under the game's publish settings; without it the game's playability is restricted |
| audience | wider release needs account checks such as age or ID verification: read the publish page with the user |
| paid random items | every outcome and its percentage shown before purchase, summing to 100%; check `PolicyService:GetPolicyInfoForPlayerAsync` and give restricted players another way |

Pictures come from `screen_capture` of the real game, not from art that shows what
the game does not have.
