"""16-bit PCM mono WAV reader and writer using stdlib `wave`."""

from __future__ import annotations

import struct
import wave
from pathlib import Path

from .signal import AudioSignal

_INT16_MAX = 32767.0


def write_wav(path: str | Path, signal: AudioSignal) -> Path:
    """Write a mono `AudioSignal` to a 16-bit PCM WAV file."""
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    pcm = [
        int(max(-1.0, min(1.0, s)) * _INT16_MAX)
        for s in signal.samples
    ]
    raw = struct.pack(f"<{len(pcm)}h", *pcm) if pcm else b""
    with wave.open(str(target), "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(signal.sample_rate)
        wf.writeframes(raw)
    return target


def read_wav(path: str | Path) -> AudioSignal:
    """Read a 16-bit PCM WAV file (downmixing stereo to mono if needed)."""
    with wave.open(str(path), "rb") as wf:
        channels = wf.getnchannels()
        width = wf.getsampwidth()
        sample_rate = wf.getframerate()
        frames = wf.readframes(wf.getnframes())
    if width != 2:
        raise ValueError(f"Only 16-bit PCM WAV is supported (got {width * 8}-bit).")
    count = len(frames) // 2
    values = struct.unpack(f"<{count}h", frames) if count else ()
    if channels == 1:
        samples = [v / _INT16_MAX for v in values]
    else:
        samples = [
            sum(values[i : i + channels]) / (channels * _INT16_MAX)
            for i in range(0, len(values), channels)
        ]
    return AudioSignal(samples=samples, sample_rate=sample_rate)
