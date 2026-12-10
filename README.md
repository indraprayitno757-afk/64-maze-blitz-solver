# 64-Maze Blitz — Solver

[![make.fun](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/indraprayitno757-afk/64-maze-blitz-solver/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/indraprayitno757-afk/64-maze-blitz-solver/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

[64-Maze Blitz: Fastest Python Solver Wins on make.fun](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

BFS tercepat Python murni, standard library saja. Satu file: `main.py`
(4.209 byte, total repo < 1 MiB).

## Cara menjalankan

Mode stdin/stdout (sample check):

```bash
python3 main.py < sample.in
# atau
printf '2\n5 5\nS....\n.....\n.....\n.....\n....E\n3 3\nS#.\n###\n.#E\n' | python3 main.py
# output:
# 8
# -1
```

Mode file — kalau stdin kosong / tidak ada data:

```bash
python3 main.py < /dev/null
# membaca setiap *.in di /input/, menulis *.out yang
# bersesuaian di /output/ (mis. /input/a01.in -> /output/a01.out)
```

## Format

Input: baris pertama `T` (1..64). Tiap maze: baris `R C`,
lalu `R` baris berisi `#`, `.`, `S`, `E` (R, C 2..120).

Output: satu baris per maze — jumlah langkah 4-arah tersedikit
dari `S` ke `E`, atau `-1` jika tidak terjangkau.

## Cara kerja

- Grid di-padding dengan border `#`, jadi pengecekan tetangga
  tidak butuh uji baris/kolom atau modulo.
- BFS dengan queue berupa list biasa + head index, `dist` berupa
  list int, parsing dengan `bytes.split()` dan `bytes.find`.
- Fast I/O: `sys.stdin.buffer.read()` / `sys.stdout.write()`.

## Hasil tes (di VM ini, Python 3.12.3)

Semua tes buatan lolos — dicek terhadap BFS referensi independen:

| Tes | Hasil |
|---|---|
| Sample 2 maze | `8`, `-1` — PASS |
| Tak terjangkau (tertutup, garis dinding, E terisolasi) | `-1` — PASS |
| Open 120x120 (jarak 238) | 0,043 dtk — PASS |
| Serpentine 120x120 (jarak 7.140) | 0,049 dtk — PASS |
| Acak 64 maze (141.400 sel) | 0,150 dtk — PASS |
| 17x open 120x120 (244.800 sel) | 0,124 dtk — PASS |
| 17x serpentine 120x120 (244.800 sel) | 0,110 dtk — PASS |
| Acak 3 batch x 64 maze kecil | PASS |
| Mode file: 3 file `.in` -> `.out` | `8`; `-1, 2`; `4` — PASS |

Waktu di atas termasuk startup subprocess (~0,03 dtk).
Batas hidden test 0,75 dtk per test, total hingga 250.000 sel.

## Batasan yang diketahui

- Diasumsikan tepat satu `S` dan satu `E` per maze; kalau tidak
  ada, solver mengembalikan `-1`.
- Baris maze diasumsikan utuh (`....#`) atau dipisah spasi
  (`. . . . #`); format lain tidak dijamin.
- Mode file hanya jalan kalau stdin kosong dan direktori
  `/input/` ada; kalau stdin berisi data, stdin yang dipakai.
- Tidak memakai library luar, subprocess, atau WebAssembly.
- Belum diuji di grader make.fun — waktu di atas diukur lokal.
