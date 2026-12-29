"""Core audio signal container and waveform synthesis helpers."""

from __future__ import annotations

import math
from dataclasses import dataclass


@dataclass
class AudioSignal:
    """Mono floating-point audio signal in the range [-1.0, 1.0]."""

    samples: list[float]
    sample_rate: int = 16000

    @property
    def duration(self) -> float:
        return len(self.samples) / self.sample_rate if self.sample_rate > 0 else 0.0

    def __len__(self) -> int:
        return len(self.samples)


def generate_sine(
    frequency_hz: float,
    duration_s: float,
    sample_rate: int = 16000,
    amplitude: float = 0.8,
) -> AudioSignal:
    """Generate a sine wave signal."""
    count = int(duration_s * sample_rate)
    two_pi_f = 2.0 * math.pi * frequency_hz / sample_rate
    samples = [amplitude * math.sin(two_pi_f * n) for n in range(count)]
    return AudioSignal(samples=samples, sample_rate=sample_rate)


def generate_square(
    frequency_hz: float,
    duration_s: float,
    sample_rate: int = 16000,
    amplitude: float = 0.8,
) -> AudioSignal:
    """Generate a square wave signal."""
    count = int(duration_s * sample_rate)
    samples = [
        amplitude if math.sin(2.0 * math.pi * frequency_hz * n / sample_rate) >= 0 else -amplitude
        for n in range(count)
    ]
    return AudioSignal(samples=samples, sample_rate=sample_rate)


def normalize(signal: AudioSignal, target_peak: float = 0.99) -> AudioSignal:
    """Peak-normalize a signal to `target_peak`."""
    peak = max((abs(s) for s in signal.samples), default=0.0)
    if peak == 0.0:
        return AudioSignal(samples=list(signal.samples), sample_rate=signal.sample_rate)
    scale = target_peak / peak
    return AudioSignal(samples=[s * scale for s in signal.samples], sample_rate=signal.sample_rate)


def apply_gain_db(signal: AudioSignal, gain_db: float) -> AudioSignal:
    """Apply gain in decibels and soft-clamp to [-1.0, 1.0]."""
    factor = 10.0 ** (gain_db / 20.0)
    clamped = [max(-1.0, min(1.0, s * factor)) for s in signal.samples]
    return AudioSignal(samples=clamped, sample_rate=signal.sample_rate)


def mix(a: AudioSignal, b: AudioSignal) -> AudioSignal:
    """Sum two signals of the same sample rate and clamp to [-1.0, 1.0]."""
    if a.sample_rate != b.sample_rate:
        raise ValueError("Signals must share the same sample_rate to mix.")
    length = max(len(a.samples), len(b.samples))
    out = []
    for i in range(length):
        va = a.samples[i] if i < len(a.samples) else 0.0
        vb = b.samples[i] if i < len(b.samples) else 0.0
        out.append(max(-1.0, min(1.0, va + vb)))
    return AudioSignal(samples=out, sample_rate=a.sample_rate)
