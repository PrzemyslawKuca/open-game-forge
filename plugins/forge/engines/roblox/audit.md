# Roblox: audit

Load `rbx-perf-profiling` and `rbx-scene-analysis` for performance.

## Security

- Every `RemoteEvent` and `RemoteFunction` handler checks on the server: type, value (including NaN and infinity), length, permission, distance and state, and limits how often it is called ([client-server boundary](https://create.roblox.com/docs/en-us/scripting/security/client-server-boundary.md)).
- `ProximityPrompt`, `ClickDetector` and `DragDetector` events need the same checks.
- Clients own the physics of unanchored parts near them and can move them or skip touch events ([network ownership](https://create.roblox.com/docs/en-us/scripting/security/network-ownership.md)).

## Saved data

- `UpdateAsync` when the new value depends on the old, `pcall` with limited retries, save on leave, on shutdown (`BindToClose`, 30 seconds) and periodically, keys built from the user ID, and protection against two servers writing one player ([best practices](https://create.roblox.com/docs/en-us/cloud-services/data-stores/best-practices.md), [limits](https://create.roblox.com/docs/en-us/cloud-services/data-stores/error-codes-and-limits.md)).
- `ProcessReceipt` is set once, on the server. It returns `PurchaseGranted` only after the item is granted **and saved**, otherwise `NotProcessedYet`, and does not grant the same purchase twice. `PromptProductPurchaseFinished` never grants ([developer products](https://create.roblox.com/docs/en-us/production/monetization/developer-products.md)).

## Performance on phones

- `StreamingEnabled` for large worlds, reused meshes, few transparent layers and shadow casters, small textures, connections disconnected ([improve performance](https://create.roblox.com/docs/en-us/performance-optimization/improve.md)).
- The documentation gives no part or frame-rate budget: report measurements, not invented limits.

## Coming changes

Call `get_best_practices` and report code that will stop working, for example
`Motor6D` or `C0` edits on R15 avatars from 18 February 2027.
