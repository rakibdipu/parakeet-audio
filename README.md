<p align="center">
  <img src="assets/banner.jpg" alt="ParakeetAudio Banner" width="100%">
</p>

<h1 align="center">ParakeetAudio</h1>

<p align="center">
  <strong>Zero-dependency Python audio synthesis, DSP filtering, FFT spectral analysis &amp; WAV I/O.</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.9%2B-3776AB?logo=python&logoColor=white" alt="Python 3.9+">
  <img src="https://img.shields.io/badge/Dependencies-Zero-0EA5E9" alt="Zero Dependencies">
  <img src="https://img.shields.io/badge/Tests-4%2F4%20passing-10B981" alt="Tests Passing">
  <img src="https://img.shields.io/badge/License-MIT-F59E0B" alt="MIT License">
</p>

---

## Overview

**ParakeetAudio** is a compact, educational, and production-clean digital signal processing toolkit written in pure Python. No NumPy, SciPy, or native audio bindings required — just clean signal math, radix-2 FFT spectral analysis, RC IIR filters, and 16-bit PCM WAV file support.

## Architecture

```mermaid
flowchart LR
    GEN["Synthesis / read_wav()"] --> SIG["AudioSignal\n(mono float samples)"]
    SIG --> FLT["RC Filters\nlow_pass_rc / high_pass_rc"]
    FLT --> FT["Feature Extraction\nRMS / Peak / ZCR / FFT"]
    FLT --> OUT["write_wav()\n16-bit PCM"]
```

## Features

- **Waveform Synthesis**: `generate_sine`, `generate_square`, `normalize`, `apply_gain_db`, `mix`.
- **IIR Filtering**: first-order single-pole `low_pass_rc` and `high_pass_rc` filters.
- **Spectral Analysis**: Hann-windowed radix-2 Cooley-Tukey FFT (`magnitude_spectrum`, `dominant_frequency`).
- **Time-Domain Features**: `peak_amplitude`, `rms_energy`, `zero_crossing_rate`.
- **WAV I/O**: 16-bit PCM mono read/write via stdlib `wave` (auto-downmixes stereo input).
- **Built-in CLI**: generate test tones (`generate`) and inspect WAV files (`inspect`).

## Project Structure

```text
parakeet-audio/
├── assets/
│   └── banner.jpg              # Hero banner
├── src/
│   └── parakeet_audio/
│       ├── __init__.py         # Public API exports
│       ├── signal.py           # AudioSignal & synthesis helpers
│       ├── filters.py          # RC low-pass & high-pass filters
│       ├── features.py         # RMS, peak, ZCR & radix-2 FFT
│       ├── io.py               # 16-bit PCM WAV read/write
│       └── cli.py              # CLI (generate / inspect)
├── tests/
│   └── test_parakeet_audio.py  # 4 unit tests
├── pyproject.toml
└── README.md
```

## Installation

```bash
git clone https://github.com/rakibdipu/parakeet-audio.git
cd parakeet-audio
pip install -e .
```

## Quick Start

### Python API

```python
from parakeet_audio import dominant_frequency, generate_sine, low_pass_rc, write_wav

sig = generate_sine(frequency_hz=440.0, duration_s=0.5, sample_rate=16000)
filtered = low_pass_rc(sig, cutoff_hz=1200.0)
print(f"Dominant frequency: {dominant_frequency(filtered):.1f} Hz")
write_wav("tone_440.wav", filtered)
```

### Command Line

```bash
parakeet-audio generate tone.wav --freq 440 --duration 1.0 --rate 16000
parakeet-audio inspect tone.wav
```

*(Without installing, run with `PYTHONPATH=src python3 -m parakeet_audio.cli ...`)*

## API Reference

| Module | Functions / Classes |
|---|---|
| `signal` | `AudioSignal`, `generate_sine`, `generate_square`, `normalize`, `apply_gain_db`, `mix` |
| `filters` | `low_pass_rc`, `high_pass_rc` |
| `features` | `peak_amplitude`, `rms_energy`, `zero_crossing_rate`, `magnitude_spectrum`, `dominant_frequency` |
| `io` | `read_wav`, `write_wav` |

## Running Tests

```bash
PYTHONPATH=src python3 -m unittest discover -s tests -v
```

## License

MIT License
