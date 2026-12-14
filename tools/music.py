#!/usr/bin/env python3
"""Generate a soft background music bed (24 s) with the Python stdlib only.

Writes music.wav: 44100 Hz, mono, 16-bit.
"""
import math
import struct
import wave

SR = 44100
DUR = 24.0
N = int(SR * DUR)

# Am - F - C - G, one chord every 6 s (frequencies in Hz)
CHORDS = [
    [220.00, 261.63, 329.63],  # A minor
    [174.61, 220.00, 261.63],  # F major
    [261.63, 329.63, 392.00],  # C major
    [196.00, 246.94, 293.66],  # G major
]
CHORD_LEN = DUR / len(CHORDS)

samples = [0.0] * N

for i in range(N):
    t = i / SR
    idx = min(int(t / CHORD_LEN), len(CHORDS) - 1)
    chord = CHORDS[idx]
    # local time inside the chord, for a soft swell
    lt = t - idx * CHORD_LEN
    swell = min(1.0, lt / 0.9) * min(1.0, (CHORD_LEN - lt) / 0.9)
    val = 0.0
    for k, f in enumerate(chord):
        # two detuned sines per note -> wider, softer pad
        val += math.sin(2 * math.pi * f * t) * 0.5
        val += math.sin(2 * math.pi * (f * 1.003) * t) * 0.3
        val += math.sin(2 * math.pi * (f * 2) * t) * 0.08
        val /= 1.0
    samples[i] = val * swell / len(chord)

# gentle fade in / fade out
fade = int(SR * 1.2)
for i in range(fade):
    samples[i] *= i / fade
    samples[N - 1 - i] *= i / fade

peak = max(abs(s) for s in samples) or 1.0
scale = 0.28 / peak

with wave.open("music.wav", "w") as w:
    w.setnchannels(1)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes(
        b"".join(struct.pack("<h", int(s * scale * 32767)) for s in samples)
    )

print("music.wav listo")
