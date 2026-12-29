"""ParakeetAudio: Zero-dependency Python audio & DSP library."""

from .features import dominant_frequency, magnitude_spectrum, peak_amplitude, rms_energy, zero_crossing_rate
from .filters import high_pass_rc, low_pass_rc
from .io import read_wav, write_wav
from .signal import AudioSignal, apply_gain_db, generate_sine, generate_square, mix, normalize

__all__ = [
    "AudioSignal",
    "apply_gain_db",
    "dominant_frequency",
    "generate_sine",
    "generate_square",
    "high_pass_rc",
    "low_pass_rc",
    "magnitude_spectrum",
    "mix",
    "normalize",
    "peak_amplitude",
    "read_wav",
    "rms_energy",
    "write_wav",
    "zero_crossing_rate",
]
__version__ = "0.1.0"
