# Audio Visualizer

A real-time audio visualizer designed as an OBS overlay. Reacts to your microphone and renders on a transparent background so it sits cleanly on top of any scene.

---

## Quick Start

1. Double-click **`start.bat`**
2. In OBS, add a **Browser Source** and set the URL to `http://localhost:8090`
3. Set the width/height to match your canvas (e.g. 1920×1080)
4. Press `` ` `` (backtick) to open the settings menu

Keep `start.bat` running in the background whenever you stream.

---

## Files

| File | Purpose |
|---|---|
| `index.html` | The visualizer — open this in OBS as a Browser Source |
| `server.py` | Combined HTTP + audio server (one process, one window) |
| `start.bat` | Double-click to install dependencies and start the server |

---

## Requirements

- **Python 3.x** — download from [python.org](https://www.python.org/downloads/)
- The following Python packages (installed automatically by `start.bat`):
  - `sounddevice`
  - `websockets`
  - `numpy`

---

## Why a Server?

OBS's built-in browser does not grant microphone access to web pages, even when loaded from localhost. To work around this, `server.py` captures your microphone natively using Python and streams the audio data to the visualizer via WebSocket — no browser permissions needed.

The visualizer also works in a regular browser (Chrome, Edge, etc.) using the standard microphone API, so you can preview and tweak it outside of OBS.

---

## Visualizer Modes

Press `` ` `` to open the secret settings menu. Four modes are available:

### Bars
Classic vertical frequency bars. Responds to the full frequency spectrum from left (bass) to right (treble). Supports a **Mirror** toggle that reflects the bars from the center outward both up and down.

### Circular
Frequency bars radiating outward from a central ring. The bars cover the full 360° of the circle. Includes an optional **Center Glow** that pulses with audio energy and inner bars that mirror inward when **Mirror** is enabled.

### Waveform
An oscilloscope-style line that traces the raw audio waveform. Rendered with a multi-layer glow effect and a soft gradient fill beneath the line.

### Particles
A field of particles orbiting a central orb. Each particle is tied to a frequency band — louder frequencies push particles further out and make them brighter. The center orb pulses with overall audio energy.

---

## Settings Menu

Open and close with the `` ` `` (backtick) key.

| Setting | Description |
|---|---|
| **Mode** | Switch between Bars, Circular, Waveform, and Particles |
| **Response** | Controls how aggressively quiet sounds are picked up. Lower values (0.25) boost quiet audio heavily. Higher values (5.0) require louder audio to react. Default: `2.0` |
| **Sensitivity** | Overall amplification of the audio signal. Default: `1.4` |
| **Smoothing** | How much previous frames blend into the current one. Higher = smoother but slower to react. Default: `0.90` |
| **Bar Count** | Number of bars drawn around the circle in Circular mode (16–128). Default: `85` |
| **Circle Size** | Radius of the inner ring in Circular mode. Default: `0.20` |
| **Particle Speed** | Orbit speed multiplier for Particles mode. Default: `1.0` |
| **Color** | Choose from five presets or pick fully custom start/end gradient colors |
| **Mirror bars** | Reflects bars symmetrically (Bars and Circular modes) |
| **Center glow** | Toggles the pulsing glow in the center of Circular mode |

### Color Presets

| Name | Description |
|---|---|
| Neon | Pink to cyan |
| Warm | Red-orange to yellow |
| Cool | Blue to teal |
| Ember | Deep red to orange |
| Ice | White to light blue |
| Custom | Pick any two colors with the color pickers that appear |

---

## Advanced: Custom Ports

By default the server runs on:
- HTTP: `http://localhost:8090`
- WebSocket: `ws://localhost:8091`

To use different ports, run the server manually:

```
python server.py --port 9000
python server.py --port 9000 --ws-port 9001
```

Then update your OBS Browser Source URL to match the port you chose.

---

## Using in a Regular Browser

Open `http://localhost:8090` in Chrome or Edge after running `start.bat`. The visualizer will request microphone access through the browser's normal permission prompt. This is useful for previewing changes without OBS open.
