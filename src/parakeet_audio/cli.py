"""Command-line interface for ParakeetAudio."""

from __future__ import annotations

import argparse
from pathlib import Path
from typing import Optional

from .features import dominant_frequency, peak_amplitude, rms_energy, zero_crossing_rate
from .io import read_wav, write_wav
from .signal import generate_sine


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="parakeet-audio")
    sub = parser.add_subparsers(dest="command", required=True)

    gen = sub.add_parser("generate", help="Generate a mono sine wave WAV file.")
    gen.add_argument("output", type=Path)
    gen.add_argument("--freq", type=float, default=440.0)
    gen.add_argument("--duration", type=float, default=1.0)
    gen.add_argument("--rate", type=int, default=16000)

    insp = sub.add_parser("inspect", help="Print basic audio & FFT features for a WAV file.")
    insp.add_argument("input", type=Path)
    return parser


def main(argv: Optional[list[str]] = None) -> int:
    args = build_parser().parse_args(argv)
    if args.command == "generate":
        sig = generate_sine(args.freq, args.duration, sample_rate=args.rate)
        out = write_wav(args.output, sig)
        print(f"Wrote {out} ({len(sig)} samples, {sig.duration:.2f}s @ {sig.sample_rate} Hz)")
        return 0
    sig = read_wav(args.input)
    print(f"Duration:     {sig.duration:.3f} s ({sig.sample_rate} Hz, {len(sig)} samples)")
    print(f"Peak:         {peak_amplitude(sig):.4f}")
    print(f"RMS Energy:   {rms_energy(sig):.4f}")
    print(f"ZCR:          {zero_crossing_rate(sig):.4f}")
    print(f"Dominant Hz:  {dominant_frequency(sig):.1f} Hz")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
