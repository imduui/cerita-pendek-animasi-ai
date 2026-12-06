#!/usr/bin/env python3
"""Cerita Pendek Terbaik untuk Animasi AI — make.fun entry.

Writes one short story (max 1000 characters, Indonesian) to /output/entry.txt.
Standard library only. Deterministic: byte-identical output on every run.
"""

import os

STORY = (
    "Setiap senja, Pak Wiryo berdiri di jembatan kayu desa, mengangkat lentera ke arah laut. "
    "Sepuluh tahun lalu, perahu anaknya, Budi, tak pernah kembali. "
    "Orang desa bilang ia gila.\n\n"
    "Suatu malam, hujan turun dan sungai meluap. "
    "Cahaya lentera Pak Wiryo jatuh ke air — dan dari sungai, ratusan lentera kecil naik ke permukaan, "
    "satu demi satu, seperti bintang-bintang yang tenggelam bangkit kembali. "
    "Di tengah cahaya itu, sebuah perahu merapat.\n\n"
    "Budi berdiri di haluan, basah kuyup, tersenyum. "
    "Ia naik ke jembatan, mengambil lentera dari tangan ayahnya, dan berkata, "
    "\u201cAyah, pulang. Sekarang giliranku yang menunggu.\u201d\n\n"
    "Pak Wiryo menangis, lalu berjalan pulang — untuk pertama kalinya dalam sepuluh tahun, "
    "tanpa menoleh ke laut. Di belakangnya, cahaya lentera tetap menyala, kini di tangan Budi."
)


def main() -> None:
    if not (1 <= len(STORY) <= 1000):
        raise SystemExit(f"story length {len(STORY)} chars, must be 1-1000")
    if not STORY.strip():
        raise SystemExit("story is only whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(STORY)


if __name__ == "__main__":
    main()
