import tempfile
import unittest
from pathlib import Path

from parakeet_audio import (
    dominant_frequency,
    generate_sine,
    high_pass_rc,
    low_pass_rc,
    mix,
    normalize,
    peak_amplitude,
    read_wav,
    rms_energy,
    write_wav,
    zero_crossing_rate,
)


class TestParakeetAudio(unittest.TestCase):
    def test_sine_dominant_frequency(self) -> None:
        sig = generate_sine(440.0, 0.5, sample_rate=16000, amplitude=0.8)
        dom = dominant_frequency(sig, max_fft_size=4096)
        self.assertAlmostEqual(dom, 440.0, delta=10.0)
        self.assertAlmostEqual(peak_amplitude(sig), 0.8, places=2)
        self.assertGreater(rms_energy(sig), 0.5)
        self.assertGreater(zero_crossing_rate(sig), 0.04)

    def test_normalize_and_mix(self) -> None:
        a = generate_sine(220.0, 0.1, sample_rate=8000, amplitude=0.3)
        b = generate_sine(440.0, 0.1, sample_rate=8000, amplitude=0.3)
        mixed = normalize(mix(a, b), target_peak=0.95)
        self.assertAlmostEqual(peak_amplitude(mixed), 0.95, places=3)

    def test_rc_filters_attenuate(self) -> None:
        high = generate_sine(4000.0, 0.1, sample_rate=16000, amplitude=0.8)
        lp = low_pass_rc(high, cutoff_hz=300.0)
        self.assertLess(rms_energy(lp), rms_energy(high) * 0.25)

        low = generate_sine(60.0, 0.2, sample_rate=16000, amplitude=0.8)
        hp = high_pass_rc(low, cutoff_hz=1500.0)
        self.assertLess(rms_energy(hp), rms_energy(low) * 0.25)

    def test_wav_roundtrip(self) -> None:
        sig = generate_sine(523.25, 0.1, sample_rate=16000, amplitude=0.5)
        with tempfile.TemporaryDirectory() as tmp:
            wav_path = Path(tmp) / "tone.wav"
            write_wav(wav_path, sig)
            loaded = read_wav(wav_path)
            self.assertEqual(loaded.sample_rate, 16000)
            self.assertEqual(len(loaded), len(sig))
            self.assertAlmostEqual(rms_energy(loaded), rms_energy(sig), places=3)


if __name__ == "__main__":
    unittest.main()
