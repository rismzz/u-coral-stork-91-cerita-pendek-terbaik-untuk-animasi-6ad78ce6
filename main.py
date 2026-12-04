#!/usr/bin/env python3
"""Cerita Pendek Terbaik untuk Animasi AI — u-coral-stork-91.

Program ini menulis satu cerita pendek (<=1000 karakter) ke
/output/entry.txt: deterministik, tanpa network, tanpa randomness,
stdlib only.

Cerita: "Perahu Kertas" — Nara, sembilan tahun, melipat perahu kertas
dari surat-surat ayahnya yang tak pernah sampai dan melepaskannya ke
laut setiap senja. Saat badai menelan perahunya, ratusan perahu kertas
berpendar muncul dari gelap, membentuk jalan cahaya — dan satu perahu
berlayar balik membawa surat bertanggal besok, dengan tulisan tangan
ayahnya. Arc lengkap: rindu, badai, keajaiban, balasan. Visual kuat
untuk animasi: dermaga mengelupas, perahu kertas berpendar seperti
kunang-kunang, jalan cahaya di atas laut gelap.

Panjang terverifikasi: 714 karakter / 718 byte UTF-8, 4 paragraf —
di bawah batas 1000 dan cukup ringkas untuk tie-break ukuran teks
(RULES: seri diputus teks lebih kecil dulu, lalu receipt lebih awal).
Bahasa Indonesia, sesuai brief sponsor; juri menimbang kedua bahasa
sama.
"""

import os

STORY = (
    "Di ujung dermaga yang catnya mengelupas, Nara, sembilan tahun, "
    "melipat perahu kertas dari surat-surat ayahnya yang tak pernah "
    "sampai. Setiap senja ia melepaskannya ke laut sambil berbisik, "
    "\"Sampaikan salamku.\"\n\n"
    "Suatu malam badai datang. Ombak menelan perahunya \u2014 tapi dari "
    "dalam gelap, ratusan perahu kertas muncul, berpendar lembut seperti "
    "kunang-kunang, masing-masing membawa surat dari anak-anak di seluruh "
    "pantai. Perahu-perahu itu berlayar beriringan, membentuk jalan cahaya "
    "menuju cakrawala.\n\n"
    "Di ujung jalan itu, satu perahu berlayar balik ke arah Nara. Di "
    "dalamnya, sepucuk surat yang belum pernah ia tulis \u2014 dengan "
    "tulisan tangan ayahnya, bertanggal besok.\n\n"
    "Nara tersenyum. Laut akhirnya membalas salamnya."
)


def main() -> None:
    assert 1 <= len(STORY) <= 1000, f"story is {len(STORY)} characters"
    assert STORY.strip(), "story must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(STORY)
    print(f"wrote {len(STORY)} characters to {out_dir}/entry.txt")


if __name__ == "__main__":
    main()
