"""First-order IIR RC filters for mono audio signals."""

from __future__ import annotations

import math

from .signal import AudioSignal


def low_pass_rc(signal: AudioSignal, cutoff_hz: float) -> AudioSignal:
    """Apply a single-pole RC low-pass filter."""
    if not signal.samples:
        return AudioSignal(samples=[], sample_rate=signal.sample_rate)
    dt = 1.0 / signal.sample_rate
    rc = 1.0 / (2.0 * math.pi * max(cutoff_hz, 1e-6))
    alpha = dt / (rc + dt)

    out = [signal.samples[0]]
    for x in signal.samples[1:]:
        out.append(out[-1] + alpha * (x - out[-1]))
    return AudioSignal(samples=out, sample_rate=signal.sample_rate)


def high_pass_rc(signal: AudioSignal, cutoff_hz: float) -> AudioSignal:
    """Apply a single-pole RC high-pass filter."""
    if not signal.samples:
        return AudioSignal(samples=[], sample_rate=signal.sample_rate)
    dt = 1.0 / signal.sample_rate
    rc = 1.0 / (2.0 * math.pi * max(cutoff_hz, 1e-6))
    alpha = rc / (rc + dt)

    out = [0.0]
    for i in range(1, len(signal.samples)):
        out.append(alpha * (out[-1] + signal.samples[i] - signal.samples[i - 1]))
    return AudioSignal(samples=out, sample_rate=signal.sample_rate)
