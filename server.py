"""
Audio Visualizer - combined server.
Runs the HTTP file server and WebSocket audio stream in one process.

Install deps once:  pip install sounddevice websockets numpy
Then run:          python server.py
           python server.py --port 9000
           python server.py --port 9000 --ws-port 9001
"""

import argparse
import asyncio
import json
import http.server
import threading
import os
import numpy as np
import sounddevice as sd
import websockets
from pathlib import Path

# ── Args ──────────────────────────────────────────
parser = argparse.ArgumentParser(description='Audio Visualizer Server')
parser.add_argument('--port',    type=int, default=8090, help='HTTP port (default: 8090)')
parser.add_argument('--ws-port', type=int, default=8091, help='WebSocket port (default: 8091)')
args = parser.parse_args()

HTTP_PORT = args.port
WS_PORT   = args.ws_port

# ── Audio config ──────────────────────────────────
SAMPLE_RATE = 44100
BLOCK_SIZE  = 1024
FFT_BINS    = 128
TIME_BINS   = 256

# ── Shared audio state ────────────────────────────
freq_data = [0]   * FFT_BINS
time_data = [128] * TIME_BINS

# ── Audio callback ────────────────────────────────
def audio_callback(indata, frames, time_info, status):
    global freq_data, time_data
    samples = indata[:, 0].copy()

    t = (samples[:TIME_BINS] * 128 + 128).clip(0, 255).astype(int).tolist()
    if len(t) < TIME_BINS:
        t += [128] * (TIME_BINS - len(t))
    time_data = t

    win = np.hanning(len(samples))
    fft = np.abs(np.fft.rfft(samples * win))[:FFT_BINS]
    db  = 20 * np.log10(fft + 1e-9)
    freq_data = ((db + 90) / 90 * 255).clip(0, 255).astype(int).tolist()

# ── HTTP server (background thread) ───────────────
class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass

def run_http():
    os.chdir(Path(__file__).parent)
    http.server.HTTPServer(('localhost', HTTP_PORT), QuietHandler).serve_forever()

# ── WebSocket handler ─────────────────────────────
async def ws_handler(websocket):
    try:
        while True:
            await websocket.send(json.dumps({'freq': freq_data, 'time': time_data}))
            await asyncio.sleep(1 / 60)
    except websockets.exceptions.ConnectionClosed:
        pass

# ── Main ──────────────────────────────────────────
async def main():
    threading.Thread(target=run_http, daemon=True).start()

    stream = sd.InputStream(
        samplerate=SAMPLE_RATE,
        channels=1,
        blocksize=BLOCK_SIZE,
        callback=audio_callback,
        dtype='float32',
    )
    stream.start()

    url = f'http://localhost:{HTTP_PORT}'
    print('┌─────────────────────────────────────────┐')
    print('│       Audio Visualizer Server           │')
    print('├─────────────────────────────────────────┤')
    print(f'│  OBS Browser Source URL:                │')
    print(f'│  {url:<41}│')
    print('├─────────────────────────────────────────┤')
    print('│  Press Ctrl+C to stop                   │')
    print('└─────────────────────────────────────────┘')

    async with websockets.serve(ws_handler, 'localhost', WS_PORT):
        await asyncio.Future()

try:
    asyncio.run(main())
except KeyboardInterrupt:
    print('\nServer stopped.')
