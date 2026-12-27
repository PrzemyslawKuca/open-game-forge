# HUD layout

`forge/hud.json`, the input of `mockup.py`.

```json
{
  "screens": {
    "play": [
      {"id": "coins", "kind": "info", "label": "1 250", "anchor": "top",
       "offset": [0, 8], "size": [180, 48], "text_size": 28, "color": "#FFD25E"},
      {"id": "shop", "kind": "button", "label": "Shop", "anchor": "left",
       "offset": [110, -90], "size": [110, 64], "text_size": 24,
       "per_device": {"phone": {"anchor": "top-left", "offset": [16, 8], "size": [72, 44], "text_size": 16}}}
    ]
  }
}
```

| Field | Meaning |
|---|---|
| `screens` | one list per screen: playing, shop, results and so on. Screens are checked separately |
| `kind` | `button` (pressed), `info` (read) or `panel` (a menu window holding others) |
| `id` | unique within the screen |
| `label`, `text_size` | the text and its size, 16 by default; televisions need 24 or more |
| `anchor` | `top-left` … `bottom-right`, `center`: where on the screen it sits |
| `offset` | distance from that anchor, positive into the screen. Vertical positions start below Roblox's top bar, as with the default `CoreUISafeInsets` |
| `size` | width and height in points |
| `color`, `text_color` | fill and label colour, from the style guide |
| `devices` | where it shows; all by default: `phone`, `tablet`, `computer`, `console` |
| `per_device` | fields that differ on one device |

A `panel` marks a menu: elements fully inside it are not overlaps, its title is
drawn at the top, and the thumbstick and jump areas are not checked on that
screen, so the game must hide movement controls while it is open.

Phone notches and other cutouts are not modelled. Phones are drawn in landscape only; portrait is not checked. The label check is a
rough estimate of one line of text.

VR shows interfaces inside the 3D world, so it is not drawn. Check it in Studio.
