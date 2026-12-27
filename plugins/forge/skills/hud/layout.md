# HUD layout

`forge/hud.json`, the input of `mockup.py`.

```json
{
  "screens": {
    "play": [
      {"id": "coins", "kind": "info", "label": "1 250", "anchor": "top",
       "offset": [0, 70], "size": [180, 48], "text_size": 28, "color": "#FFD25E"},
      {"id": "shop", "kind": "button", "label": "Shop", "anchor": "left",
       "offset": [110, 0], "size": [110, 64], "text_size": 24,
       "per_device": {"phone": {"size": [72, 56], "text_size": 16}}}
    ]
  }
}
```

| Field | Meaning |
|---|---|
| `screens` | one list per screen: playing, shop, results and so on. Screens are checked separately |
| `kind` | `button` (pressed) or `info` (read) |
| `anchor` | `top-left` … `bottom-right`, `center`: where on the screen it sits |
| `offset` | distance from that anchor, positive into the screen |
| `size` | width and height in points |
| `color`, `text_color` | fill and label colour, from the style guide |
| `devices` | where it shows; all by default: `phone`, `tablet`, `computer`, `console` |
| `per_device` | fields that differ on one device |

VR shows interfaces inside the 3D world, so it is not drawn. Check it in Studio.
