"""Time-domain and spectral audio feature extraction (pure Python FFT)."""

from __future__ import annotations

import cmath
import math

from .signal import AudioSignal


def peak_amplitude(signal: AudioSignal) -> float:
    return max((abs(s) for s in signal.samples), default=0.0)


def rms_energy(signal: AudioSignal) -> float:
    if not signal.samples:
        return 0.0
    return math.sqrt(sum(s * s for s in signal.samples) / len(signal.samples))


def zero_crossing_rate(signal: AudioSignal) -> float:
    if len(signal.samples) < 2:
        return 0.0
    crossings = sum(
        1
        for i in range(1, len(signal.samples))
        if (signal.samples[i - 1] >= 0.0) != (signal.samples[i] >= 0.0)
    )
    return crossings / (len(signal.samples) - 1)


def _fft(x: list[complex]) -> list[complex]:
    """Recursive radix-2 Cooley-Tukey FFT."""
    n = len(x)
    if n <= 1:
        return x
    even = _fft(x[0::2])
    odd = _fft(x[1::2])
    twiddles = [cmath.exp(-2j * math.pi * k / n) * odd[k] for k in range(n // 2)]
    return [even[k] + twiddles[k] for k in range(n // 2)] + [
        even[k] - twiddles[k] for k in range(n // 2)
    ]


def magnitude_spectrum(
    signal: AudioSignal,
    max_fft_size: int = 2048,
) -> tuple[list[float], list[float]]:
    """Compute `(frequencies_hz, magnitudes)` using a Hann-windowed radix-2 FFT."""
    if not signal.samples:
        return [], []
    n_raw = min(len(signal.samples), max_fft_size)
    n = 1 << (n_raw - 1).bit_length()
    if n < 2:
        return [0.0], [abs(signal.samples[0])]

    windowed = [
        signal.samples[i] * (0.5 - 0.5 * math.cos(2.0 * math.pi * i / max(1, n_raw - 1)))
        for i in range(n_raw)
    ]
    padded = [complex(v) for v in windowed] + [0j] * (n - n_raw)
    spectrum = _fft(padded)[: n // 2]
    freqs = [k * signal.sample_rate / n for k in range(n // 2)]
    mags = [abs(c) for c in spectrum]
    return freqs, mags


def dominant_frequency(signal: AudioSignal, max_fft_size: int = 2048) -> float:
    """Estimate the strongest frequency component in Hz."""
    freqs, mags = magnitude_spectrum(signal, max_fft_size=max_fft_size)
    if len(mags) <= 1:
        return 0.0
    # Ignore DC bin (index 0).
    peak_idx = max(range(1, len(mags)), key=lambda i: mags[i])
    return freqs[peak_idx]
