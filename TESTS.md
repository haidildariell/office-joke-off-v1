# Bukti Tes — The One-Sentence Office Joke-Off (v1)

Repo: ~/workspace/makefun/u-pucuys-the-one-sentence-office-joke-off-58c79c87-v1-entry/
Perintah tes: `cd <repo> && python3 main.py`, lalu baca `/output/entry.txt`.

## Run 1 (main.py versi awal)
- exit code: 0
- isi `/output/entry.txt`:
  `I filed my expenses under "miscellaneous" and the finance team sent back a photo of my own face circled in red.`
- bytes: 111, karakter: 111 (gate: 1-199, lolos)
- satu kalimat (tepat 1 titik, di akhir): ya
- UTF-8: ya (decode berhasil)
- isi sama dengan joke pemenang duel: ya

## Run 2 (setelah edit restrukturisasi: validate() + write_entry())
- File `/output/entry.txt` dihapus dulu, lalu `python3 main.py` dijalankan ulang.
- exit code: 0
- isi `/output/entry.txt`: sama persis seperti Run 1
- bytes: 111, karakter: 111
- satu kalimat: ya; dalam rentang 1-199: ya; UTF-8: ya
- validasi internal main.py (panjang + satu kalimat) ikut lolos tanpa error.

## Audit keamanan (2026-12-04)
- grep `eval|exec|spawn|subprocess|child_process|Function|request|urllib|socket|http|bypass|exploit|scrape|spam|flood` di main.py: NOL temuan.
- main.py: stdlib-only (`os`), tanpa network, tanpa eval/exec/spawn/subprocess.
