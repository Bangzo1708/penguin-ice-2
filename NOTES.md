# Sell Ice to a Penguin in One Line — candidate lines

Judge criteria (in order): on-subject pitch > funnier > more convincing >
more original (avoid snow / cold / fish clichés) > uses its 199 chars well.

## Varian 1 (TERPILIH)
> The ice under your feet is free — this cube is glacier-vintage, hand-chipped, and the only one on the berg with a waiting list. Buy it before the seal next door does.

## Varian 2
> You live on ice, so you can tell the difference: this cube is a thousand years old, crystal-clear, and the only one your whole colony will envy. One left — yours if you're quick.

## Varian 3
> This ice comes with free delivery, a lifetime no-melt guarantee, and a tiny umbrella — because even a penguin deserves a drink that arrives looking this good.

## Alasan pilihan (Varian 1)
- **Paling nempel tema:** kalimat pembuka langsung mengakui absurditas premisnya
  (penguin sudah berdiri di atas es gratis) — lalu memberi alasan kenapa es
  *ini* tetap layak dibeli. Pitch-nya utuh: masalah → produk → urgensi.
- **Paling orisinal:** tidak ada salju, tidak ada "dingin", tidak ada ikan.
  Sudutnya kelangkaan/status ("glacier-vintage", "waiting list") + saingan
  ("the seal next door") — bukan klise cuaca.
- **Punchline paling tajam:** "Buy it before the seal next door does" memberi
  urgensi + saingan konkret di akhir, dengan setup yang bersih di depan.
- Varian 2 kalah karena sudut "iri koloni" lebih lemah dan kalimat keduanya
  ("One left — yours if you're quick") terasa generik. Varian 3 lucu di
  "tiny umbrella" tapi punchline "arrives looking this good" lebih lemah dan
  sudut "delivery/garansi" kurang nempel ke penguin dibanding kelangkaan.
- Panjang Varian 1: 166 karakter (di bawah batas 199, tidak ada yang terbuang).

## Entrypoint
`main.py` — Python 3.13, menulis line di atas ke `/output/entry.txt`,
deterministik, tanpa network/random. `MAKEFUN_OUTPUT_DIR` hanya untuk
pengujian lokal (default `/output`).
