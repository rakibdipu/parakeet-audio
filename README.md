<p align="center">
  <img src="assets/banner.jpg" alt="ParakeetAudio Banner" width="100%">
</p>

# ParakeetAudio

Zero-dependency Python audio synthesis, RC filtering, spectral analysis (pure-Python FFT), and 16-bit WAV I/O.

> Upgraded from the original `raisavar/musical-parakeet` scaffold into a real, tested Python package.

## Features

- **Signal generation & manipulation**: `generate_sine`, `generate_square`, `normalize`, `apply_gain_db`, `mix`
- **Filters**: first-order IIR `low_pass_rc` and `high_pass_rc`
- **Feature extraction**: `peak_amplitude`, `rms_energy`, `zero_crossing_rate`, `magnitude_spectrum`, `dominant_frequency` (Hann-windowed radix-2 Cooley-Tukey FFT)
- **WAV I/O**: 16-bit PCM mono read/write (auto-downmixes stereo) via stdlib `wave`
- **CLI**: `parakeet-audio generate` and `parakeet-audio inspect`

## Quick Usage

```python
from parakeet_audio import dominant_frequency, generate_sine, low_pass_rc

sig = generate_sine(440.0, duration_s=0.5, sample_rate=16000)
filtered = low_pass_rc(sig, cutoff_hz=1200.0)
print(f"Dominant frequency: {dominant_frequency(filtered):.1f} Hz")
```

## Running Tests

```bash
PYTHONPATH=src python3 -m unittest discover -s tests -v
```
